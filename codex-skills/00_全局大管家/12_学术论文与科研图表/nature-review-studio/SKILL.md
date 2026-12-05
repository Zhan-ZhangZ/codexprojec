---
name: nature-review-studio
description: "面向 Nature 风格的多视角论文审稿、逐条回复与修订任务表生成工具。基于 1287 份 Nature 同行评审文件蒸馏，支持 PDF/DOCX/TXT 稿件审阅、审稿意见回复和离线知识库更新，并输出同名的 DOCX 与 Markdown 双交付。"
---

# Nature Review Studio

这是对上游 `mumdark/nature-review-studio` 的集成入口。上游作者入口保留在
`skill/SKILL.md`，详细工作流和知识规则保留在 `skill/references/`。

## 适用任务

- 用户给出手稿，希望进行 Nature 风格、多视角模拟审稿。
- 用户给出审稿意见，希望生成编辑信、逐条回复和修订任务表。
- 用户要求把新 PRF/PDF 语料入库、匿名化、蒸馏或更新知识库。

## 执行顺序

1. 先完整读取 `skill/SKILL.md`，再按任务读取 `skill/references/workflow.md`
   及对应的 review、response、渲染或质检参考。
2. 识别入口为 `review`、`respond` 或 `update`。同一请求包含多个入口时，
   按 `update → review → respond` 执行。
3. `review` 与 `respond` 先构造符合
   `skill/references/render-docx.md` 的 JSON payload，再调用本地渲染启动器：

   ```bash
   python3 scripts/run_review_renderer.py \
     --payload <payload.json> \
     --out <output.docx> \
     --language zh
   ```

   启动器会自动设置 `NRS_ROOT` 并把同 stem 的 `.md` 写在 DOCX 旁边。
   每次 `review` 或 `respond` 必须恰好交付这一对文件，不创建前言、覆盖报告、
   证据映射、对抗自检、分歧说明或编辑决定等附加文件。
4. `update` 使用离线管线：

   ```bash
   python3 scripts/run_pipeline.py \
     --input <pdf-directory> \
     --out <snapshot-directory> \
     --anonymize
   ```

   `update` 需要运行环境中有 `pdfplumber`。输出是新快照和更新摘要，不生成
   DOCX/Markdown 审稿交付件。

## 路径与依赖说明

- 所有相对路径都以本技能根目录为基准。上游文档中的
  `build/pipeline/...`、`nature_open_peer_review/build/pipeline/...` 是旧版
  路径；在当前集成中分别对应 `scripts/...` 和本技能根目录。
- DOCX 渲染依赖随包的 `scripts/python_docx/`。该包内含 Windows CPython 3.11
  的 `lxml` 扩展。非 Windows 环境应安装原生 `lxml`，并统一通过
  `scripts/run_review_renderer.py` 启动，以预加载原生扩展。
- PDF 文本提取依赖 `pdfplumber`。扫描版 PDF 若没有文本层，当前上游脚本只在
  管线中留下 OCR 标记，不会自动完成 OCR；应先提供可提取文本的 PDF 或 OCR 后文本。
- 不复制历史审稿原句，不暴露案例身份；正式文件只使用蒸馏后的规则和聚合信息。

## 关键文件

- `skill/SKILL.md`：上游作者入口与双文件输出契约。
- `skill/references/workflow.md`：三个入口的编排逻辑。
- `skill/references/review-axes.md`：12 个审稿问题轴和审稿人集合选择。
- `skill/references/response-axes.md`：21 种回复策略和 8 种任务状态。
- `skill/references/render-docx.md`：payload schema 与渲染约束。
- `skill/references/adversarial-checklist.md`：内部静默质检清单。
- `knowledge/`：聚合索引和快照来源信息。
- `scripts/`：渲染、PDF 提取、分段、匿名化、蒸馏和快照维护代码。

集成差异、已删除的开发文件和已知上游问题见 `LOCAL-PATCHES.md`。
