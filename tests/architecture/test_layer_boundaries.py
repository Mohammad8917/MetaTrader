"""Static architecture guards for the visual-only MetaTrader package.

These checks inspect Python syntax trees. They do not prove runtime behavior,
adapter conformance, terminal compatibility, visual accuracy, or safety at
the OS/platform boundary. Those require executable behavior and separate
integration/security evidence.
"""

from __future__ import annotations

import ast
import unittest
from pathlib import Path
from typing import Iterable

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SOURCE_ROOT = REPOSITORY_ROOT / "src" / "mt5_human"

FORBIDDEN_LAYER_IMPORTS: dict[str, frozenset[str]] = {
    "domain": frozenset(
        {"application", "adapters", "ports", "storage", "interaction", "intelligence", "contracts"}
    ),
    "safety": frozenset(
        {"application", "adapters", "ports", "storage", "interaction", "intelligence", "contracts"}
    ),
    "contracts": frozenset(
        {"application", "adapters", "ports", "storage", "interaction", "intelligence"}
    ),
    "ports": frozenset(
        {"application", "adapters", "storage", "interaction", "intelligence"}
    ),
    "application": frozenset({"adapters", "storage"}),
    "intelligence": frozenset(
        {"application", "adapters", "storage", "interaction"}
    ),
    "interaction": frozenset(
        {"application", "adapters", "storage", "intelligence"}
    ),
    "adapters": frozenset(
        {"application", "intelligence", "interaction", "storage"}
    ),
    "storage": frozenset(
        {"application", "adapters", "intelligence", "interaction"}
    ),
}

IO_MODULE_ROOTS = frozenset(
    {
        "ftplib",
        "httpx",
        "os",
        "pathlib",
        "requests",
        "shutil",
        "socket",
        "sqlite3",
        "subprocess",
        "tempfile",
        "urllib",
    }
)

FORBIDDEN_METATRADER_IMPORT_ROOTS = frozenset(
    {
        "MetaTrader5",
        "ctypes",
        "mmap",
        "mql5",
        "mql5_bridge",
        "httpx",
        "multiprocessing",
        "posix_ipc",
        "requests",
        "socket",
        "subprocess",
        "urllib",
        "sysv_ipc",
        "win32api",
        "win32con",
        "win32file",
        "win32gui",
        "win32pipe",
    }
)

FORBIDDEN_ORDER_API_NAMES = frozenset(
    {
        "CTrade",
        "OrderClose",
        "OrderDelete",
        "OrderModify",
        "OrderSend",
        "PositionClose",
        "PositionModify",
        "order_check",
        "order_close",
        "order_delete",
        "order_modify",
        "order_send",
        "order_send_async",
    }
)

DATA_MODEL_BASES = frozenset({"BaseModel", "NamedTuple", "TypedDict"})


def _source_files() -> list[Path]:
    return sorted(SOURCE_ROOT.rglob("*.py"))


def _layer_for_import(module_name: str) -> str | None:
    parts = module_name.split(".")
    if parts and parts[0] == "mt5_human":
        parts = parts[1:]
    return parts[0] if parts else None


def _resolved_imports(tree: ast.Module, source_path: Path) -> Iterable[str]:
    """Yield absolute-ish module names, resolving package-relative imports."""
    package_parts = source_path.relative_to(SOURCE_ROOT).with_suffix("").parts
    if source_path.name != "__init__.py":
        package_parts = package_parts[:-1]

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0:
                if node.module:
                    yield node.module
                continue

            retained = max(0, len(package_parts) - (node.level - 1))
            base_parts = package_parts[:retained]
            module_parts = tuple(node.module.split(".")) if node.module else ()
            resolved = ".".join((*base_parts, *module_parts))
            if resolved:
                yield resolved


def _decorator_name(node: ast.expr) -> str | None:
    target = node.func if isinstance(node, ast.Call) else node
    if isinstance(target, ast.Name):
        return target.id
    if isinstance(target, ast.Attribute):
        return target.attr
    return None


def _protocol_names(tree: ast.Module) -> set[str]:
    names = {"Protocol"}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module in {
            "typing",
            "typing_extensions",
        }:
            for alias in node.names:
                if alias.name == "Protocol":
                    names.add(alias.asname or alias.name)
    return names


def _base_name(node: ast.expr) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


class ArchitectureBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.files = _source_files()
        cls.parsed: list[tuple[Path, ast.Module]] = []
        cls.parse_errors: list[str] = []
        for source_path in cls.files:
            try:
                source = source_path.read_text(encoding="utf-8")
                cls.parsed.append((source_path, ast.parse(source, filename=str(source_path))))
            except (OSError, SyntaxError, UnicodeError) as error:
                cls.parse_errors.append(f"{source_path}: {error}")

    def test_product_source_tree_exists_and_parses(self) -> None:
        self.assertTrue(SOURCE_ROOT.is_dir(), "The src/mt5_human package tree is missing.")
        self.assertTrue(self.files, "No Python source files were found.")
        self.assertEqual([], self.parse_errors)

    def test_layer_dependency_direction(self) -> None:
        violations: list[str] = []
        for source_path, tree in self.parsed:
            source_layer = source_path.relative_to(SOURCE_ROOT).parts[0]
            forbidden = FORBIDDEN_LAYER_IMPORTS.get(source_layer, frozenset())
            for imported in _resolved_imports(tree, source_path):
                imported_layer = _layer_for_import(imported)
                if imported_layer in forbidden:
                    violations.append(
                        f"{source_path.relative_to(SOURCE_ROOT)} imports "
                        f"{imported!r} from forbidden layer {imported_layer!r}"
                    )
        self.assertEqual([], violations, "\n".join(violations))

    def test_non_adapter_workflow_layers_do_not_import_io_modules(self) -> None:
        violations: list[str] = []
        restricted_layers = {
            "application",
            "contracts",
            "domain",
            "intelligence",
            "interaction",
            "ports",
            "safety",
        }
        for source_path, tree in self.parsed:
            source_layer = source_path.relative_to(SOURCE_ROOT).parts[0]
            if source_layer not in restricted_layers:
                continue
            for imported in _resolved_imports(tree, source_path):
                root = imported.split(".")[0]
                if root in IO_MODULE_ROOTS:
                    violations.append(
                        f"{source_path.relative_to(SOURCE_ROOT)} imports I/O module "
                        f"{imported!r}"
                    )
        self.assertEqual([], violations, "\n".join(violations))

    def test_contracts_do_not_declare_callable_protocols(self) -> None:
        violations: list[str] = []
        for source_path, tree in self.parsed:
            if source_path.relative_to(SOURCE_ROOT).parts[0] != "contracts":
                continue
            protocol_names = _protocol_names(tree)
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef) and any(
                    _base_name(base) in protocol_names for base in node.bases
                ):
                    violations.append(
                        f"{source_path.relative_to(SOURCE_ROOT)} defines Protocol "
                        f"class {node.name!r}; callable Protocols belong in Ports"
                    )
        self.assertEqual([], violations, "\n".join(violations))

    def test_ports_contain_only_callable_protocol_classes(self) -> None:
        violations: list[str] = []
        for source_path, tree in self.parsed:
            if source_path.relative_to(SOURCE_ROOT).parts[0] != "ports":
                continue
            protocol_names = _protocol_names(tree)
            for node in tree.body:
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    violations.append(
                        f"{source_path.relative_to(SOURCE_ROOT)} defines module-level "
                        f"function {node.name!r}; Ports declare callable Protocols only"
                    )
                elif isinstance(node, ast.ClassDef):
                    if not any(
                        _base_name(base) in protocol_names for base in node.bases
                    ):
                        violations.append(
                            f"{source_path.relative_to(SOURCE_ROOT)} defines "
                            f"non-Protocol class {node.name!r}"
                        )
                    decorated = {_decorator_name(item) for item in node.decorator_list}
                    bases = {_base_name(item) for item in node.bases}
                    if "dataclass" in decorated or bases.intersection(DATA_MODEL_BASES):
                        violations.append(
                            f"{source_path.relative_to(SOURCE_ROOT)} defines data "
                            f"model class {node.name!r}; schema ownership belongs in Contracts"
                        )
        self.assertEqual([], violations, "\n".join(violations))

    def test_no_hidden_metatrader_channels_or_order_execution_symbols(self) -> None:
        violations: list[str] = []
        for source_path, tree in self.parsed:
            relative = source_path.relative_to(SOURCE_ROOT)
            is_metatrader_adapter = relative.parts[:2] == ("adapters", "metatrader")
            for imported in _resolved_imports(tree, source_path):
                root = imported.split(".")[0]
                if root == "MetaTrader5" or root in {"mql5", "mql5_bridge"}:
                    violations.append(
                        f"{relative} imports forbidden terminal API {imported!r}"
                    )
                if is_metatrader_adapter and root in FORBIDDEN_METATRADER_IMPORT_ROOTS:
                    violations.append(
                        f"{relative} imports forbidden hidden-channel module {imported!r}"
                    )
            for node in ast.walk(tree):
                referenced_name: str | None = None
                if isinstance(node, ast.Name):
                    referenced_name = node.id
                elif isinstance(node, ast.Attribute):
                    referenced_name = node.attr
                if referenced_name in FORBIDDEN_ORDER_API_NAMES:
                    violations.append(
                        f"{relative} references forbidden order API symbol "
                        f"{referenced_name!r}"
                    )
        self.assertEqual([], violations, "\n".join(violations))


if __name__ == "__main__":
    unittest.main()
