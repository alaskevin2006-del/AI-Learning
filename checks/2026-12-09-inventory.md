# AI-Learning 资料盘点 · 2026-12-09

本次处理 inbox 的 18 个文件。17 份有独立内容；11 月 30 日授课稿与原计组目录中的一份文件逐字节相同，两条旧路径指向同一份授课原文。全部依据来自本地工作区，教学规则与历史会话正文保持原样。

## 课程与材料

| 课程 | 受管 Markdown / 结算段 | 可用材料与缺口 |
|---|---:|---|
| 计算机组成原理 | 99 / 22 | 第一至四章有地图，第一至三章有 state/issues。第三章表格主要是 M01 的已合并视图；后续两份结算及 M05、M06 检查点需一起读取。第四章已有四段结算与累计复习材料，逐项状态、候选问题仍待核定。第五章已有三个累积检查点，尚无正式章节地图、学习段及配套复习源/PDF。[课程入口](../courses/coa/coa--index.md) |
| 离散数学 | 8 / 1 | 图论地图、当前视图及 M01 历史证据可用。记录中的下一入口为 M02 度数与握手定理。[课程入口](../courses/discrete-math/discrete-math--index.md) |
| 酶促生化反应计算机 | 11 / 1 | 已有科研入门地图、状态、问题及阶段结算。M01–M05 有学习记录，M06 仅预览，未取得独立验收。[课程入口](../courses/biochemical-computing/biochemical-computing--index.md) |
| 数据结构与算法 | 6 / 0 | 新增统一入口与第 1、2、4、5、6 章教学地图。第 3 章未见独立地图；仅有地图不足以判断学习或验收进度。第二章原候选课程名 data-structures，仅派生地图的元数据改为 dsa，正文和原件均保全。[课程入口](../courses/dsa/dsa--index.md) |

授课逐字稿按“日期-内容-授课逐字稿.md”放在 [teaching/coa](../teaching/coa/)。四次分别涉及计算机系统概论、性能指标与数制、机器数编码与移码、进制转换与校验。保留说话人、时间戳、口语及原转写错误。教学设计研究的三份笔记从旧规则快照目录移至 [history/design/20261205](../history/design/20261205/)，与冻结的规则快照分开。

## 明确的缺口与版本差异

- **历史证据**：计组第二章 M04 的 5308b9 结算及认知记录仍被后文引用但无法定位。第四章的三条短形式前序 ID 已核实指向同课程现有结算。
- **过程证据**：第三章现有增量 04 指向前一份 M06 增量 03，未找到同名材料；04 和它实际引用的 WebP 已按相对路径放在一起。M04 专题讲义和完整逐字对话仍是历史归档说明所列缺口。第五章目前从 M06 的组合练习恢复，两个较早的 M01、M03 检查点保留，不计成三个正式学习段。
- **复习材料**：本次第 1–4 章的 PDF 分别有 6、6、13、11 页，原位置的版本分别有 9、8、5、9 页。四组文件哈希和提取文本均不相同。本次未找到可证实对应这四份新版 PDF 的 Markdown；保留在 [pending-source/20261208](../review/coa/pending-source/20261208/)。第一、二章原位置也只有 PDF，第三、四章保有原有源和 PDF。
- **资料范围**：以上为可定位的档案或引用缺口。课件、习题、答案主要在网页 GPT 项目来源；本次未核验该环境。节选、重建、未注明完整性的对话继续沿用原标记。

## 工具清单与运行状态

| 入口（在仓库根运行） | 用途与边界 | 本次验证 |
|---|---|---|
| 导入下载区.cmd；python import-downloads.py --preview | 快捷入口调用同一接收器；可加 --source 指定来源。识别课程并复制到 inbox。现在识别 dsa 和原先的 data-structures；支持已识别笔记明确链接的同目录图片。 | Windows 入口预览、接收与去重、别名和图片筛选通过 |
| python archive-learning.py 文件路径 [--apply] | 预检/发布正式增量证据。已有课程的地图差异、普通会议稿和过程检查点需单独审核归类。 | 首次建课、散装 Markdown、重复/冲突、无效引用、缺结算、错误 ZIP 路径通过 |
| python review-learning.py 课程 章节源 [--base 基线] [--apply] | 检查旧源、渲染并发布 Markdown/PDF。缺源不得覆盖。 | 两版真实 PDF 生成及缺源保护回归通过 |
| python checks/check_repository.py | 只读检查受管档案、课程索引和证据链接，与导入器共用前序 ID 解析。 | 124 个受管档案、0 个结构问题、2 个缺失目标，预期退出码 2 |
| python checks/test_local.py | 隔离回归，样本不写入真实课程。 | 9 项通过，其中 2 项为本次具体回归 |
| sync-to-github.bat --verify-only --no-pause | 核对远端；无参数运行可提交并推送，应先检查工作区范围。 | 临时本机远端核验通过，正式远端本次未推送 |
| python checks/workspace-audit.py 模式 工作区 快照目录 | snapshot 创建外置原字节 ZIP 与 SHA-256 清单；compare 出逐文件变化、等内容去向和文本差异；restore 只恢复到空目录。工作树含未跟踪文件，不含 .git。 | 快照、逐文件复核及隔离恢复实测 |

## 变更验收与回滚

本次外部凭据在同级目录 **AI-Learning-audit-20261209**。before.json 与 before.zip 保存修改前清单和原件，moves.json 保存确切的新旧路径。comparison.csv 包含整理后的路径、前后 SHA-256 及等内容去向；text.diff 可集中审阅改过的同路径文本。新增资料的含义见上方清单。第二章派生地图另与原候选文件逐字节对照；规则文件应在对照清单中显示 unchanged。

日后整理前用 snapshot 指向新的外部目录，整理后对同一目录执行 compare。优先查 missing、edited 及来源不明的 new。文本正文或脚本被编辑时结合差异和回归测试审核；哈希相同证明字节未变，哈希本身不能证明改写后语义等价。需回滚时以 restore 恢复到空目录，再按 moves.json 和 comparison.csv 有选择地复原；这样可以保住整理后用户新增的内容。

入口采用 GitHub README 的相对链接做法，差异采用 Git/统一 diff 的行级呈现，归档验证使用 Python 标准库 SHA-256。[GitHub README 指南](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) · [Git diff](https://git-scm.com/docs/git-diff) · [Python hashlib](https://docs.python.org/3/library/hashlib.html)

本次实际恢复并验证 194 份原文件。165 份留在原路径且字节相同，22 个旧路径都有相同字节的明确去向；其余 7 份为上述工具修复及入口更新。其中 README、计组索引、第三章状态的全部原字节仍是新文件的前缀。四份现行规则与网页项目指令均没有内容变更。
