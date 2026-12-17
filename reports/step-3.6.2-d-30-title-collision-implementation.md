# Step 3.6.2 — D-30 Title Collision Implementation & Verification

## Summary

Implemented human-approved governance decision D-30 by recording all 17 exact Batch 11 title-collision mappings as D-29 Allowlist exceptions (`KA-TC-000004`–`KA-TC-000020`, decision_reference `D-30`). Existing D-29 records remain valid and unchanged in scope.

## Verified collision evidence

Before registration, each of the 17 titles was checked against the actual Published Markdown body paragraphs. All occurrences are legitimate generic technical/discipline terminology or cross-reference wording (e.g. Scope, Boundary, Related Knowledge), not unpublished content leakage. Evidence excerpts from each permitted Published document are stored in each record's `evidence_or_context`.

## Changes

- Added 17 Approved D-30 records to `registry/title_collision_allowlist.yaml` with exact unpublished Node ID, exact title, exact permitted Published Node IDs, occurrence evidence, rationale, created_at, and decision_reference.
- Extended schema enum and validator allowlist to accept D-29/D-30 without relaxing exact-match, no-wildcard, or publishable-target checks.
- V6 exact allowlist check accepts both approved decisions; all leakage checks remain active.
- Added D-30 regression tests, including every mapping permitted-pass and unpermitted-fail coverage. Marked Batch 11 Handoff resolved.

## Validation

- `pytest build/tests` — all passed (see batch/session commit record).
- `validate.py --mode development|validation|production` — PASSED.
- Standalone production & development build verified.

## Outcome

Batch 11 resumed from Backlog sequence 61–66; KA-N-000009 (sequence 66) was not skipped.
