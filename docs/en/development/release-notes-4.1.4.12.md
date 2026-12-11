# Agently 4.1.4.12 release notes

Agently 4.1.4.12 improves YAML response parsing and evidence validation, and fixes
type loss when an MCP tool schema is reused. Existing APIs, default output formats,
and companion protocols remain unchanged. Python 3.10 remains supported in this
release; Agently 4.2 is still in development and requires Python 3.11 or newer.

```bash
python -m pip install --upgrade "agently==4.1.4.12"
```

| Area | What changed | Recommended usage | Compatibility / risk | Evidence |
|---|---|---|---|---|
| YAML output | Use the optional safe LibYAML loader and avoid repeated boundary scanning. | Keep `.output(schema, format="yaml_literal")`; no new setting is needed. | Python parsing remains available without LibYAML and preserves error diagnostics. Safe construction is retained. | Parser compatibility tests cover values, aliases, malformed input, boundaries and fallback. |
| Evidence validation | Reuse normalized anchors within one validation call. | Existing TaskBoard evidence validation benefits automatically. | No cache survives the call; later ledger changes remain visible. Identity, ambiguity and support rules are preserved. | Evidence contract tests and cache-lifetime regression. |
| MCP schemas | Copy field metadata before extracting types and descriptions. | Keep using the existing MCP registration API. | Repeated conversions and shared input/output schemas retain their declared types; the caller's schema remains intact. | Four schema regressions and real local MCP protocol tests. |
| Agently 4.2 | Forward-port applicable parser and Schema changes. | Continue using the 4.1 line for Python 3.10. | Deferred: the old EvidenceLedger optimization does not apply to the rewritten 4.2 long-task implementation. | Separate 4.2 validation; no 4.2 release in this batch. |

Performance gains depend on document size, composite reference count and LibYAML
availability. These changes reduce local parsing and validation work; they do not
promise the same percentage improvement for model latency or complete tasks.

For a runnable YAML request, see
[`03-output-06_yaml.py`](../../../examples/step_by_step/03-output-06_yaml.py).
The model-free MCP protocol example remains
[`2_5_mcp_protocol_compat.py`](../../../examples/action_runtime/2_5_mcp_protocol_compat.py).

Thanks to Dex Hünter (@dexhunter) for the [YAML optimization](https://github.com/AgentEra/Agently/pull/377)
and [evidence optimization](https://github.com/AgentEra/Agently/pull/378), and
@austinchennn for the [Schema preservation fix](https://github.com/AgentEra/Agently/pull/380).
