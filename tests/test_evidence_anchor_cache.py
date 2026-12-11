from __future__ import annotations

from copy import deepcopy
from typing import Any, Mapping

import pytest

from agently.builtins.plugins.AgentExecution.long_task import EvidenceLedger as ledger


def test_anchor_cache_is_call_scoped_and_preserves_ledger(monkeypatch: pytest.MonkeyPatch) -> None:
    item: dict[str, Any] = {
        'id': 'source-1', 'kind': 'task_workspace_artifact.readback',
        'status': 'ok', 'body_state': 'full', 'path': 'report.md', 'body': 'Source facts.',
    }
    view = {'schema_version': ledger.EVIDENCE_LEDGER_VIEW_SCHEMA_VERSION, 'items': [item]}
    uses = [{'claim': 'Source facts.', 'support_type': 'content',
             'evidence_ids': [f'report.md section {i}']} for i in range(3)]
    original = ledger._evidence_item_anchor_tokens
    calls: list[str] = []

    def counted(value: Mapping[str, Any]) -> list[str]:
        calls.append(str(value['id']))
        return original(value)

    monkeypatch.setattr(ledger, '_evidence_item_anchor_tokens', counted)
    before = deepcopy(view)
    guard = ledger.validate_evidence_use(uses, view)
    assert guard['valid'] is True
    assert [use['evidence_ids'] for use in guard['normalized_evidence_use']] == [['source-1']] * 3
    assert calls == ['source-1']
    assert view == before
    item['path'] = 'updated.md'
    assert ledger.validate_evidence_use(uses, view)['valid'] is False
    assert calls == ['source-1', 'source-1']
    updated = [{'claim': 'Source facts.', 'support_type': 'content', 'evidence_ids': ['updated.md section 1']}]
    assert ledger.validate_evidence_use(updated, view)['valid'] is True
