# Paper Forensics 论文取证 / 学术诚信审计

> Audit the credibility and research integrity of academic papers **before** deep reading.
> 在精读论文之前，先审计其可信度与研究诚信。

Paper Forensics is a ready-to-use agent skill for screening academic papers, preprints, theses, datasets, figures, tables, citation lists, benchmarks, and source-data packages for signs of **fabrication, falsification, plagiarism, paper-mill production, AI-generated content, statistical inconsistency, image reuse/manipulation, benchmark leakage, irreproducibility, or suspicious provenance**.

Paper Forensics 是一个开箱即用的 Agent 技能（skill），用于筛查论文、预印本、学位论文、数据集、图表、引用列表、基准测试与源数据包，识别**数据捏造、篡改、剽窃、论文工厂产物、AI 生成内容、统计不一致、图像复用/篡改、基准泄漏、不可复现、来源可疑**等诚信风险信号。

---

## Philosophy 核心理念

Treat every audit as an **evidence-preservation and hypothesis-testing task**, not an accusation task. The goal is to find reproducible anomalies, estimate integrity risk, and identify the next decisive check.

每一次审计都被视为**证据保全与假设检验**任务，而非指控任务。目标是找出可复现的异常、评估诚信风险等级，并定位下一个决定性检查项。

- Separates **error / questionable practice / fabrication-compatible anomaly / established misconduct**. 区分错误、可疑操作、可兼容造假之异常、已定论的不端行为。
- Never infers intent from a suspicious pattern alone. 绝不单凭可疑模式推断作者意图。
- Prefers primary sources: publisher files, repositories, raw data, code, preregistration. 优先一手来源：出版商文件、数据仓库、原始数据、代码、预注册。
- **Recomputes rather than eyeballs.** 能重算就不目测。
- A failed detector is not exculpatory; a detector hit is not proof. 检测器未命中不等于清白，命中也不等于实锤。

## Features 功能特性

| | |
|---|---|
| 🧭 **3 audit modes 三档审计模式** | Quick screen（快速筛查）· Standard audit（标准审计）· Deep audit（深度审计） |
| 📊 **Evidence grading 证据分级** | G0–G4 严重度分级 × low/medium/high 置信度 |
| 🔬 **Numeric forensics 数值取证** | `numeric_forensics.py`：固定比例 / 仿射关系 / 常数和差积 / 重复行列 / 低有效秩 / 末位数字分布扫描 |
| 🖼️ **Image forensics 图像取证** | `image_similarity.py`：6 种变换（水平/垂直翻转、旋转 90/180/270°）下的面板复用与拼接初筛 |
| 📚 **Domain playbooks 学科手册** | 10 个领域（生物医学/临床/化学/物理/心理社科/数学/CS-AI/人文/法律/地学）的舞弊模式与检查清单 |
| ⚖️ **Evidence & reporting rules 证据与报告规则** | 假阳性控制清单、措辞纪律、多重比较纪律、风险标签 |
| 📖 **Famous-case casebook 案例库** | Schön、黄禹锡、Stapel、STAP、Wansink、论文工厂等 12 个经典案例及可迁移的检测经验 |

## Repository structure 仓库结构

```
paper-forensics/
├── SKILL.md                        # Skill 主入口 / Main entry (frontmatter: name + description)
├── references/
│   ├── casebook.md                 # 经典不端案例与检测经验 / Famous cases & lessons
│   ├── domain-playbooks.md         # 10 学科舞弊模式与检查清单 / Domain-specific playbooks
│   ├── evidence-and-reporting.md   # 证据阶梯、假阳性控制、措辞纪律 / Evidence & reporting rules
│   └── sources-and-tools.md        # 诚信数据库、数据仓库、统计方法 / Integrity databases & tools
├── scripts/
│   ├── numeric_forensics.py        # 数值表异常扫描（lead generator，非判定器）
│   └── image_similarity.py         # 图像面板复用初筛（triage detector，非判定器）
└── agents/
    └── openai.yaml                 # OpenAI 风格 agent 显示元数据 / Agent display metadata
```

## Installation 安装

### As an agent skill（作为 Agent 技能）

Copy the `paper-forensics/` directory into your agent's skill folder, for example:

将 `paper-forensics/` 目录复制到你的 Agent 技能目录，例如：

```bash
# Claude Code / Codex
cp -r paper-forensics ~/.claude/skills/          # or ~/.codex/skills/
# DeepSeek Harness (DSH)
cp -r paper-forensics "$HOME/.dsh/skills/"
```

The skill is auto-discovered from `SKILL.md`'s frontmatter (`name: paper-forensics`). Restart the agent session to load it.

技能通过 `SKILL.md` 的 frontmatter（`name: paper-forensics`）自动发现，重启会话后生效。

### As a standalone tool（作为独立工具使用）

```bash
# Numerical scan 数值扫描（需要 numpy / pandas / scipy）
python scripts/numeric_forensics.py DATA.xlsx --sheet "Sheet1" --out audit.json
python scripts/numeric_forensics.py DATA.csv --out audit.json

# Image duplicate/reuse triage 图像复用初筛（需要 opencv-python）
python scripts/image_similarity.py panels/ --out image_pairs.csv
```

## Usage 用法

Ask your agent, for example: 直接对你的 Agent 说，例如：

- *"Check whether this paper shows signs of fabrication: <DOI / PDF / preprint link>"* — *"帮我查一下这篇论文有没有造假迹象：<DOI / PDF / 预印本链接>"*
- *"Audit the source data in this table for deterministic relationships."* — *"审计这个表格里的源数据是否存在确定性生成关系。"*
- *"Do these figure panels contain reused or manipulated images?"* — *"这些图版是否存在复用或篡改？"*

The agent will select the lightest sufficient audit mode (quick screen → standard → deep) and produce a structured report following the template in `SKILL.md`.

Agent 会选用最轻量且足够的审计模式（快速筛查 → 标准审计 → 深度审计），并按照 `SKILL.md` 中的模板输出结构化报告。

## Dependencies 依赖

| Script 脚本 | Packages 依赖包 |
|---|---|
| `numeric_forensics.py` | `numpy`, `pandas`, `scipy` |
| `image_similarity.py` | `opencv-python` (`cv2`), `numpy` |

Both scripts are **lead generators, not verdict engines** — always verify flagged cells/panels against the original files and their experimental meaning.

两个脚本都是**线索生成器而非判定引擎**——对命中的单元格/图版，务必回到原始文件与实验语义中人工核实。

## Evidence grading 证据分级

- **G0** — no material signal found 未发现实质信号（≠ 论文被证明没问题）
- **G1** — reporting / data-management issue 报告或数据管理问题（错别字、标签不一致、元数据缺失）
- **G2** — reproducible anomaly 可复现异常（不可能的算术、不存在的引文、源数据不匹配、重复图版）
- **G3** — strong fabrication/falsification-compatible pattern 强烈疑似捏造/篡改的模式
- **G4** — established misconduct / unreliable record 已定论的不端行为/不可靠记录

Every finding carries a confidence level: `low / medium / high`. 每条发现都带有置信度：低 / 中 / 高。

## Disclaimer 免责声明

Paper Forensics is an analytical aid for research-integrity screening. It does **not** determine whether an author committed misconduct, and its outputs must not be used as a basis for accusations by themselves. Intent can rarely be inferred from a PDF alone; institutional investigations and direct provenance evidence are the only authoritative sources.

Paper Forensics 是研究诚信筛查的分析辅助工具。它**不**判定作者是否构成学术不端，其输出本身也不得作为指控依据。仅凭一篇 PDF 几乎无法推断意图；机构调查与直接溯源证据才是唯一权威来源。

## License 许可证

MIT — see [LICENSE](LICENSE).
