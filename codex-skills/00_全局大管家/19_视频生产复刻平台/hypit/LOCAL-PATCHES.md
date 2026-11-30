# Hypit 集成本地补丁说明

## 2026-11-29 上游更新

- 当前上游版本：`v0.3.5`（`e4abc8b246e72600fc186d881fa831074e1060f5`）。
- 按 0.3 语义模型重新覆盖 `skills/hypit/`：新增 Visual Clips、Audio Clips、Prompt Kits、Snapshots、Fonts/Text、运行环境与 0.3 迁移文档。旧版 performance、sound、media-presentation、audio-presentation 参考已由上游重组，不再保留过期平行入口。
- 同步新版 docs、examples、bin、scripts、根文档、包元数据以及 0.3 / 0.3.1 迁移指南；新增 Noiz TTS、Voice Clone、HypiHub/BYOK、视觉/音频源时间采样和纯代码渲染路径。
- 保留 4 个正式参考项目、2 个组件/Provider 脚手架及多组换角色、换主题、换语言等变体和全部必要资产。
- 移除 `.github`、`.claude`、`.codex`、所有 `.gitignore`/`.gitattributes`、`.node-version`、`.puppeteerrc.cjs`、根 `packages/`、根 `test/`、示例内 `test/`、`scripts/test/`、根 workspace 锁文件和 VitePress 构建配置。示例自身用于 `npm ci` 的 `package-lock.json` 仍按上游保留。其运行实现通过 npm Distribution 安装，被剔除路径不参与当前技能调用。
- `bin/hypit.mjs` 与 shell launcher 已通过语法检查。它们需要用户已有的 `@hypit/hypit` npm 安装或项目内 Distribution；仅复制技能包不会安装运行时。

## 引用与已知边界

- 当前保留树中的死链均为运行产物占位、示例中的抽象类型名、项目内生成文件，或被上述开发基建剔除后的叙述性引用；没有缺失的技能入口、reference 或示例运行资产。
- 官方文档中的自定义 Provider/Studio 本地化链接仍按上游写法描述源码 checkout；本技能包不含这些 npm workspace 源码，实际排障时应对照固定上游提交 `e4abc8b246e72600fc186d881fa831074e1060f5`。
- 示例中的生成请求、费用、账号和凭据仍需用户明确授权。迁移指南不授权重新生成已接受素材。
- 不修改上游技能和脚本逻辑；新版语义模型以 `skills/hypit/SKILL.md` 及其 references 为准。

## 首次集成历史

- 首次集成为 `v0.1.8`，已按 npm 分发布局保留技能、文档、示例、启动器和发布辅助脚本，剔除 workspace、测试与多平台重复安装占位。
- 本次更新继续沿用该本地边界，不重新引入整棵 monorepo。
