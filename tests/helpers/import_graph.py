"""Static import graph of a package, used to enforce import boundaries.

The graph is built from source with :mod:`ast`; nothing under the package is
imported. An edge ``a -> b`` means that importing module ``a`` can execute
module ``b``. Edges come from:

* ``import x.y.z`` (and every parent package of ``x.y.z``);
* ``from x import y`` (``x``, its parents, and ``x.y`` when it is a module);
* relative imports, resolved against the importing module's package;
* ``importlib.import_module("...")`` and ``__import__("...")`` with a literal
  name (and an optional literal ``package=`` for relative names);
* the implicit import of every parent package's ``__init__``.

Imports inside ``if TYPE_CHECKING:`` blocks are counted too. That is stricter
than runtime behaviour, on purpose.

Calls to ``import_module`` or ``__import__`` whose name is not a literal cannot
be resolved. They are returned as :class:`DynamicImport` records so a test can
require each one to be on an explicit allowlist.
"""

from __future__ import annotations

import ast
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class DynamicImport:
    """A dynamic import whose target cannot be resolved statically."""

    module: str
    function: str
    lineno: int


@dataclass
class ImportGraph:
    """Modules of one package and the import edges between them."""

    package: str
    edges: dict[str, set[str]] = field(default_factory=dict)
    dynamic: list[DynamicImport] = field(default_factory=list)

    @property
    def modules(self) -> set[str]:
        """All module names in the package."""
        return set(self.edges)

    def reachable_from(self, sources: set[str]) -> dict[str, str | None]:
        """Breadth-first search; maps each reachable module to its predecessor."""
        parents: dict[str, str | None] = {source: None for source in sources}
        queue = deque(sorted(sources))
        while queue:
            current = queue.popleft()
            for target in sorted(self.edges.get(current, ())):
                if target not in parents:
                    parents[target] = current
                    queue.append(target)
        return parents

    def find_path(self, sources: set[str], forbidden_prefix: str) -> list[str] | None:
        """Return an import path from ``sources`` to a forbidden module, or None."""
        parents = self.reachable_from(sources)
        hits = sorted(m for m in parents if _under(m, forbidden_prefix))
        if not hits:
            return None
        path = [hits[0]]
        while (previous := parents[path[-1]]) is not None:
            path.append(previous)
        return list(reversed(path))


def _under(module: str, prefix: str) -> bool:
    return module == prefix or module.startswith(prefix + ".")


def _parents(module: str) -> list[str]:
    parts = module.split(".")
    return [".".join(parts[:i]) for i in range(1, len(parts))]


def discover_modules(src_root: Path, package: str) -> dict[str, tuple[Path, bool]]:
    """Map every module name under ``src_root/package`` to (path, is_package)."""
    package_dir = src_root / package.replace(".", "/")
    found: dict[str, tuple[Path, bool]] = {}
    for path in sorted(package_dir.rglob("*.py")):
        relative = path.relative_to(src_root).with_suffix("")
        parts = list(relative.parts)
        is_package = parts[-1] == "__init__"
        if is_package:
            parts = parts[:-1]
        found[".".join(parts)] = (path, is_package)
    return found


def _resolve_relative(module: str, is_package: bool, level: int, name: str | None) -> str:
    base_parts = module.split(".") if is_package else module.split(".")[:-1]
    if level > 1:
        base_parts = base_parts[: len(base_parts) - (level - 1)]
    base = ".".join(base_parts)
    if name:
        return f"{base}.{name}" if base else name
    return base


def _resolve_relative_to_package(name: str, package: str) -> str:
    level = len(name) - len(name.lstrip("."))
    remainder = name[level:]
    parts = package.split(".")
    if level > 1:
        parts = parts[: len(parts) - (level - 1)]
    base = ".".join(parts)
    return f"{base}.{remainder}" if remainder else base


def _literal_str(node: ast.expr | None) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


def _is_dynamic_import_call(node: ast.Call) -> bool:
    func = node.func
    if isinstance(func, ast.Name):
        return func.id in {"import_module", "__import__"}
    if isinstance(func, ast.Attribute):
        return func.attr in {"import_module", "__import__"}
    return False


class _Collector(ast.NodeVisitor):
    def __init__(self, module: str, is_package: bool) -> None:
        self.module = module
        self.is_package = is_package
        self.targets: set[str] = set()
        self.from_targets: list[tuple[str, list[str]]] = []
        self.dynamic: list[DynamicImport] = []
        self._function_stack: list[str] = []

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    visit_AsyncFunctionDef = visit_FunctionDef  # type: ignore[assignment]

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            self.targets.add(alias.name)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        if node.level:
            base = _resolve_relative(self.module, self.is_package, node.level, node.module)
        else:
            base = node.module or ""
        self.from_targets.append((base, [alias.name for alias in node.names]))

    def visit_Call(self, node: ast.Call) -> None:
        if _is_dynamic_import_call(node):
            name = _literal_str(node.args[0]) if node.args else None
            package_kw = next((kw.value for kw in node.keywords if kw.arg == "package"), None)
            package = _literal_str(package_kw)
            if name is None or (name.startswith(".") and package is None):
                function = ".".join(self._function_stack) or "<module>"
                self.dynamic.append(DynamicImport(self.module, function, node.lineno))
            elif name.startswith(".") and package is not None:
                self.targets.add(_resolve_relative_to_package(name, package))
            else:
                self.targets.add(name)
        self.generic_visit(node)


def build_import_graph(src_root: Path, package: str) -> ImportGraph:
    """Build the static import graph of ``package`` found under ``src_root``."""
    modules = discover_modules(src_root, package)
    graph = ImportGraph(package=package)
    for name, (path, is_package) in modules.items():
        collector = _Collector(name, is_package)
        collector.visit(ast.parse(path.read_text(encoding="utf-8"), filename=str(path)))
        targets: set[str] = set(_parents(name))
        for target in collector.targets:
            targets.add(target)
            targets.update(_parents(target))
        for base, names in collector.from_targets:
            targets.add(base)
            targets.update(_parents(base))
            for imported in names:
                candidate = f"{base}.{imported}" if base else imported
                if candidate in modules:
                    targets.add(candidate)
        graph.edges[name] = {t for t in targets if t in modules and t != name}
        graph.dynamic.extend(collector.dynamic)
    return graph
