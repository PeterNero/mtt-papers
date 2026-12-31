# Modal Triplet Theory Papers

## 31 December 2026: 31 revised preprints

Start with the [dated paper index](releases/2026-12-31/README.md).
[Full Q79, manuscript 12](releases/2026-12-31/056/main.pdf) asks what a
last encounter can reveal about a shared geometry. [From MTT to a
Standard-Model Sector, v13](releases/2026-12-31/084/main.pdf) calculates
the three quark mixing angles under the selected input rules and tests
the phase separately. See the [roadmap](releases/2026-12-31/071/main.pdf)
for the remaining physical assumptions and the
[arithmetic checks](releases/2026-12-31/checks/README.md) to reproduce
the tests. Use the newest dated edition for each title.

## 29 December 2026: 43 revised preprints

Use the [edition index](releases/2026-12-29/README.md) for the papers in
this release. It links the exact Zenodo versions, PDFs, TeX sources and
readable text. For these titles, the dated editions supersede the versions
in the original flat catalogue.

[Full Q79, manuscript 11](releases/2026-12-29/056/main.pdf) asks whether a
second particle can detect a change left by an earlier encounter. The
calculation distinguishes a material response from a comparison that moves
with the geometry. It does not show which one nature selects. See the
[four arithmetic checks](releases/2026-12-29/checks/README.md) and
[proof inventory](releases/2026-12-29/145/main.pdf) for the scope of the tests.

## Original catalogue

The original catalogue uses one flat namespace under `papers/`. The former
numbered topic groups are not part of that model.

Each paper directory contains:

- the TeX source for that catalogue edition, with `main.tex` as entry point;
- `paper.md`, generated from that exact TeX entry point with Pandoc;
- `metadata.json`, including version, hashes, migration lineage and Zenodo data;
- source-side bibliography, style and media files required by the project.

The current authoring edition and latest public release are separate fields.
This matters when a corrected local TeX edition is newer than the edition
already released through the [MTT Zenodo community](https://zenodo.org/communities/mtt/records).

## Layout

```text
papers/<stable-paper-id>/
  main.tex
  paper.md
  metadata.json
  ...supporting source files

catalog/papers.json
catalog/zenodo-records.json
catalog/unmatched-zenodo-records.json
CATALOG.md
```

Zenodo records without a recoverable local TeX project are listed separately in
`CATALOG.md`; the migration never invents TeX source from a released PDF.

The old grouped tree remains migration provenance only. New paper work should
begin here and update an existing stable paper directory rather than create a
new topical group.

Projects listed under `native_projects` in `config/migration.json` are authored
directly in this flat repository and are preserved when the legacy corpus is
rebuilt. This is the path both for new works and for canonical successors that
must not recreate the old grouped authoring tree. A successor declares its
`superseded_project` and repository-local `revision_evidence`; migration then
excludes the legacy source while preserving its publication lineage.

## Rebuild

```powershell
python scripts/migrate.py --source-root C:\Users\nero_\Downloads\TEXPAPERS --refresh-zenodo
python scripts/verify.py
```

The verifier also checks that every paper declared to match its latest Zenodo
release has the exact published PDF checksum and size. It rejects accidental
inclusion of the separate commercial-book project or its companion artifacts.
Clone-portable LF-normalized text hashes are stored in
`catalog/portable-text-hashes.json`; rebuild them from committed paper sources
with `python scripts/build_portable_text_hashes.py --ref HEAD`.

Migration is deterministic with respect to the selected source files and the
cached Zenodo record set. It stages the complete flat paper tree before
replacing the previous generated tree.

## Paper Release Gate

Every paper release follows
[`PAPER_RELEASE_REQUIREMENTS.md`](PAPER_RELEASE_REQUIREMENTS.md), including
expository review, theorem ownership, title/abstract/revision separation,
artifact verification, and draft-only Zenodo synchronization.

Run the local gate with:

```powershell
python scripts/verify_paper_release_requirements.py
```

With the research console running, include read-only publication status and
metadata-preview checks:

```powershell
python scripts/verify_paper_release_requirements.py `
  --publication-api http://127.0.0.1:8791
```
