# Local patches

- 2026-11-29 upstream update to `v0.6.1` (`f4f38bfe295a3f768753857be9236cc3277c7dad`).
- Upstream has no root `SKILL.md`; added this thin router to the nested official skill at `skills/huashu-motion/SKILL.md`. The nested skill body and references are unchanged.
- Removed `docs/media/` (README showcase GIFs); README image links now point to immutable upstream raw URLs at the integrated commit.
- Removed upstream `test/`, `runtime/clip/test/`, `site/`, `scripts/`, and ignore/npm-pack metadata because they are development, evaluation, or repository-site assets, not needed to invoke the shipped CLI, runtime, studio, templates, examples, music library, fonts, or skill. `docs/CONTRACT.md` is retained because CLI/project code references it.
- The update adds the 3D runtime and templates, the default music library, expanded CLI audio/track helpers, Studio i18n, and new director/music guidance. All upstream runtime files are included; no author code was edited.
