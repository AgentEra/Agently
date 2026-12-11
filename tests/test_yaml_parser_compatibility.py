from __future__ import annotations

import re
from typing import Any

import pytest
import yaml

from agently.core.model.StructuredOutputParser import extract_yaml_literal_target, parse_yaml_literal_output


@pytest.mark.parametrize("use_c", [False, True])
@pytest.mark.parametrize("fenced", [False, True])
@pytest.mark.parametrize("document", [
    "x: hello", "x: 1", "x: false", "x: null", "x: 2026-01-01",
    "x: [1, two, false]", "x: &a {y: 1}\nz: *a",
    "base: &a {x: 1}\ncopy: {<<: *a, y: 2}",
    "x: !!binary aGVsbG8=", "x: !!set {a: null, b: null}",
    "x: |\n  hello\n  world", "x: >\n  multiple\n  lines",
    "x: 'tab\tinside'", "x: [", "x:\n\tbad: 1", "!!python/object:bad {}",
    "x: 1\n---\ny: 2", "[]", "null", "x: 你好", "x: 1\nx: 2",
    "x: .inf\ny: -.inf", "x: 0xFF\ny: 1:20", "{x: 1, y: [a, b]}",
])
def test_yaml_safe_load_compatibility(monkeypatch: pytest.MonkeyPatch, document: str, fenced: bool, use_c: bool) -> None:
    if use_c and not hasattr(yaml, "CSafeLoader"):
        pytest.skip("LibYAML is not installed")
    if not use_c:
        monkeypatch.delattr(yaml, "CSafeLoader", raising=False)
    text = f"```yaml\n{document}\n```" if fenced else f"<<<BEGIN AGENTLY_YAML>>>\n{document}\n<<<END AGENTLY_YAML>>>"
    target = extract_yaml_literal_target(text)
    assert target is not None
    try:
        expected = yaml.safe_load(target)
    except Exception as exc:
        with pytest.raises(type(exc), match=re.escape(str(exc))):
            parse_yaml_literal_output(text, {"x": str})
    else:
        actual = parse_yaml_literal_output(text, {"x": str})
        assert actual == (expected if isinstance(expected, dict) else None)
        if isinstance(expected, dict):
            assert actual is not None
            assert list(actual) == list(expected)
            assert [type(v) for v in actual.values()] == [type(v) for v in expected.values()]


@pytest.mark.parametrize("text, expected", [
    ("nothing to parse", None),
    ("<<<BEGIN AGENTLY_YAML>>> incomplete", None),
    ("```yaml\nx: 1", None),
    ("```YML\nx: 1\n```\n```yaml\nx: 2\n```", "x: 1"),
    ("<<<BEGIN AGENTLY_YAML>>>\nx: 1\n<<<END AGENTLY_YAML>>>\n```yaml\nx: 2\n```", "x: 1"),
    ("<<<BEGIN AGENTLY_YAML>>> incomplete\n```yaml\nx: 2\n```", "x: 2"),
])
def test_yaml_target_boundaries(text: str, expected: str | None) -> None:
    assert extract_yaml_literal_target(text) == expected


def test_yaml_c_failure_preserves_python_error(monkeypatch: pytest.MonkeyPatch) -> None:
    def failing_loader(_text: str) -> Any:
        raise RuntimeError("synthetic C loader failure")

    monkeypatch.setattr(yaml, "CSafeLoader", failing_loader, raising=False)
    assert parse_yaml_literal_output("```yaml\nx: 1\n```", {"x": int}) == {"x": 1}


@pytest.mark.parametrize("text", [
    "<<<BEGIN AGENTLY_YAML>>>\nx: 1\n<<<END AGENTLY_YAML>>>",
    "```yaml\nx: 1\n```",
])
def test_yaml_target_uses_underlying_string_content(text: str) -> None:
    class Text(str):
        def __getitem__(self, key: Any) -> str:
            return "overridden"

    assert extract_yaml_literal_target(Text(text)) == "x: 1"
    assert parse_yaml_literal_output(Text(text), {"x": int}) == {"x": 1}
