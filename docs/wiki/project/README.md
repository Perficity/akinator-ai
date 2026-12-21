# Project

What this answers: roadmap, milestones, status, risks.

Part of the [project wiki](../index.md). One canonical home per fact -
link to it, never copy it. Current truth, history and future intent are
kept apart and labelled.

## What is on the roadmap, which milestone is next, and what are the top delivery risks?

### Milestones and current status

The [generated history](../history/README.md) is the canonical version and milestone inventory.
The audit observed 2.2.0 (2026-10-03); the remediation branch is a proposed update,
not evidence of a published release. See the changelog and manifest versions through the history page.

### Top delivery risks

- **Codex and Cursor routes are not verified live.** ADR 0009's own
  verification table marks the Codex row "from its docs and source" and the
  Cursor row "from its docs" - "neither run because neither is installed on
  the verifying machine." `CHANGELOG.md` 1.2.0 repeats this under "Not verified
  here" for the Codex plugin route specifically. Only the Claude Code row has
  live confirmation (2.1.154 and 2.1.276). This risk carries forward unchanged
  into the remediation branch - no live verification in this audit closes it.
- **Directory publication is unverified.** The repository copy contains the living wiki;
  this is not evidence that the published marketplace listing matches it.
- **Fifteen questions per prompt is unproven at scale.** ADR 0010's own
  "Consequences" names this directly: "Fifteen questions is a lot... a
  repository can lower the budget in `.ai/config.json`" if the ranking and
  defaults do not make it answerable in practice; "Revisit when" names owners
  routinely answering "go with recommendations" as the signal the budget is
  too high.
- **Curated library-page sections can look unfinished.** ADR 0010
  "Consequences": generated facts do not rot, but a curated why/pitfalls
  section starts as a gap marker and "can look unfinished until the owner
  answers." "Revisit when" names curated sections staying gaps for months as
  the signal to narrow the page-per-library default to runtime dependencies
  only.
- **The value-curve claim (second repo costs a tenth of the first) is
  unmeasured.** `docs/business-case.md` "Review when": "The newcomer test is
  run against a real target repository and produces data that contradicts or
  confirms the cost-curve claim" - not yet done as of the business case's own
  last-verified date (2026-08-26).

## What is not yet answered here

A dated roadmap beyond the shipped versions above (a future release plan, or a
target date for closing the Codex/Cursor verification risk) is not stated in
the repository.

_Unknown - ask the owner and record the answer._
