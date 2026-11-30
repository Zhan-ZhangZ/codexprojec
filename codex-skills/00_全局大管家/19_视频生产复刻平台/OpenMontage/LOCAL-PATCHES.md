# Local patches

- 2026-11-29 upstream migration update to `OpenMontageInc/OpenMontage` at `2e003e65fa99a0f329478a2c1cdcf26bc481933a` (no release tag).
- Replaced the previous single-purpose managed entrypoint with a router for the current application-sized skill: 12 production pipelines, 100+ discoverable tools, 92 Layer-3 Agent Skills, Backlot, ink-theater, Remotion composer, schemas, styles, docs and project runtime code.
- Retained `.agents/skills/` at its canonical upstream path because project documentation, tool metadata and runtime references depend on that exact location.
- Removed `.claude/`, `.codex/`, `.cursor/`, `.github/`, ignore/CI/platform wrapper files, tests, and one duplicate Claude skill tree. `.claude/skills` differed from `.agents/skills` by only one file and would duplicate nearly the entire knowledge pack.
- Removed the 20MB root showcase film, a 16MB background video and a 20MB HyperFrames showcase asset used only by examples. HTML, still references and skill instructions remain.
- Kept source, pipeline manifests, stage director skills, tool registry/implementations, local runtime libraries, backlot, ink-theater, Remotion composer, schemas, styles, multilingual READMEs, documentation, licenses, environment examples and setup files.
- Upstream's migration is organization/ownership based; local skill name and folder remain `OpenMontage` for stable routing.
- The README architecture blocks still mention the upstream test tree and platform wrapper docs. Those paths were intentionally omitted from this distribution and are source-workspace references, not required inputs for pipeline execution.
- Python syntax compilation passed for the retained tree. Runtime tool discovery was attempted but stopped at the documented optional dependency boundary (`websockets` missing); install `requirements.txt` before executing the registry or production pipeline.
