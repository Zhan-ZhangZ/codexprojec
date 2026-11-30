# 本地集成记录

- 上游：<https://github.com/Agentchengfeng/chengfeng-videocut-skills>
- 更新版本：Plugin v0.10.11 / bootstrap v0.5.3
- 更新提交：`a33b43e08c34fa8beeb5e78498e852f4e80975a5`
- 更新日期：2026-11-29
- 许可证：Apache-2.0

## 本次变化

- 新增第七个 Skill `chengfeng-videocut-workbench`，覆盖工程查看、词句定位、画面覆盖/移除、片段拆分裁剪移动、画布适配和回读。
- 工作台方法来自独立仓库固定快照，并以 `workbench-skill.lock.json` 记录来源 commit、包内路径和逐文件摘要。
- 既有六项 Skill 的 Runtime 准备合同更新为兼容下限 0.4.10、公开下载 v0.4.11。
- 工作台 Skill 要求 Runtime >=0.5.9；当前公开 v0.4.11 不满足时必须停止。

## 本地适配

- 保留 Marketplace 引导器、Plugin 清单、MCP 服务、dist、public、Runtime 合同、七个 Skill、工作台导入脚本和来源锁文件。
- 保留自研根路由并更新至 v0.10.11。
- 剔除 `.git/`、`.gitignore`、`.gitattributes`、CI、Integration test 与 Plugin 内 `*.test.cjs` 测试脚本。
- 因上游测试脚本未随技能发布，Plugin `package.json` 移除仅用于开发测试的 `test` 脚本，保留可执行的 MCP `smoke` 与工作台来源检查入口。

## 已知问题

- Plugin 版本、Runtime 版本和真实工作台能力是三条独立验收线；本次只验证文件结构、Node 语法、来源锁和引用闭包，不安装桌面 Runtime、不执行实际剪辑。
- `npm ci` 时上游锁文件的依赖树报告 9 项安全公告（4 moderate、4 high、1 critical）；为避免制造上游分叉，本次未运行 `npm audit fix`。真实部署前应按组织安全策略评估并等待上游修复。
