"""Generate editor stubs: uv run --with mypy==2.4.1 python tools/generate_carla_stubs.py."""

import ast
import re
from importlib.metadata import version
from pathlib import Path

from mypy.stubgenc import generate_stub_for_c_module


target = Path(__file__).resolve().parents[1] / "typings" / "carla"
target.mkdir(parents=True, exist_ok=True)
# CARLA 1.0 ships as a top-level extension module (carla*.pyd), not carla.libcarla.
stub = target / "libcarla.pyi"
generate_stub_for_c_module(
    "carla", str(stub), ["carla"],
    include_docstrings=True,
)
tree = ast.parse(stub.read_text(encoding="utf-8"))
names = {node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)}
types = names | {"bool", "int", "float", "str", "bytes", "None", "object"}

for node in ast.walk(tree):
    if isinstance(node, ast.ClassDef):
        node.bases = [base for base in node.bases if not ast.unparse(base).startswith("Boost.")]
        constructors = [item for item in node.body if isinstance(item, ast.FunctionDef) and item.name == "__init__"]
        if constructors:
            constructor = constructors[0]
            constructor.decorator_list = []
            constructor.args = ast.parse("def f(self, *args, **kwargs): ...").body[0].args
            node.body = [item for item in node.body if item not in constructors[1:]]
    elif isinstance(node, ast.FunctionDef):
        # Boost.Python instance methods appear as classmethods to stubgen.
        node.decorator_list = [d for d in node.decorator_list if ast.unparse(d) != "classmethod"]
        if node.args.args and node.args.args[0].arg == "cls":
            node.args.args[0].arg = "self"
        doc = ast.get_docstring(node) or ""
        returns = set(re.findall(r"\) -> ([\w.]+)\s*:", doc))
        if len(returns) == 1:
            result = returns.pop().removeprefix("carla.")
            if result in types:
                node.returns = ast.parse(result, mode="eval").body
            elif result in {"list", "tuple", "dict"}:
                annotation = {"list": "list[Any]", "tuple": "tuple[Any, ...]", "dict": "dict[Any, Any]"}[result]
                node.returns = ast.parse(annotation, mode="eval").body
        elif node.returns is None:
            node.returns = ast.Name(id="Any", ctx=ast.Load())
        if doc:
            # Keep Python signatures visible in hovers without C++ implementation details.
            signatures = [line.strip() for line in doc.splitlines() if re.match(r"\w+\(", line.strip())]
            node.body[0] = ast.Expr(value=ast.Constant(value="\n".join(signatures) or doc))

tree.body = [node for node in tree.body if not (isinstance(node, ast.Import) and any(a.name == "Boost.Python" for a in node.names))]
ast.fix_missing_locations(tree)
stub.write_text(
    f"# Generated from CARLA {version('carla')}; incomplete argument and property types.\n"
    + ast.unparse(tree) + "\n", encoding="utf-8",
)
(target / "__init__.pyi").write_text("from .libcarla import *\n", encoding="utf-8")
print(f"Generated {stub}")
