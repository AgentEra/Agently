# Agently 4.1.4.13

Agently 4.1.4.13 fixes structured streaming overwriting correctly parsed output.
In 4.1.4.12, a valid YAML list could become an empty string when AgentExecution
consumed its internal structured stream. The complete parse was correct; a later
field-boundary marker replaced its cached value. This patch fixes that shared
ResponseParser behavior for YAML, hybrid and XML field formats.

```bash
python -m pip install --upgrade "agently==4.1.4.13"
```

```python
result = agent.input("Summarize the supplied inventory").output(
    {"summary": str, "items": [{"name": str, "units": int}]},
    format="yaml_literal",
).get_result()
data = result.get_data()  # items remains a list through the execution stream
```

| Area | Result | Compatibility |
|---|---|---|
| Cached data and output model | Final non-JSON parsing remains authoritative after stream consumption. | Existing APIs and default formats remain unchanged. |
| Typed completion events | YAML, hybrid and XML field completions carry their final typed value and `completion_source="final_reconciliation"`. Earlier raw boundaries remain provisional. | Existing stream fields are reused; no companion protocol change. |
| Empty and failed output | Explicit empty lists, false and zero retain their values; a failed parse cannot become success through an empty boundary marker. | Existing validation/retry and JSON fallback remain available. |
| JSON continuation | Existing observed-boundary and synthetic-repair behavior is preserved. | No change to continuation policy. |

Validation: 50 new protocol regressions, 4319 local tests passed / 5 skipped,
source typing and Ruff passed. Real DeepSeek runs through AgentExecution and
direct ModelRequest each retained the complete inventory list with one HTTP
request and no retries. Replaying the same real response against old and fixed
sources independently reproduced the loss and verified its correction.

The runnable example `examples/step_by_step/03-output-06_yaml.py` uses
AgentExecution by default; `--request` selects direct ModelRequest. Python 3.10
remains supported. Applicable changes are also synchronized to the ongoing
4.2 development workspace; this patch does not release 4.2 or make a general
model-quality guarantee.
