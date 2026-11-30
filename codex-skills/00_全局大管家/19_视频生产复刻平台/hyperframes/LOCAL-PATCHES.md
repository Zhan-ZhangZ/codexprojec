# Local patches

- 2026-11-29 upstream update to `v0.9.106` (`767fc252c9fcf6cee58d0681873cbe4f62474717`).
- Upstream has no root `SKILL.md`; replaced the local thin router with the new nine-skill release layout. The canonical skill bodies, references, scripts, frame presets, and runtime contracts are reused from upstream.
- Added `reverse-any-video` and `style-sampling`; the previous 20-skill tree was superseded by upstream's nine published skills plus six repo-internal skills excluded from public installation.
- Removed monorepo packages, registry payloads, releases, plans, CI/development tooling, website catalog/public/images/Studio app, and package build artifacts because the CLI is distributed through npm and does not need the monorepo source to execute the skill.
- Removed embedded `*.test.mjs`, `scripts/tests/`, and the Remotion regression corpus as developer verification assets. The one prose reference to the removed corpus now points to the immutable upstream commit.
- Retained the upstream README, license/credits, plugin metadata, docs, deployment examples, canonical skills, and all executable skill scripts and resources.
