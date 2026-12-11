"""Protocol regressions: streaming must preserve authoritative parsed output."""
from __future__ import annotations

import asyncio
import json
from collections.abc import AsyncGenerator
from pathlib import Path
from typing import Any, Literal

import pytest
import yaml

from agently import Agently
from agently.builtins.plugins.ResponseParser.AgentlyResponseParser import AgentlyResponseParser
from agently.core import PluginManager, Prompt
from agently.types.data import AgentlyModelResultMessage, AgentlyRequestData, StreamingData
from agently.utils import Settings

OutputFormat = Literal["json", "flat_markdown", "hybrid", "xml_field", "yaml_literal", "auto"]

SCHEMA: dict[str, Any] = {
    "summary": str,
    "items": [{"name": str, "units": int}],
    "active": bool,
    "count": int,
}
DATA: dict[str, Any] = {
    "summary": "Recorded inventory",
    "items": [{"name": "notebook", "units": 12}, {"name": "pen", "units": 7}],
    "active": False,
    "count": 0,
}
FORMATS = ("yaml_literal", "hybrid", "xml_field")


def _text(data: dict[str, Any], format: str) -> str:
    if format == "yaml_literal":
        return f"<<<BEGIN AGENTLY_YAML>>>\n{yaml.safe_dump(data, sort_keys=False)}<<<END AGENTLY_YAML>>>"
    if format == "hybrid":
        return "\n\n".join(
            f"### {key}\n" + (value if isinstance(value, str) else f"```json\n{json.dumps(value)}\n```")
            for key, value in data.items()
        )
    if format == "xml_field":
        return "<agently_output>" + "".join(
            f'<field name="{key}" type="{"text" if isinstance(value, str) else "json"}">'
            + (value if isinstance(value, str) else json.dumps(value)) + "</field>"
            for key, value in data.items()
        ) + "</agently_output>"
    return "\n\n".join(f"### {key}\n{value}" for key, value in data.items())


def _parser(
    text: str,
    format: OutputFormat,
    *,
    chunk_size: int | None = None,
    schema: dict[str, Any] | None = None,
    retry_text: str | None = None,
) -> AgentlyResponseParser:
    async def responses() -> AsyncGenerator[AgentlyModelResultMessage, None]:
        for index, attempt in enumerate([text] + ([retry_text] if retry_text is not None else [])):
            if index:
                yield "status", {"status": "failed", "retry": True, "reason": "validation_failed"}
            if chunk_size is not None:
                for offset in range(0, len(attempt), chunk_size):
                    yield "delta", attempt[offset:offset + chunk_size]
                    await asyncio.sleep(0)
            yield "done", attempt
    request = Agently.create_request().output(schema or SCHEMA, format=format)
    return AgentlyResponseParser(
        agent_name="structured-stream-final-result",
        response_id="protocol-fixture",
        prompt=request.prompt,
        response_generator=responses(),
        settings=Settings(),
    )


def _check(parser: AgentlyResponseParser, events: list[StreamingData], expected: dict[str, Any]) -> None:
    assert parser.full_result_data["parsed_result"] == expected
    obj = parser.full_result_data["result_object"]
    assert obj is not None
    assert obj.model_dump() == expected
    completed = {event.path: event.value for event in events if event.is_complete}
    assert completed == expected
    for event in events:
        if event.is_complete:
            assert event.completion_source == "final_reconciliation"
    # A caller modifying a completion value must not change the cached result.
    for event in events:
        if event.is_complete and isinstance(event.value, list):
            event.value.clear()
    assert parser.full_result_data["parsed_result"] == expected


@pytest.mark.parametrize("format", FORMATS)
@pytest.mark.parametrize("chunk_size", [None, 1, 17, 10000])
@pytest.mark.parametrize("empty", [False, True])
def test_sync_stream_preserves_final_data_and_typed_completions(
    format: OutputFormat, chunk_size: int | None, empty: bool,
) -> None:
    expected = {**DATA, "items": []} if empty else DATA
    text = _text(expected, format)
    parser = _parser(text, format, chunk_size=chunk_size)
    events = list(parser.get_generator(type="instant"))
    _check(parser, events, expected)
    assert parser.get_data() == expected
    assert parser.get_text() == text


@pytest.mark.asyncio
@pytest.mark.parametrize("format", FORMATS)
@pytest.mark.parametrize("chunk_size", [None, 1, 17, 10000])
async def test_async_stream_preserves_final_data_and_typed_completions(
    format: OutputFormat, chunk_size: int | None,
) -> None:
    parser = _parser(_text(DATA, format), format, chunk_size=chunk_size)
    events = [event async for event in parser.get_async_generator(type="streaming_parse")]
    _check(parser, events, DATA)
    assert await parser.async_get_data() == DATA


@pytest.mark.parametrize("format", [*FORMATS, "flat_markdown"])
def test_stream_keeps_json_fallback(format: OutputFormat) -> None:
    parser = _parser(json.dumps(DATA), format, chunk_size=1)
    events = list(parser.get_generator(type="instant"))
    assert parser.get_data() == DATA
    assert {event.path: event.value for event in events if event.is_complete} == DATA
    assert parser.full_result_data["extra"]["resolved_output_format"] == "json"


def test_flat_markdown_stream_keeps_normalized_final_value() -> None:
    text = "### summary\nDone.\n\n### notes\nComplete.\n"
    parser = _parser(text, "flat_markdown", schema={"summary": str, "notes": str}, chunk_size=1)
    events = list(parser.get_generator(type="instant"))
    expected = {"summary": "Done.", "notes": "Complete."}
    assert parser.get_data() == expected
    assert {event.path: event.value for event in events if event.is_complete} == expected


@pytest.mark.parametrize("format", FORMATS)
def test_stream_cannot_turn_final_parse_failure_into_success(format: OutputFormat) -> None:
    invalid = {"yaml_literal": "<<<BEGIN AGENTLY_YAML>>>\nsummary: ok\nitems: [\n<<<END AGENTLY_YAML>>>",
               "hybrid": "### summary\nok\n\n### items\nnot-json",
               "xml_field": '<agently_output><field name="items" type="json">not-json</field></agently_output>'}[format]
    parser = _parser(invalid, format, chunk_size=1)
    events = list(parser.get_generator(type="instant"))
    assert parser.full_result_data["extra"]["parse_success"] is False
    assert not [event for event in events if event.is_complete]
    assert parser.get_data() is None


@pytest.mark.parametrize("format", FORMATS)
def test_retry_resets_final_snapshot_guard(format: OutputFormat) -> None:
    prior = {**DATA, "items": []}
    parser = _parser(_text(prior, format), format, chunk_size=17, retry_text=_text(DATA, format))
    events = list(parser.get_generator(type="instant"))
    assert any(event.path == "$status" for event in events)
    assert parser.get_data() == DATA
    obj = parser.get_data_object()
    assert obj is not None and obj.model_dump() == DATA
    assert {event.path: event.value for event in events if event.is_complete} == DATA


class ProtocolYamlRequester:
    """Offline provider fixture; validates transport/materialization, not model quality."""
    name = "ProtocolYamlRequester"
    DEFAULT_SETTINGS: dict[str, Any] = {}
    calls = 0

    def __init__(self, prompt: Prompt, settings: Settings) -> None:
        self.prompt = prompt
        self.settings = settings

    @staticmethod
    def _on_register() -> None:
        pass

    @staticmethod
    def _on_unregister() -> None:
        pass

    def generate_request_data(self) -> AgentlyRequestData:
        return AgentlyRequestData(client_options={}, headers={}, data={}, request_options={}, request_url="test://yaml-protocol")

    async def request_model(self, request_data: AgentlyRequestData) -> AsyncGenerator[tuple[str, Any], None]:
        type(self).calls += 1
        text = _text(DATA, "yaml_literal")
        for offset in range(0, len(text), 7):
            yield "delta", text[offset:offset + 7]
        yield "done", text
        yield "meta", {"finish_reason": "stop"}

    async def broadcast_response(self, response_generator: AsyncGenerator[tuple[str, Any], None]) -> AsyncGenerator[tuple[str, Any], None]:
        async for event in response_generator:
            yield event


@pytest.mark.parametrize("reader", ["data", "object", "stream"])
def test_agent_execution_yaml_list_survives_stream_bridge(tmp_path: Path, reader: Literal["data", "object", "stream"]) -> None:
    ProtocolYamlRequester.calls = 0
    settings = Settings(parent=Agently.settings)
    plugins = PluginManager(settings, parent=Agently.plugin_manager)
    plugins.register("ModelRequester", ProtocolYamlRequester, activate=True)
    agent = Agently.AgentType(plugins, parent_settings=settings, name=f"yaml-protocol-{reader}")
    agent.use_task_workspace(tmp_path)
    result = agent.input("protocol-only fixture").output(SCHEMA, format="yaml_literal").get_result()
    if reader == "stream":
        list(result.get_generator(type="instant"))
    elif reader == "object":
        obj = result.get_data_object()
        assert obj is not None and obj.model_dump() == DATA
    assert result.get_data(max_retries=0) == DATA
    assert result.get_full_data() == DATA
    assert ProtocolYamlRequester.calls == 1
