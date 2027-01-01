# ADR 0013 - Separate requirement specification and implementation

- **Status:** accepted on remediation branch; pending merge review
- **Date:** 2026-12-21

## Context

Audit found conflicting meanings of missing and changed in the ledger and
template. Specification and implementation are independent. Existing record
identities and historical labels are meaningful provenance.

## Options

1. Rename or migrate legacy labels: incompatible and may invent historical facts.
2. Keep legacy labels and add explicit independent state fields: compatible,
   allows evidence-based enrichment and leaves unresolved states unknown.

## Decision

Option 2. The ledger contract defines the closed state sets and validates
explicit values. Missing values remain unknown. The brief displays both states;
the legacy order remains for compatibility, not as an inference of delivery.

## Consequences

A historical label alone is insufficient to decide whether to build something.
New and reviewed records should state both dimensions with evidence. Owner
review can refine vocabulary later without rewriting historical identity.

## Revisit when

A validated migration can determine states from evidence or consumers need
an independent prioritisation model.
