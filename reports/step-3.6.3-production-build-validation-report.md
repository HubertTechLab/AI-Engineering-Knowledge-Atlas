# Step 3.6.3 — Final Production HTML Build & Validation Report

- Date: 2026-12-17
- Repository HEAD at validation: `c7c93e12a738aeaaa1888bb5325f241414a09564` (plus this report set committed afterward)
- Build mode: `production`
- Build date override: `2026-12-17T00:00:00Z`
- HTML artifact: `dist/step-3.6.3-production/AI-Engineering-Knowledge-Atlas.html` (ignored by Git as a build artifact; manifest and checksum in same directory)
- Build summary JSON: `reports/step-3.6.3-production-build.json`
- SHA-256: `1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`

## Validation commands and results

| Check | Command | Result |
|---|---|---|
| V1–V6 development mode | `python build/scripts/validate.py --mode development --quiet` | PASSED — ERROR 0, CRITICAL 0, WARNING 0, INFO 1 |
| V1–V6 validation mode | `python build/scripts/validate.py --mode validation --quiet` | PASSED — ERROR 0, CRITICAL 0, WARNING 0, INFO 1 |
| V1–V6 production mode | `python build/scripts/validate.py --mode production --quiet` | PASSED — ERROR 0, CRITICAL 0, WARNING 0, INFO 1 |
| Full test suite | `python -m pytest build/tests -q` | 333 passed, 3 skipped, 0 failed (57.72s) |
| Production HTML build | `python build/scripts/build.py --mode production --out dist/step-3.6.3-production/AI-Engineering-Knowledge-Atlas.html --json reports/step-3.6.3-production-build.json --build-date 2026-12-17T00:00:00Z` | PASSED — Source V1–V5: ERROR 0/CRITICAL 0/WARNING 0/INFO 1; Artifact V6: ERROR 0/CRITICAL 0/WARNING 0/INFO 1 |
| Fixed-date reproducibility | second independent production build to `dist/_repro/...` with same `--build-date` | PASSED — identical SHA-256 `1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`, `REPRO=True` |

## Production artifact contents

- Build summary counts: 7 tracks, **118/118 modules with content**, 128 search entries.
- `included_node_ids`: **118 Modules + 3 Topics = 121 content nodes**.
- `excluded_node_ids`: empty `[]` — **no Draft or In Review content leaked** into Production.
- V4/V5 checks passed: Markdown/frontmatter, Resource and Resource Link foreign-key integrity, internal references and content lifecycle.
- V6 Production checks passed: D-29/D-30 collision validation active; zero non-publishable title leakage; standalone HTML artifact checks passed and the HTML remains self-contained/offline-capable under the existing reading-artifact architecture.
- Three skipped tests are pre-existing conditional skips for states not present after full publication (e.g., no remaining Draft set); no test was weakened to bypass a validation failure.

## Artifact integrity

The standalone HTML contains all authorized Published content (118 Published Modules + 3 Published Topics) and no unauthorized Draft/In Review bodies. Build reproducibility was verified with two independent builds under the fixed build date. No Push, Release Record or Git tag was created.