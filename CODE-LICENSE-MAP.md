# Code License Map

This file is the authoritative, file-level boundary for the **Apache License, Version
2.0** grant described in `LICENSE`. Only the files explicitly listed below are
licensed under Apache-2.0. Everything else in the repository is excluded and is
governed by `CONTENT-RIGHTS.md` and `THIRD-PARTY-NOTICES.md`.

## Purpose

- Make the split licensing model of AI Engineering Knowledge Atlas executable and
  auditable: engineering code uses Apache-2.0; knowledge content and other project
  materials default to All Rights Reserved.
- Provide an exact list of covered file paths so that no directory, dataset, or
  entire repository is implicitly relicensed.
- Require deliberate registration before any future engineering file receives an
  Apache-2.0 grant.

## Apache-2.0 Scope

- **Covered license:** Apache License, Version 2.0. The complete, unmodified official
  text is in `LICENSES/Apache-2.0.txt`.
- **Covered subject matter:** project-authored engineering implementation only,
  namely the Python build pipeline and auxiliary scripts, Python validators, Python
  tests, repository hygiene and verification ledger checks, the build render template
  and static frontend assets, and the GitHub Actions CI workflow, each listed explicitly below.
- **Form of grant:** the listed files are licensed under Apache-2.0 to the extent of
  the rights held by AI Engineering Knowledge Atlas. No license is granted under
  Apache-2.0 to any other file, directory, data, or content.
- **No header requirement:** files are covered by this map without adding copyright
  or license headers to existing source files.
- **Directional rule:** inclusion in a directory that also contains listed files does
  not extend coverage to sibling or child files. Only an exact path match counts.

## Explicitly Covered Files

All paths are repository-relative and case-sensitive. Every path below exists in the
repository at the time of this registration (Step 3.6.6).

### Build Pipeline and Auxiliary Scripts (11 files)

```text
build/scripts/assemble.py
build/scripts/build.py
build/scripts/check_repo_hygiene.py
build/scripts/check_verification_ledger.py
build/scripts/mermaid.py
build/scripts/package.py
build/scripts/release.py
build/scripts/release_archive.py
build/scripts/release_gate.py
build/scripts/render.py
build/scripts/validate.py
```

### Validators (8 files)

```text
build/validators/artifact_validator.py
build/validators/collision_validator.py
build/validators/common.py
build/validators/content_validator.py
build/validators/file_validator.py
build/validators/reference_validator.py
build/validators/schema_validator.py
build/validators/taxonomy_validator.py
```

### Tests (13 files)

```text
build/tests/conftest.py
build/tests/test_build_pipeline.py
build/tests/test_cli.py
build/tests/test_collision_allowlist.py
build/tests/test_content.py
build/tests/test_content_batch_1.py
build/tests/test_pilot_pipeline.py
build/tests/test_publication.py
build/tests/test_references.py
build/tests/test_registry.py
build/tests/test_release_archive.py
build/tests/test_release_governance.py
build/tests/test_repository_finalization.py
```

### Build Render Template and Static Frontend Assets (3 files)

These files are the project-authored frontend implementation of the standalone
reader. They are distinct from the content-authoring templates under top-level
`templates/`, which are excluded.

```text
build/assets/css/atlas.css
build/assets/js/atlas.js
build/templates/index.html.j2
```

### GitHub Actions CI Workflow (1 file)

```text
.github/workflows/ci.yml
```

**Total explicitly covered files: 36.**

Registration history: 34 files at Step 3.6.6; `build/scripts/check_verification_ledger.py`
added on 2026-12-17 together with the Repository Change Verification Protocol
(`governance/repository-change-verification-protocol.md`); `build/scripts/mermaid.py`
added on 2026-12-17 for the build-time standalone Mermaid flowchart renderer
(35 → 36).

## Excluded Files and Directories

The following are **not** licensed under Apache-2.0. Unless a file appears in the
explicit list above, it is excluded; this section calls out the main categories for
clarity.

| Path or pattern | Category | Governing terms |
|---|---|---|
| `tracks/**` (including 118 Module Markdown documents and Track READMEs) | Knowledge content | All Rights Reserved (`CONTENT-RIGHTS.md`) |
| `topics/**` (3 Topic Markdown documents) | Knowledge content | All Rights Reserved |
| `registry/**` (nodes, taxonomy, taxonomy events, relationships, resources, resource links, title collision allowlist) | Knowledge Registry, Taxonomy and structured project data | All Rights Reserved |
| `schemas/**` | Data contracts and project specifications | All Rights Reserved |
| `config/**`, `build/config/**` | Project and build configuration, terminology data | All Rights Reserved |
| `governance/**` | Governance rules, policies and Decision Records | All Rights Reserved |
| `reports/**` | Review records, audit reports, build validation reports and evidence | All Rights Reserved |
| `releases/**` | Release process documents and historical candidate archives | All Rights Reserved |
| `docs/**`, `build/README.md`, `README.md`, `CHANGELOG.md` | Repository and project documentation | All Rights Reserved |
| `indexes/**`, `resources/**` | Index design notes and resource catalog documentation | All Rights Reserved |
| `templates/**` | Content-authoring templates (Module, Topic, Resource, Relationship) | All Rights Reserved |
| `dist/**` (including `dist/AI-Engineering-Knowledge-Atlas.html`, its `.sha256`, and `dist/manifest.json`) | Composite Standalone HTML reading artifact, its hash record, manifest and data output | Mixed: project-original content All Rights Reserved; Apache-2.0 only for identifiable code corresponding to an explicitly listed source file; third-party materials under their own terms |
| `requirements.txt` | Dependency manifest | Project material; each dependency follows its own upstream license |
| `LICENSE`, `LICENSES/**`, `CODE-LICENSE-MAP.md`, `CONTENT-RIGHTS.md`, `THIRD-PARTY-NOTICES.md` | Licensing and rights notices | Not project engineering code; `LICENSES/Apache-2.0.txt` is the unmodified official Apache-2.0 license text |
| `.gitignore`, `.gitattributes` | Repository configuration | Not registered as Apache-2.0 engineering code; All Rights Reserved |
| Any other file not explicitly listed above | Default | Not licensed under Apache-2.0; All Rights Reserved |

No excluded knowledge content, Registry data, Taxonomy data, documentation, report,
template, or third-party material may be represented as Apache-2.0.

## Third-Party Dependencies

The project does not vendor or relicense third-party dependencies. The Python
dependencies declared in `requirements.txt` (PyYAML 6.0.2, jsonschema 4.23.0, pytest
8.3.4, markdown-it-py 3.0.0, Jinja2 3.1.4) are installed separately by the user and
remain governed by their own upstream licenses. The GitHub Actions runner and actions
referenced by `.github/workflows/ci.yml` (for example `actions/checkout` and
`actions/setup-python`) are third-party services and actions under their own terms.

Apache-2.0 does not extend to any third-party dependency, tool, action, paper,
documentation, image, or data. See `THIRD-PARTY-NOTICES.md`.

## Future File Classification Rule

1. **Default exclusion:** any file added to the repository in the future is **not**
   licensed under Apache-2.0 by default, even if it is placed under `build/` or is a
   Python file.
2. **Explicit registration required:** a future engineering file becomes covered only
   after it is explicitly added to the "Explicitly Covered Files" list in this file,
   with its exact repository-relative path, in a dedicated commit or change that
   visibly updates this map.
3. **No bulk or directory grants:** adding a directory, glob, or general statement
   such as "all files under `build/`" does not grant an Apache-2.0 license. Each file
   must be listed by exact path.
4. **No relicensing of content:** new knowledge content, registry entries, governance
   records, reports, documentation, templates, HTML artifacts, data files, or
   third-party materials must not be added to this map; they remain All Rights
   Reserved or under their original third-party terms.
5. **Uncertain ownership stays excluded:** if ownership or the right to license a
   file is uncertain, it must not be added to this map.
6. **Removal:** if a listed file is removed, its entry should be removed or annotated
   accordingly; if a listed file is later found not to be project-owned or not
   suitable for Apache-2.0, it must be removed from this map.
7. **Consistency check:** changes to this map must keep the listed paths real and
   must not create an overlap with All Rights Reserved content.