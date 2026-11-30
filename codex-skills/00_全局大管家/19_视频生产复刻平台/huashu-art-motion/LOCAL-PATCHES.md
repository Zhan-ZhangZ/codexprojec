# Local patches

- 2026-11-29 upstream update to `v1.3.1` (`9febcecee7e146cc2785beead188a5ae0e21eb65`).
- Reused the upstream root `SKILL.md` and synchronized its new `name`/`description` with the manifest and English discovery catalog; the author body is otherwise unchanged.
- Per the earlier local integration decision, retained the complete upstream examples, artwork, showcase assets, fonts, `reference_films/`, tests, fixtures, scripts, and multilingual README files.
- Removed only `.git`, `.github/`, and the upstream `.gitignore` because nested Git/CI/ignore files conflict with the source repository and MCP delivery. The two corresponding hashes were removed from `release-manifest.json`.
- Upstream adds 16 transferable style studies, styles 37–55, a medium/character composition layer, portrait-stage tests, voice review tooling, clip linting, and the Japanese README. No upstream runtime or test code was modified.
