# Local patches

## 2026-11-29 upstream migration update

- Upstream moved from `krillinai/KrillinAI` to `krillinai/OpenCreator`, desktop release `v3.3.4` (`d4b882d0c02669025f97bb0ad78ef8586a698902`).
- Kept the public skill name and folder as `KrillinAI` for routing stability; the local router now points to the OpenCreator lineage and the `runtime/krillinai` core.
- Synchronized all seven upstream KrillinAI stage skills, the Go CLI/API runtime, configuration, prompts, language catalog, subtitle styles, Chinese product documentation, licenses, and fallback subtitle fonts.
- Removed Go `_test.go` files, the test VTT fixture, runtime verification scripts, the OpenCreator Web/Desktop applications, packages, Codex harness, template market, template preview videos, CI, plans, test reports, and build configs. The retained runtime remains independently buildable with Go.
- The local host has no Go toolchain during this update, so the retained runtime received source/import inspection and executable mode checks but no local compile claim. The upstream release and its own CI remain the compile evidence.
- The full OpenCreator desktop/web workspace is not duplicated in this skill. Users can obtain it from upstream releases; this package intentionally focuses on the video translation and dubbing capability.
- The root English and Chinese READMEs are focused integration guides because the upstream monorepo README describes the complete omitted workspace. `docs/zh/` is retained as the upstream Chinese product documentation; other language READMEs were removed to keep this runtime-focused package bilingual and avoid links into omitted marketing/application trees.
