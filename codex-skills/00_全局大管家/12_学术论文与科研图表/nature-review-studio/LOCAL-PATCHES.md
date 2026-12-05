# Local Integration Patches

## Upstream

- Repository: https://github.com/mumdark/nature-review-studio
- Integrated commit: `665eca9123226a6bc492243a0ad2b365a4867abc`
- Upstream commit date: 2026-08-29
- Upstream release: v1.4.1
- Chinese source: upstream `README.md` reused unchanged; `README_EN.md` also kept.

## Local adaptations

1. Added root `SKILL.md` as a thin Codex Skills router because the upstream skill
   entry is nested at `skill/SKILL.md`. The upstream entry and references are
   preserved; the router documents the actual integrated paths and required
   execution order.
2. Added `scripts/run_review_renderer.py`. It sets `NRS_ROOT` for the flat
   package and preloads platform-native `lxml` before calling the unchanged
   upstream `scripts/render_review_docx.py`. This is needed because the bundled
   `scripts/python_docx/lxml` contains only Windows CPython 3.11 binary
   extensions.
3. Added this patch record for traceability and future upstream updates.

## Files removed as development-only or redundant

- `.git/` and `.gitignore`: nested repository metadata and ignore rules.
- `tests/`: upstream development tests; they are not used by the runtime skill.
- `output/`: sample generated DOCX/Markdown artifacts.
- `pdfs/`: an empty PDF staging folder containing only `.gitkeep`.
- `skill/README.md`: an older duplicate skill README with stale project paths.
- The two upstream release-history Markdown files.
- `install.ps1`: legacy installer that copies the nested skill to a global
  directory and is not used by the manifest/catalog delivery model.

The retained runtime surface is the author skill, six references, four
knowledge indexes, review/respond/update scripts, and the vendored
`python-docx`/`lxml` dependency tree. Seven Windows CPython 3.11 `.pyd`
extension files are intentionally force-staged because the root
`.gitignore` would otherwise omit runtime bytes.

## Known upstream issues

- Runtime documentation still mentions legacy paths such as `build/pipeline/`
  and `nature_open_peer_review/build/pipeline/`. The integrated router points to
  the actual `scripts/` paths.
- `render_review_docx.py` resolves its root by looking for
  `knowledge/cases.jsonl`, which is intentionally absent from the release.
  The integration launcher fixes this by setting `NRS_ROOT`.
- The vendored `lxml` tree targets Windows CPython 3.11 and fails on macOS with
  `cannot import name 'etree'`. Use the integration launcher with a native
  `lxml` installation on non-Windows systems.
- The upstream tests calculate shared roots incorrectly when executed from the
  flat release. They are not copied into this integration.
- The upstream repository does not contain a root license file. Redistribution
  permission must be confirmed by the repository owner before publishing this
  integration to a public surface.

## Verification

- Upstream version pin: v1.4.1.
- Rendering smoke tests in English and Chinese both produced a non-empty DOCX
  and same-stem Markdown companion. The integrated wrapper and
  `python-docx` renderer completed with exit code 0 in both languages.
