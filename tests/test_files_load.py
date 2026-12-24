"""Every contract loads with a loader that refuses a repeated key, and every Python file compiles."""

from pathlib import Path

import pytest
import yaml

SRC = Path(__file__).parent.parent / "src"


class StrictLoader(yaml.SafeLoader):
    """SafeLoader that refuses a key given twice in one mapping."""


def _mapping(loader: StrictLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=True)
        if key in seen:
            raise ValueError(f"line {key_node.start_mark.line + 1}: duplicate key {key!r}")
        seen.add(key)
    return yaml.SafeLoader.construct_mapping(loader, node, deep)


StrictLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)


@pytest.mark.parametrize("path", sorted(SRC.rglob("contract.yaml")), ids=lambda p: p.parent.name)
def test_contract_loads(path: Path) -> None:
    assert yaml.load(path.read_text(), Loader=StrictLoader)["name"] == path.parent.name


@pytest.mark.parametrize("path", sorted(SRC.rglob("*.py")), ids=lambda p: p.name)
def test_python_compiles(path: Path) -> None:
    compile(path.read_text(), str(path), "exec")
