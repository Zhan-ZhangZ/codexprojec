# LOCAL-PATCHES

## 覆盖来源

- 上游仓库：<https://github.com/nexu-io/openmotion>
- 固定提交：`05a28737dc8e12da3909219b81eda812c99a112e`
- 上游提交日期：2026-11-27
- 集成日期：2026-11-29
- 上游身份：该仓库由 `nexu-io/html-anything` 更名而来；本地正式技能名和目录已同步
  改为 `openmotion`，旧名称不作为别名保留。

## 本地适配

1. 上游没有顶层 `SKILL.md`，工作流位于 `skills/openmotion*`。根目录新增薄路由入口，
   保留九个上游子技能原文，不复制或改写其正文。
2. 保留根目录中英文 README、Apache-2.0 LICENSE、完整 `skills/` 和产品文档；
   `README.zh-CN.md` 复用上游中文原文并增加技能包边界说明。
3. 默认接入路径是 Cloud Streamable HTTP MCP，技能正文通过 MCP resources 动态读取，
   不依赖本地应用进程。技能包因此保留文档和可调用 Skill，不附带 OpenMotion 全栈应用、
   Studio、Library 模板、构建、测试或部署实现。
4. 未收录：
   - `docs/reviews/`：开发阶段界面截图、交互状态和评审记录，不属于技能运行链路；
   - `docs/readme/**/*.mp4`：LFS 视频样本，MCP 无法还原 LFS pointer；README 所需
     动图仍由上游内容分发 URL 提供；
   - `docs/readme/media/manifest.json`：仅登记上述未收录 LFS 文件；
   - 应用源码、Studio、Library、测试、CI、桌面端、构建产物和可选媒体。
5. 明确的 Markdown 链接若指向未随包发布的上游目标，改为固定提交 URL；代码片段中的
   项目内路径保留作者原文，作为本地源码或运行时说明，不伪造可执行链接。
6. 仅清理两处上游空白格式（文件末尾空行和行尾空格），不改变指令内容。

## 引用扫描结论

- 使用 `integration_check.py --refs` 扫描保留文档，共 664 处工作区未命中的相对引用。
- 其中 235 处是在描述本次未收录的应用源码、Studio、Library、脚本、部署或测试路径，
  属于有意剔除的本地源码/开发资料；Cloud MCP 执行链路不依赖这些文件。
- 188 处是上游文档对运行期生成文件、项目内文件或简写路径的引用；241 处在上游完整
  源树中同样不存在或不按当前相对路径解析。
- README、安装指南、九个子技能正文及其实际 MCP resources 引用保持可用；未修改上游
  代码路径的语义，避免把代码片段误写成不可执行的 URL。

## 已知边界

- 本技能包支持直接连接 OpenMotion Cloud MCP，不提供本地 Studio 或自托管运行时。
- 本地源码、Docker、旧版 npm 和仓库开发说明属于上游能力文档；需要这些路径时从固定
  上游提交获取完整仓库，不要把本技能包当作可启动的 OpenMotion 应用。
- 上游实际成片质量、付费模型可用性、授权状态和用户视觉验收仍取决于工作区、模型配置
  与真实产物，不能由文档或 MCP 连接成功推定。
