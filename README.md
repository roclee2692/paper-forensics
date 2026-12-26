# Paper Forensics 论文取证 / 学术诚信审计

简体中文 | [English](README_EN.md) | [Deutsch](README_DE.md)

> 先审计论文的可信度与研究诚信，再决定如何精读。

Paper Forensics 是一个面向 Agent 的科研诚信筛查技能，适用于论文、预印本、学位论文、源数据、图表、引用列表和基准测试。它提供审计流程、学科检查清单、证据分级和两个可独立运行的 Python 脚本，用于发现值得复核的异常，而不是自动鉴定学术不端或 AI 生成内容。

审计流程还覆盖剽窃与论文工厂风险、引文真伪、基准测试泄漏、可复现性与来源追溯；这些是 Agent 辅助核查的范围，不代表两个脚本都具备相应检测功能。

## 核心理念

- 将审计视为证据保全与假设检验，而非指控；区分错误、可疑操作、与捏造或篡改相容的异常以及已确认的不端行为。
- 优先使用出版商文件、原始数据、代码、预注册和官方结论；记录从主张到原始证据的证据链。
- 能重算就不目测；主动检验最合理的良性解释。
- 检测器命中不等于实锤，未命中也不表示论文已经验证无误。

## 功能特性

| 模块 | 说明 |
|---|---|
| 三档审计 | 快速筛查、标准审计、深度审计，按问题选择 |
| 证据分级 | G0–G4 严重度及低、中、高置信度 |
| 数值取证 | 固定比例、仿射关系、常数和/差/积、重复行列、低矩阵数值秩、各小数位数字分布 |
| 图像取证 | 原图、水平/垂直翻转及 90/180/270° 旋转下的整图/图版复用线索；相关系数、dHash、可选 ORB |
| 学科手册 | 生物医学、临床、化学、物理/工程、心理/社科/经济、数学、CS/AI、人文、法律、地学/环境共 10 个领域 |
| 证据与报告 | 假阳性控制、措辞纪律、多重比较、风险标签 |
| 案例库 | 12 个案例或主题，包括 Schön、黄禹锡、Stapel、STAP、Wansink、论文工厂以及生成式 AI 法律引用错误；提供可检验的经验，不作类比定罪 |

## 仓库结构

- [SKILL.md](SKILL.md)：技能入口、流程、证据等级、报告模板。
- [references/casebook.md](references/casebook.md)：案例与经验。
- [references/domain-playbooks.md](references/domain-playbooks.md)：10 个领域的检查清单。
- [references/evidence-and-reporting.md](references/evidence-and-reporting.md)：证据与报告规则。
- [references/sources-and-tools.md](references/sources-and-tools.md)：数据库、数据仓库与统计工具。
- [scripts/numeric_forensics.py](scripts/numeric_forensics.py)：源数据数值异常扫描。
- [scripts/image_similarity.py](scripts/image_similarity.py)：图版复用候选筛查。
- [agents/openai.yaml](agents/openai.yaml)：OpenAI 风格的技能显示元数据。

## 安装

### 作为 Agent 技能

```bash
git clone https://github.com/roclee2692/paper-forensics.git
# 选择实际使用的宿主，仅在目标目录尚无同名技能时复制：
mkdir -p "$HOME/.agents/skills"
cp -r paper-forensics "$HOME/.agents/skills/"    # Codex
# Claude Code:
# mkdir -p "$HOME/.claude/skills"
# cp -r paper-forensics "$HOME/.claude/skills/"
# DeepSeek Harness:
# mkdir -p "${DSH_HOME:-$HOME/.dsh}/skills"
# cp -r paper-forensics "${DSH_HOME:-$HOME/.dsh}/skills/"
```

技能由 `SKILL.md` 的 frontmatter（`name: paper-forensics`）描述。实际发现机制取决于宿主及其版本；Codex 的项目级位置也包括 `.agents/skills/`，旧版本可能使用 `~/.codex/skills/`。如未发现技能，重新打开会话并检查宿主配置。参考 [Codex skills 文档](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)、[Claude Code skills 文档](https://code.claude.com/docs/en/skills) 和 [DeepSeek Harness skill filesystem](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md)。

### 独立运行 Python 脚本

```bash
cd paper-forensics
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install numpy pandas scipy openpyxl opencv-python
# 旧版 .xls 文件另需：python -m pip install xlrd

python scripts/numeric_forensics.py DATA.xlsx --sheet "Sheet1" --out audit.json
python scripts/numeric_forensics.py DATA.csv --out audit.json
python scripts/image_similarity.py panels/ --out image_pairs.csv
```

| 脚本 | 依赖与输入 |
|---|---|
| 数值扫描 | numpy、pandas、scipy；CSV、TSV（及制表符分隔 TXT），Excel .xlsx/.xlsm 需 openpyxl，.xls 需 xlrd。未指定 `--sheet` 时扫描所有 Excel 工作表。参见 [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)。 |
| 图像筛查 | numpy、opencv-python（或无 GUI 环境的 opencv-python-headless，二选一）；递归读取 PNG、JPEG、TIFF、BMP、WebP 等受支持的图像，转换为灰度。输入应为已提取的图版，而非整篇 PDF。 |

## 用法

例如向 Agent 提问：

- “帮我查一下这篇论文有没有造假迹象：<DOI / PDF / 预印本链接>。”
- “检查表格里的独立测量是否存在异常的确定性关系。”
- “筛查这些图版中可能的复用候选。”

由宿主 Agent 选择足够的审计模式，获取有权限的资料，依据 [SKILL.md](SKILL.md) 生成结构化报告。Python 脚本不会自动获取论文、核验引用、执行完整的科研复现或给出 G0–G4 等级。

## 方法边界与复核

- **数值：** 默认至少 4 个有效观测用于成对关系分析，最多保留 80 个数值列；数字分布诊断需要至少 50 个有限数值。检查 JSON 中的每个工作表是否有 `error`。由归一化、派生变量、共享对照、四舍五入等产生的关系可能完全合理。小数位均匀性检验必须结合测量精度与多重比较，不单独用作造假判据。
- **图像：** 默认先取排序后最多 300 个路径，跳过无法读取的图像，最多输出 200 个候选。相关系数取绝对值，dHash 和 ORB 是启发式指标；ORB 未做几何一致性验证。任一阈值达到即可进入候选列表，不是独立证据的联合确认。它不是专门的拼接定位、AI 生成检测或完整的裁剪复用检测器。
- **低信息图像：** 两张不同亮度的纯灰图也可能有相同 dHash。筛查前排除并记录空白或低信息图版，结合原始图像、比例尺、实验标签与共享对照复核。候选列表及其截断不能视为覆盖所有复用情况。
- **本次合成数据冒烟测试：** 在 Python 3.12、numpy 2.3.5、pandas 2.2.3、scipy 1.17.0、openpyxl 3.1.5、opencv-python-headless 5.1.0.95 下，同一 6 行 CSV/XLSX 返回相同结果且识别出 y = 3x；人工生成的图像及其水平翻转被识别，同时两张不同亮度纯灰图也因 dHash 距离为 0 而入选（相关系数和 ORB 均为 0）。这仅验证脚本行为，不是准确率、真实论文审计或完整宿主集成测试。

## 证据分级

- **G0**：已执行检查未发现实质信号，不证明论文有效。
- **G1**：报告或数据管理问题。
- **G2**：可复现异常。
- **G3**：与捏造/篡改相容的强异常模式。
- **G4**：已确认的不端行为或不可靠记录，需要相应官方结论或直接溯源证据。

每条发现另附低/中/高置信度。详见 [证据与报告规则](references/evidence-and-reporting.md)。

## 免责声明

本项目是科研诚信筛查的分析辅助工具，不判定作者是否构成学术不端。不得仅凭检测结果指控个人；通常需要检查原始来源、排除合理解释，并依赖适用的机构调查或确凿溯源证据。

## 许可证

MIT，见 [LICENSE](LICENSE)。
