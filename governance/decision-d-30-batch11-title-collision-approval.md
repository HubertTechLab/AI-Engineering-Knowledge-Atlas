# Governance Decision D-30 — Batch 11 Title Collision Approval

- **Status**: Approved by human authority
- **Date**: 2026-12-17
- **Parent decision**: D-29 (narrowly scoped Title Collision Allowlist)
- **Scope**: 17 exact unpublished-title / Published-document mappings identified in the Batch 11 Handoff Report (`reports/step-3.6.2-batch-11-title-collision-handoff.md`)

## Decision

All 17 Batch 11 title-collision candidates are approved as narrowly scoped D-29 exceptions. Each mapping is bound to one exact unpublished Node ID, one exact title string, and an explicit list of permitted Published Node IDs. Approval authorizes only these exact mappings; it does not authorize global title exclusions, wildcard/regex/partial matching, or automatic approval of future collisions.

## Registered mappings

See `registry/title_collision_allowlist.yaml` records `KA-TC-000004` through `KA-TC-000020` (decision_reference `D-30`). Every record retains occurrence evidence from the Published documents, a written rationale, and approval reference D-30. Existing D-29 records `KA-TC-000001`–`KA-TC-000003` remain unchanged and valid.

## Implementation

- `schemas/title_collision.schema.json`: `decision_reference` accepts `D-29` / `D-30`; exact-title and no-pattern constraints unchanged.
- `build/validators/collision_validator.py`: accepts D-29/D-30 references; semantic validation of Node IDs, publishable targets, patterns, and uniqueness unchanged.
- `build/validators/artifact_validator.py`: V6 accepts D-29/D-30 records but still exempts only exact titles inside explicitly permitted Published articles; unpermitted/unregistered collisions and genuine unpublished-content leakage still fail.
- Regression tests cover all 17 mappings within permitted documents, rejection in an unpermitted document, unapproved status rejection, plus existing D-29 scope/wildcard/leakage/taxonomy tests.

## Boundaries preserved

No Published article body, Taxonomy Baseline, Canonical ID, Display Code, publication state, Release Record, or Git tag was changed. V6 was not weakened. Autonomous production resumed at Batch 11 (Backlog 61–66), including KA-N-000009 at sequence 66.
