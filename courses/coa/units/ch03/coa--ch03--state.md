---
schema_version: 1
id: coa--ch03--state
type: state
course_id: coa
title: 当前进度
unit_id: ch03
updated_at: '2026-12-04'
map_revision: 1
---
# 当前进度

第三章从 M05 对阶后的双符号位尾数减法和右规继续；后续增量见 coa--s20261207-c8f42a--settlement。第三章复习源的双符号位示例应按 −32+16+4+2=−10 计算。 下表为 M01 已合并结果。之前的 M02 入口：已讲授并开始诊断；逐知识点结果尚未单独结算。M01 章末复验解码、移位边界与线路。见 coa--s20261130-83583a--settlement。

“—”为逐次作答日期未核实。untested 表示尚无整项目标通过的有效证据，局部正确见备注及问题索引。

|知识点|目标|范围|讲授|最近有效验收|验收日期|复验|证据与限制|
|---|---|---|---|---|---|---|---|
|coa--ch03--m01--k001|移位的数学意义：二进制数值左移一位相当于乘以 2，右移一位相当于除以 2；前提是小数点位置固定，且没有因移位丢失有效位。|required|taught|independent|2026-12-02|due|coa--ch03--m01--s20261130-83583a--dialogue#d002 位权推导独立正确；右移精度/溢出另复验|
|coa--ch03--m01--k002|算术移位针对有符号机器数：符号位保持不动，只移动数值位。|required|taught|prompted|2026-12-04|due|coa--ch03--m01--s20261130-83583a--recall#r001 两种右移描述可联结，符号位概念仍不稳|
|coa--ch03--m01--k003|移位后出现空位，必须按编码方式填补，不能简单地认为所有情况都补 0。|required|taught|independent|2026-12-04|not-due|coa--ch03--m01--s20261130-83583a--recall#r001 按码制填补规则及理由|
|coa--ch03--m01--k004|正数的原码、反码、补码相同，移位空位补 0。|required|taught|independent|2026-12-04|not-due|coa--ch03--m01--s20261130-83583a--recall#r001 正数规则正确|
|coa--ch03--m01--k005|负数原码：左、右移空位均补 0。|required|taught|independent|2026-12-04|not-due|coa--ch03--m01--s20261130-83583a--recall#r001 原码规则及绝对值依据|
|coa--ch03--m01--k006|负数反码：左、右移空位均补 1。|required|taught|independent|2026-12-04|not-due|coa--ch03--m01--s20261130-83583a--recall#r001 反码与原码关系|
|coa--ch03--m01--k007|负数补码：左移空位补 0，右移空位补 1。|required|taught|independent|2026-12-04|due|coa--ch03--m01--s20261130-83583a--dialogue#d005 左移同余、右移补偿原理独立通过，见 recall#r001；解码和边界失败|
|coa--ch03--m01--k008|逻辑移位与算术移位的区别：逻辑移位将所有位作为整体移动；算术移位需要保留符号位并维持有符号数的数值意义。|required|taught|prompted|2026-12-04|due|coa--ch03--m01--s20261130-83583a--dialogue#d005 位串正确；定义仍不稳，见 recall#r001|
|coa--ch03--m01--k009|算术移位的硬件实现。|required|taught|failed|2026-12-04|due|coa--ch03--m01--s20261130-83583a--dialogue#d003 明确不能回答线路；d005 未作答，不产生新失败|
|coa--ch03--m02--k001|原码直接做加减法，需要根据符号判断运算类型；原码存在正零、负零。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k002|反码仍存在正零、负零，电路实现也不够简洁。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k003|补码将减法转换为加法，符号位参与运算。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k004|补码加法：两个操作数连同符号位一起相加，最高位产生的进位按课件规则丢弃。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k005|补码减法：\(A-B=A+(-B)\)，通过对 \(B\) 求补实现。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k006|区分整数定点机和小数定点机的补码运算范围及模数约定。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k007|溢出：运算结果超出当前机器字长所能表示的数值范围。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k008|单符号位补码溢出判断：|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k009|变形补码（双符号位）：两个符号位相同表示未溢出，不同表示发生溢出。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k010|一位全加器：由两个加数和低位进位产生和数与高位进位。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k011|多位加法器：将全加器串联，低位进位传递给高位。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m02--k012|补码加减法硬件：通过控制减法标记，对一个操作数取反并令最低位进位为 1，实现减法。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m03--k001|笔算乘法：乘数每一位决定是否产生一个被乘数位积，位积按权重移位后累加。|required|taught|independent|—|unknown|coa--ch01--m05--s20261125-ad0b4e--cognition#source-32 提前学习；集中诊断 L163|
|coa--ch03--m03--k002|符号位单独处理：乘积符号由两个操作数符号位异或得到。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m03--k003|数值部分按绝对值相乘。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m03--k004|乘数逐位参与运算：根据当前乘数末位决定是否加被乘数，再进行移位。|required|taught|prompted|—|due|coa--ch01--m05--s20261125-ad0b4e--cognition#source-32 提前学习，保留初答与纠正|
|coa--ch03--m03--k005|原码一位乘的递推思想：每次处理一位乘数，形成新的部分积。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m03--k006|硬件组成：A（部分积寄存器）、X（被乘数寄存器）、Q/MQ（乘数寄存器，后续也接收部分积低位）、加法器、计数器 C、符号位寄存器 S。|required|taught|prompted|—|due|coa--ch01--m05--s20261125-ad0b4e--cognition#source-32 提前学习，保留初答与纠正|
|coa--ch03--m03--k007|A 与 Q 联动构成移位寄存器；乘数的低位控制是否加被乘数。|required|taught|prompted|—|due|coa--ch01--m05--s20261125-ad0b4e--cognition#source-32 提前学习，保留初答与纠正|
|coa--ch03--m03--k008|数值部分有 n 位时，通常需要 n 次加/移位迭代。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m04--k001|商符单独计算：两个操作数符号位异或。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m04--k002|商值由两个操作数绝对值相除得到。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m04--k003|笔算除法的关键：比较余数与除数，决定当前商位为 0 还是 1。|required|taught|prompted|—|due|coa--ch01--m05--s20261125-ad0b4e--cognition#source-32 寄存器分工局部正确，未完成具体商余数验算|
|coa--ch03--m04--k004|恢复余数法：|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m04--k005|不恢复余数法（加减交替法）：|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m04--k006|硬件组成：A（被除数/余数寄存器）、X（除数寄存器）、Q/MQ（商寄存器）、加法器、计数器 C、商符 S。|required|taught|prompted|—|due|coa--ch01--m05--s20261125-ad0b4e--cognition#source-32 寄存器分工局部正确，未完成具体商余数验算|
|coa--ch03--m04--k007|A 与 Q 联动移位；每轮根据余数符号决定上商及下一次加减操作。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m05--k001|浮点数一般形式：\(N=S\\times r^j\)，S 为尾数，j 为阶码，r 为基值。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m05--k002|对阶：比较阶码，使两个操作数具有相同阶码；通常将较小阶码的尾数右移。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m05--k003|尾数求和：对阶后，按补码加减规则计算尾数。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m05--k004|规格化：通过尾数左规或右规，使尾数满足规格化表示要求，同时调整阶码。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m05--k005|双符号位补码尾数的规格化判断与移位规则。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m05--k006|舍入：对阶和右规可能丢失尾数低位，课件介绍截断处理。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m05--k007|溢出判断：尾数运算溢出不等于整个浮点数溢出；应先规格化，再检查阶码是否超出表示范围。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m05--k008|区分上溢、下溢及机器零处理。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k001|ALU（Arithmetic Logic Unit，算术逻辑单元）：集成算术运算和逻辑运算的组合逻辑电路。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k002|控制输入决定 ALU 执行哪一种运算；输入操作数，输出运算结果。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k003|组合逻辑电路没有记忆功能；需要寄存器保存输入和输出，使运算状态稳定。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k004|74181 四位 ALU 的外部功能与控制信号。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k005|一位全加器：输入两个加数和低位进位，输出和数与高位进位。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k006|n 位串行/串行进位加法器：低位进位逐级传递，高位必须等待低位进位。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k007|进位生成函数 G 与进位传递函数 P：|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k008|并行进位/先行进位：展开进位表达式，使多个进位能并行产生，减少逐级等待。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k009|四位快速加法器：输入输出、先行进位电路和时间延迟。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k010|十六位快速加法器：组内先行进位、组间先行进位及 74182。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|
|coa--ch03--m06--k011|三十二位快速加法器：多个快速加法器级联，注意组间进位连接方式。|required|unknown|untested|—|unknown|coa--ch03--map#source-37 尚无对应验收|

2026-12-09 续学补充：[M06 先行进位检查点](../../../../checkpoints/coa/ch03/M06-先行进位-认知增量-04.md)。已有生成与传递关系的自主解释，下一入口为成组进位。初始进位与完整展开式仍需独立验证；上述 M05 及章末待复验项继续保留。
