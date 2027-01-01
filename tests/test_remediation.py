"""Regression for audit findings: register coverage and range policy."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def test_register_indexes_every_ledger_requirement():
    register = (ROOT / "docs/wiki/requirements/README.md").read_text()
    records = {p.name for p in (ROOT / ".ai/ledger/requirement").glob("*.md")}
    linked = set(re.findall(r"ledger/requirement/([^/]+\.md)\)", register))
    assert records == linked

def test_ci_uses_event_range_not_last_commit():
    ci = (ROOT / ".github/workflows/ci.yml").read_text()
    assert "github.event.pull_request.base.sha" in ci
    assert "github.event.before" in ci
    assert 'git merge-base --is-ancestor "$base" HEAD' in ci
    assert 'akinator_trace.py check --base "$base"' in ci
    assert 'akinator_version.py check --base "$base"' in ci
