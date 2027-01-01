# Change - Critical knowledge integrity remediation

- Date: 2026-12-21
- Agent: ChatGPT; requested by repository owner through this conversation.
- Status: proposed candidate on remediation branch, not merged or published.
- Source: 2026-12-21 audit of upstream dd9b4489aa2c13c6d40f558e8b26467566cce54e.

## Before and change

The wiki reported 16 markers although three security questions were inline.
Make those standalone in both the generator and its existing page; test actual
wiki discovery. Requirements used incompatible definitions; preserve identities
and old labels, add validated independent fields and surface unknown in the brief.
Index every ledger requirement by link. The directory copy itself is updated;
do not equate that with marketplace publication. Replace stale hardcoded version
with canonical history links. The trace and version CI gates now inspect the
whole change range, failing closed for absent/non-ancestor bases; PR merge
checkout and push-before define the net diff. No branch protection was changed.

## Files touched / knowledge delta

- `skills/everything/scripts/akinator_sensitive.py`, `skills/everything/scripts/akinator_ledger.py`, `skills/everything/scripts/build_brief.py`
- `.github/workflows/ci.yml`, `tests/test_sensitive.py`, `tests/test_ledger.py`, `tests/test_remediation.py`, `tests/test_trace.py`, `tests/test_version.py`
- `.claude-plugin/`, `.codex-plugin/`, `.agents/`, generated routers and context
- `docs/wiki/`, `docs/ledger.md`, `docs/listing.md`, `docs/adr/`, `docs/README.md`, `templates/requirement.md`, `README.md`, `CHANGELOG.md`
- `rules/16-every-shipped-change-bumps-the-version.md`, `context/router-contract.md`, `memory/`, `.ai/`

## Why and remaining work

The goal is evidence-linked semantic integrity, not just a green mechanical
check. Preserve compatibility, unknowns and historic records. Live platform
verification, owner answers, release workflow, publication, behavioural evals,
and branch protection remain outstanding. This branch does not claim those are
completed. Revisit after independent validation; retain main until review.

## Local verification receipt

Python 3.12: unit tests 635 passed, 5 skipped; greenfield fixture suite
3 passed. Strict coverage zero findings; trace accounts for all changed
paths; version check 2.2.1 versus 2.2.0; wiki reports 19 explicit gaps.
GitHub PR CI and live platform behavioural evaluation remain review gates.
