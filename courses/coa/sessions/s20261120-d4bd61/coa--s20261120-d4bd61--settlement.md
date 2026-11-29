---
schema_version: 1
id: coa--s20261120-d4bd61--settlement
type: settlement
course_id: coa
title: 阶段结算
session_id: s20261120-d4bd61
created_at: '2026-11-20'
map_revision: 1
kind: learning
mode: initial
scope:
- coa--ch01--m01
- coa--ch01--m02
- coa--ch01--m03
- coa--ch01--m04
- coa--ch01--m05
- coa--ch01--m06
status: partial
---

<a id="source-40"></a>

# 学习结算｜第一章 计算机系统概论

- **会话编号**：`2026-11-20_001`
- **课程**：计算机组成原理
- **归档类型**：一次完整学习会话的结果快照（不随以后学习改写）
- **依据**：本次上传的学习历史及同一对话中继续发生的专项验收、自由复述、补充讨论。对后续发生的活动不回写历史原始资料。
- **总体结论**：六个核心模块均已接触并完成不同程度的诊断；核心基础多数可独立应用，第一章**尚未完成全部课件内容的覆盖与验收**，不能标记整章完全掌握。

## 一、已学习范围

| 模块 | 核心内容 | 本次结果 |
|---|---|---|
| 1 发展及课程定位 | 人工计算、机械计算、ENIAC/EDVAC、存储程序、四代器件 | 基础诊断通过；历史细节与摩尔定律覆盖不足 |
| 2 系统组成与层次 | 软件与硬件、功能抽象、编译汇编、操作系统位置 | 基本理解；功能层次仍有深入疑问 |
| 3 冯·诺依曼及结构 | 五大部件、存储程序、以存储器为中心、CPU/主机 | 核心组成已独立复验；原结构图信息流待补 |
| 4 从问题到程序 | `ax²+bx+c`、指令系统与程序、Horner 法 | ACC 追踪、计算重组已独立复验；原二进制指令表未充分验证 |
| 5 主要部件与执行 | ALU/ACC/X、PC/IR/MAR/MDR、LOAD/STORE、取指执行 | 关键寄存器和读写数据流已独立复验；控制信号与数据通路仍需巩固；MQ 及乘除法待补 |
| 6 技术指标 | 存储容量、bit/Byte、主频、CPI、执行时间 | 容量与时间数值计算已独立复验；单位概念的口头表达仍不稳定；部分指标未学完 |

## 二、已获得的独立掌握证据

- 能自主说明五大功能部件的存在理由，正确给出 `CPU=运算器+控制器`、`主机=CPU+主存`。
- 能区分 PC、IR、MAR、MDR、ACC、ALU 的基本职责，明确 MAR 只暂存地址、ALU 运算而 ACC 暂存结果。
- 经过反复纠错后，独立完成 LOAD 取指与取数过程、STORE 写地址与写数据的专项复验。
- 能独立跟踪 `LOAD a → MUL x → ADD b → MUL x → ADD c` 的 ACC 状态。
- 能解释 `(ax+b)x+c` 的中间结果复用和额外访存减少。
- 能在新例题中计算 MAR/MDR 对应的按字编址存储容量，并正确转换 bit 与 Byte。
- 能独立计算 `执行时间=指令数×CPI/主频`，得到正确时间结果。
- 完成一次**自由闭卷整章复述**，可按“计算自动化 → 存储程序 → 五大部件 → 指令与程序 → 取指执行 → 性能指标”建立初步自有叙事链。

## 三、未稳定掌握的内容

- 自由复述中仍把 CPI 的单位说成 GHz，MIPS 的定义一时记不起来；虽然计算已通过，但不能判定术语掌握稳定。
- PC 当前取指地址与更新后的下一条指令地址之间的时间关系仍需避免“永远保存下一条”的绝对化说法。
- CU 发出控制信号、实际数据经过硬件数据通路这一分工目前是**解释后理解，未做新独立验收**。
- 计算机系统功能层次、操作系统与高级语言/汇编语言的关系，仍有待进一步梳理。
- 在后续讨论中混淆过假想机器的六条基本指令：实际为**取、存、加、乘、打印、停机**；待下次独立复验。

## 四、尚未充分讲授或未独立验收

- 1.1：算筹/计算尺/机械计算器的具体细节、电子计算机各代典型代表、摩尔定律、我国计算机发展。
- 1.1：操作系统层次、虚拟机器与微程序机器的原图及相互关系。
- 1.2：运算器中心与存储器中心的原图数据流、完整二进制指令格式及完整程序表。
- 1.2：乘除法器的 ACC、MQ、X 分工和部分积/笔算乘除法（曾补讲，但未完成充分验收）。
- 1.2：吉普森法、IPC、MIPS、FLOPS 等指标的完整覆盖与辨析。
- 1.2：P32—34 原始硬件信息流图的系统性重建。

## 五、学习方式与材料反馈

- 首次讲授应先给出**全章节地图**；每模块固定输出：一句话目标、核心知识点、必须理解、配套课件图示与案例、后续补充内容。
- 新术语第一次出现提供**中文/英文全称/缩写/功能**，新单位先解释数量级。
- 讲完整模块再集中诊断；题目必须自包含，不强迫学生翻上文。
- 学完须由学习者**不依赖提示整体复述**，AI 再分析概念错误、结构断裂与未覆盖范围。
- 保留原始复述和历史错误，不用 AI 修订稿替换；建立独立的当前进度文件，以便跨会话续学。

## 六、下次续学入口

1. 先读取本次 `学习结算.md`、`认知疑问与误解.md` 及课前教学地图；无需重读完整历史。
2. **优先恢复主线**：请学习者口头解释“存储程序怎样变成实际的取指、译码与执行”，将部件和运行过程连成闭环；不要重新考已经通过的基础算术题。
3. 再按原课件遗漏清单补齐内容：结构数据流图 → 乘除法寄存器/笔算乘法 → 系统层次 → 历史/摩尔定律 → 其他指标。可依学习目标调整顺序，但不得默默删项。
4. 新学习另建会话 ID 和独立档案；**不修改本次的原始历史、独立复述或结算**。章节级动态状态另行汇总。

## 七、文件间引用

- `01-独立复述.md`：本次自由复述全文与结构诊断。
- `02-认知疑问与误解.md`：历次真实错误、疑问、复验状态与后续优先级。
- 原始上传档案：`2026-11-20_001_第一章 计算机系统概论 学习历史.md`（不改动）。


<a id="source-38"></a>

# 认知疑问与误解档案｜第一章 计算机系统概论

- 会话：`2026-11-20_001`
- 材料依据：用户上传的完整学习历史、同一对话中其后的专项复验与补充讨论。
- 记录规则：**实际错误 ≠ 合理疑问 ≠ 类比 ≠ 教学遗漏**；只有独立作答能证明掌握，AI 讲过不算。
- 状态：**已独立复验** / **已解释未独立验收** / **待后续学习** / **教学改进**。状态只表示本次学习结果，不代表延迟保持。
- 本文是会话结束后的派生档案，历史原话在 `2026-11-20_001_第一章 计算机系统概论 学习历史.md` 中保留。

## 一、实际发生过的误解与错误

| ID | 核心问题 | 曾出现的错误/不完整理解 | 校准后的结论 | 本次最终状态 |
|---|---|---|---|---|
| CO01-E01 | CPU、主机、存储器的归属 | 曾写出“主机 = CPU(运算器+主存)+辅存” | 课件简化模型：CPU=运算器+控制器；主机=CPU+主存；辅存不包含在这一定义的主机内 | **已独立复验**（历史错误回归测试第5题） |
| CO01-E02 | MAR、MDR、PC、IR 分工 | 曾把 MAR 称为指令寄存器、放到控制器内，混淆 PC 与 IR | 课件模型：PC、IR 在控制器；MAR、MDR 在主存储器；MAR 暂存地址，MDR 暂存访存信息，IR 保存当前指令 | **已独立复验**（8题回归第3题） |
| CO01-E03 | PC 更新顺序 | 多次担心 PC 自增后会错误地从下一地址取当前指令 | 先把本次待取指令地址送入访存路径；PC 可以在取指过程中更新为顺序后继地址，跳转则更新为目标地址 | **基本通过**；后续完整复述仍用了“永远下一条”的不严谨表达 |
| CO01-E04 | 指令地址与数据地址 | 执行 LOAD 时偶尔把 PC 给出的指令地址与 IR 里的操作数地址混淆 | 取指由 PC 指向指令；执行 LOAD 则使用 IR 中操作数地址访问数据 | **已独立复验**（最终 LOAD 两阶段） |
| CO01-E05 | STORE 地址与数据 | 曾将 `STORE 70, ACC=15` 误说成把 70 作为数据存入地址 70 | IR 的地址码 → MAR；ACC 的数值 → MDR；随后按 MAR 地址写入 MDR 数据 | **已独立复验**（最终 STORE 题，转述地址略有偏差） |
| CO01-E06 | CU 控制与数据流 | 曾用“CU 把 MDR 的数据存到 ACC”描述，疑惑数据是否实际经过 CU | CU 发出控制信号；数据走主存—MDR—ACC 等数据通路，不必穿过 CU | **已解释未独立验收** |
| CO01-E07 | ALU 与 ACC | 曾不确定 ALU 执行运算还是搬运，混淆 ALU 与 ACC | ALU 执行算术逻辑运算；ACC 暂存操作数、中间结果；X 暂存另一操作数 | **已独立复验**（8题回归第3题） |
| CO01-E08 | 指令系统与具体指令 | 曾把指令系统说成“物理实在”，把地址码说成“如何操作数据” | 指令系统是机器可识别指令及其规则的集合；操作码表明操作，地址码常指操作数位置；程序有组织和控制流程 | **基本通过**（8题回归第1题）；措辞仍可规范 |
| CO01-E09 | ACC 跟踪及代数变形 | 模块4的 `82->90` 不足以判定；担心无法抽象 Horner 法 | `(ax+b)x+c` 复用累积的中间结果，可降低额外存取和运算 | **已独立复验**（综合与回归题） |
| CO01-E10 | MAR/MDR 与容量 | 曾用 MAR 位数作为单元字长，混淆可寻址单元数 | 课件按字编址模型：MAR n位表示 2^n 个地址；每字位数按 MDR 宽度计算 | **已独立复验**（8题回归第7题） |
| CO01-E11 | bit 与 Byte | 曾把 `2^9 bit` 直接写成 `2^9 Byte` | 1 Byte = 8 bit，bit 转 Byte 除以 8 | **已独立复验**（8题回归第7题） |
| CO01-E12 | GHz、CPI、MIPS | 最初不懂 G 代表的数量级，把 CPI 单位说成 GHz、MIPS 视作频率 | G=10^9；GHz 是时钟频率；CPI=平均周期/指令；MIPS=百万指令/秒 | **计算已独立复验**（8题回归第8题）；最后自由复述中 CPI 单位仍说错，概念表述**待巩固** |
| CO01-E13 | 时钟周期与“基本动作” | 以为一周期必对应一次基本运算，或为协调不同程序避免冲突 | 时钟用于同步电路时序协调，一周期不保证完成一次运算/指令 | **已解释未独立验收** |
| CO01-E14 | 三种字长 | 曾猜“机器字长≥指令字长与存储字长” | 机器字长、存储字长、指令字长描述不同对象，彼此无固定大小关系 | **已解释未独立验收** |
| CO01-E15 | 每次运行是否重编译 | 曾由运行时地址可能变化推断“每次执行都要编译” | 编译与装载、链接、运行时地址安排不同；可执行程序可反复运行 | **已解释未独立验收** |
| CO01-E16 | 六条基本指令 | 后续讨论一度说成“加、减、取、存、打印、停机” | 课件中假想机器是**加、乘、取、存、打印、停机**六种指令；指令可有内部低层实现 | **已纠正，待独立复验** |
| CO01-E17 | CU/ALU 与整个功能部件 | 在自由复述中把 CU 简称控制器、ALU 简称运算器 | 二者是所在功能部件中的核心单元，不完全等同于整个部件 | **已解释未独立验收** |

## 二、真正提出过、尚值得追踪的认知疑问

| ID | 疑问/研究点 | 当前处理 | 后续建议 |
|---|---|---|---|
| CO01-Q01 | 操作系统为何位于汇编语言和机器语言之间？为何不与汇编语言并列？操作系统与高级语言调用是什么关系？ | 已说明课程图是功能抽象层次，不是编译管线；用户仍希望更明确理解 | 回到 1.1 P70—76 原图，区分功能层次、运行时依赖和翻译流程 |
| CO01-Q02 | 微程序层是什么？机器指令的二进制编码怎样驱动控制电路？ | 已给微指令的简答 | 后续控制器相关章节专题展开 |
| CO01-Q03 | C++ 与 Java 编译、链接、执行机制差异 | 未展开 | 放入语言实现专题，不占用第一章主线 |
| CO01-Q04 | 以存储器为中心是否只是重新划分元件？改变了哪些实际数据通路、性能瓶颈？ | 已解释不只是重新命名 | 结合 1.2 P6—9 原图复盘信息流 |
| CO01-Q05 | ACC、X 中数据何时被覆盖、寄存器“生命周期”是什么？ | 已解释不是长期稳定存储 | 后续结合真实指令序列再理解 |
| CO01-Q06 | Horner 法背后能否抽象出更一般的算法优化规律？ | 已初步总结“计算重组与中间结果复用” | 后续算法学习专题探索 |
| CO01-Q07 | 为什么 1 Byte = 8 bit？ | 单位已掌握，历史缘由未解释 | 扩展阅读，不影响第一章主线 |
| CO01-Q08 | 冯·诺依曼特点如何关联记忆，而不孤立背六条？ | 已建立“表示—存储—控制执行”思路 | 在个人知识主线中持续整合 |
| CO01-Q09 | PC 为什么递增？指令真的连续存放吗？跳转如何处理？ | 已解释课件采用顺序存放/单字指令模型；跳转更新不同 | 后续程序控制流章节深化 |
| CO01-Q10 | 乘除法为什么可以拆分为加减、移位、部分积？MQ 与 ACC 如何分工？ | 仅部分补讲；未完成新内容独立诊断 | 结合 1.2 P23、P26—27 与课堂笔算示例补齐 |
| CO01-Q11 | 计算机系统分层与工程封装/管理组织的类比是否成立？ | 属于学习者感悟，已承认其迁移价值 | 在个人知识脉络中原文保留，区别比喻与严格定义 |

## 三、教学过程暴露的缺口（不是学习者错误）

- **CO01-T01｜缺少原图**：硬件框图、取指/存数/乘除法数据流未在首次教学时充分展示，导致学习者难以形成稳定的动态模型。
- **CO01-T02｜术语未预先定义**：寄存器、MAR/MDR 英文全称、bit/Byte、GHz 和 CPI 引入过快。
- **CO01-T03｜题目缺少上下文**：曾要求追踪 P17 程序但未重复必要指令表，此题不能据未回答判定不掌握。
- **CO01-T04｜覆盖不足**：计算机发展史详细案例、摩尔定律、我国计算机发展、功能层次、乘除法的原始图示、吉普森法及其他指标未充分学习或验收。
- **CO01-T05｜问题呈现与学习节奏**：不能仅用独立小题正确率代表整章的结构化掌握；需要自由复述、知识关系诊断及延迟复验。

## 四、下一次优先复习

1. **高优先级**：CPI 与 GHz/MIPS 单位、存储程序如何通过具体硬件执行形成闭环、PC 更新和控制信号与数据通路的区分。
2. **中优先级**：系统层次尤其操作系统位置、六条基本指令、三种字长的概念边界。
3. **暂缓重复考察**：CPU/主机组成、容量与 bit/Byte 换算、ACC 中间状态、LOAD/STORE 地址与数据区分；这些已在最近回归测试中独立通过，延迟复习时再抽查。
4. **尚未学完**：历史与摩尔定律的完整覆盖、乘除法硬件说明、微程序层、原始数据流图与性能指标扩展。


## 证据入口
- coa--s20261120-d4bd61--dialogue
- coa--s20261120-d4bd61--recall

- coa--ch01--m02--s20261120-d4bd61--cognition

- coa--ch01--m03--s20261120-d4bd61--cognition

- coa--ch01--m04--s20261120-d4bd61--cognition

- coa--ch01--m05--s20261120-d4bd61--cognition

- coa--ch01--m06--s20261120-d4bd61--cognition

## 迁移核对的知识点增量

|对象|本轮处理|讲授|验收|作答日期|复验|证据|限制|
|---|---|---|---|---|---|---|---|
|coa--ch01--m01--k001|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m01--k002|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m01--k003|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m01--k004|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m02--k001|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m02--k002|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m02--k003|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m02--k004|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m02--k005|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m03--k001|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m03--k002|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m03--k003|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m03--k004|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m03--k005|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m04--k001|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m04--k002|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m04--k003|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m04--k004|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m04--k006|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m05--k001|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m05--k002|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m05--k003|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m05--k004|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m05--k005|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m05--k006|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m05--k007|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m05--k008|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m06--k001|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m06--k002|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m06--k003|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m06--k004|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m06--k005|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m06--k006|covered|taught|untested|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章级结算；有讲授但整项无独立证据时保留未验收|
|coa--ch01--m03--k003|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m03--k004|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m04--k006|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m05--k002|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m05--k003|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m05--k004|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m05--k007|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m06--k002|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m06--k003|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m06--k006|covered|taught|independent|2026-11-20|unknown|coa--s20261120-d4bd61--settlement#source-40|章结算第二节及历史回归题|
|coa--ch01--m06--k005|covered|taught|failed|2026-11-20|due|coa--s20261120-d4bd61--settlement#source-38|计算已通过；随后自由复述中单位表述仍错|

## 问题增量定位
- coa--ch01--m03--q001 · CO01-E01 · 原判见 coa--ch01--m03--s20261120-d4bd61--cognition#co01-e01。
- coa--ch01--m05--q001 · CO01-E02 · 原判见 coa--ch01--m05--s20261120-d4bd61--cognition#co01-e02。
- coa--ch01--m05--q002 · CO01-E03 · 原判见 coa--ch01--m05--s20261120-d4bd61--cognition#co01-e03。
- coa--ch01--m05--q003 · CO01-E04 · 原判见 coa--ch01--m05--s20261120-d4bd61--cognition#co01-e04。
- coa--ch01--m05--q004 · CO01-E05 · 原判见 coa--ch01--m05--s20261120-d4bd61--cognition#co01-e05。
- coa--ch01--m05--q005 · CO01-E06 · 原判见 coa--ch01--m05--s20261120-d4bd61--cognition#co01-e06。
- coa--ch01--m05--q006 · CO01-E07 · 原判见 coa--ch01--m05--s20261120-d4bd61--cognition#co01-e07。
- coa--ch01--m04--q001 · CO01-E08 · 原判见 coa--ch01--m04--s20261120-d4bd61--cognition#co01-e08。
- coa--ch01--m04--q002 · CO01-E09 · 原判见 coa--ch01--m04--s20261120-d4bd61--cognition#co01-e09。
- coa--ch01--m06--q001 · CO01-E10 · 原判见 coa--ch01--m06--s20261120-d4bd61--cognition#co01-e10。
- coa--ch01--m06--q002 · CO01-E11 · 原判见 coa--ch01--m06--s20261120-d4bd61--cognition#co01-e11。
- coa--ch01--m06--q003 · CO01-E12 · 原判见 coa--ch01--m06--s20261120-d4bd61--cognition#co01-e12。
- coa--ch01--m06--q004 · CO01-E13 · 原判见 coa--ch01--m06--s20261120-d4bd61--cognition#co01-e13。
- coa--ch01--m06--q005 · CO01-E14 · 原判见 coa--ch01--m06--s20261120-d4bd61--cognition#co01-e14。
- coa--ch01--m02--q001 · CO01-E15 · 原判见 coa--ch01--m02--s20261120-d4bd61--cognition#co01-e15。
- coa--ch01--m04--q003 · CO01-E16 · 原判见 coa--ch01--m04--s20261120-d4bd61--cognition#co01-e16。
- coa--ch01--m03--q002 · CO01-E17 · 原判见 coa--ch01--m03--s20261120-d4bd61--cognition#co01-e17。
- coa--ch01--m02--q002 · CO01-Q01 · 原判见 coa--ch01--m02--s20261120-d4bd61--cognition#co01-q01。
- coa--ch01--m02--q003 · CO01-Q02 · 原判见 coa--ch01--m02--s20261120-d4bd61--cognition#co01-q02。
- coa--ch01--m02--q004 · CO01-Q03 · 原判见 coa--ch01--m02--s20261120-d4bd61--cognition#co01-q03。
- coa--ch01--m03--q003 · CO01-Q04 · 原判见 coa--ch01--m03--s20261120-d4bd61--cognition#co01-q04。
- coa--ch01--m05--q007 · CO01-Q05 · 原判见 coa--ch01--m05--s20261120-d4bd61--cognition#co01-q05。
- coa--ch01--m04--q004 · CO01-Q06 · 原判见 coa--ch01--m04--s20261120-d4bd61--cognition#co01-q06。
- coa--ch01--m06--q006 · CO01-Q07 · 原判见 coa--ch01--m06--s20261120-d4bd61--cognition#co01-q07。
- coa--ch01--m03--q004 · CO01-Q08 · 原判见 coa--ch01--m03--s20261120-d4bd61--cognition#co01-q08。
- coa--ch01--m05--q008 · CO01-Q09 · 原判见 coa--ch01--m05--s20261120-d4bd61--cognition#co01-q09。
- coa--ch01--m05--q009 · CO01-Q10 · 原判见 coa--ch01--m05--s20261120-d4bd61--cognition#co01-q10。

## 旧文件定位对照
- 2026-11-20_001_第一章 计算机系统概论 学习历史.md → coa--s20261120-d4bd61--dialogue#source-39
- 2026-11-20_001_第一章 计算机系统概论 独立复述.md → coa--s20261120-d4bd61--recall#source-42
- 2026-11-20_001_第一章 计算机系统概论 学习结算.md → coa--s20261120-d4bd61--settlement#source-40
- 2026-11-20_001_第一章 计算机系统概论 历史疑问误解.md → coa--s20261120-d4bd61--settlement#source-38
