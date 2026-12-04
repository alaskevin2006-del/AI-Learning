---
schema_version: 1
id: coa--s20261204-424d57--settlement
type: settlement
course_id: coa
title: 第二章历史薄弱点专项复习结算
unit_id: ch02
session_id: s20261204-424d57
created_at: '2026-12-04'
map_revision: 1
kind: learning
mode: targeted-review
scope:
- coa--ch02--m01
- coa--ch02--m02
- coa--ch02--m03
- coa--ch02--m04
- coa--ch02--m05
- coa--ch02--m06
- coa--ch02--m07
- coa--ch02--m08
- coa--ch02--m09
continues: coa--s20261204-3ba3f2--settlement
status: partial
---

# 第二章历史薄弱点专项结算

实际范围：第二章M01–M09的历史残余，非全章重考。开始、作答与结算日期2026-12-04。依据地图revision 1；仓库state/issues尚未合并M03–M09，已读本地七个结算。规则README、AGENTS、ARCHIVE_SPEC v1.1已读。课件2.1 P60、63–66、2.2 P10–12、21–22、26–27、30–31已重开核验；有限进制条件、联合能力、异或叠加一般式为数学补充。

## 逐知识点状态增量

|对象 ID|本轮处理|讲授变化|验收结果|证据日期|复验|证据|备注|
|---|---|---|---|---|---|---|---|
|coa--ch02--m01--k006|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d008|有限表示核心通过，证明表达已校准|
|coa--ch02--m01--k009|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|真值与进制区分通过|
|coa--ch02--m02--k005|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|原码计算抽验通过|
|coa--ch02--m03--k003|covered|无变化|independent|2026-12-04|due|coa--s20261204-424d57--dialogue#d002|常规取负正确；模解释后置|
|coa--ch02--m03--k005|covered|无变化|independent|2026-12-04|due|coa--s20261204-424d57--dialogue#d002|范围和最小负数结果通过；进位与溢出澄清见d006，第三章应用复验|
|coa--ch02--m04--k002|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|移码计算正确|
|coa--ch02--m05--k002|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|精度优化通过|
|coa--ch02--m05--k003|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|组合范围通过|
|coa--ch02--m05--k004|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|字段与范围通过|
|coa--ch02--m05--k006|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|机器零意义正确|
|coa--ch02--m05--k007|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|格式优化通过|
|coa--ch02--m06--k002|covered|无变化|failed|2026-12-04|due|coa--s20261204-424d57--dialogue#d008|间隔数值正确但r=8的1错误，相对精度解释不完整|
|coa--ch02--m06--k003|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|非二基值移位通过|
|coa--ch02--m06--k004|covered|无变化|failed|2026-12-04|due|coa--s20261204-424d57--dialogue#d008|最小规格化正数错误|
|coa--ch02--m07--k005|covered|无变化|failed|2026-12-04|due|coa--s20261204-424d57--dialogue#d008|全半角编码失败；既有国标/机内转换证据保留|
|coa--ch02--m07--k006|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d008|显示宽度与字模容量概念已区分，编码和宽度数量错误归q006|
|coa--ch02--m08--k004|covered|无变化|independent|2026-12-04|due|coa--s20261204-424d57--dialogue#d002|基本检错与纠错充分性通过；联合能力数学补充待复验|
|coa--ch02--m08--k007|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|异或核心通过，撇号书写校准|
|coa--ch02--m08--k008|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d002|检错位通式核心通过|
|coa--ch02--m09--k004|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d004|13位组编号手写全对|
|coa--ch02--m09--k006|covered|无变化|independent|2026-12-04|not-due|coa--s20261204-424d57--dialogue#d008|手写多错计算d004、边界d008，既有单错证据保留|

## 问题增量

|问题 ID|关联知识点|状态变化|原问题依据|本段证据|待处理|
|---|---|---|---|---|---|
|coa--ch02--m01--q003|coa--ch02--m01--k009|awaiting-retest → resolved|coa--ch02--m01--s20261125-bb0227--cognition#source-12|coa--ch02--m01--s20261204-424d57--cognition#q003；coa--s20261204-424d57--dialogue#d002|真值相同，进制改变记法；双向转换正确。|
|coa--ch02--m01--q005|coa--ch02--m01--k006|awaiting-retest → resolved|coa--ch02--m01--s20261125-bb0227--cognition#source-12|coa--ch02--m01--s20261204-424d57--cognition#q005；coa--s20261204-424d57--dialogue#d008|二/五进制共同有限的整数结论及12进制两例正确，明确分母整除r的幂。扩分证明表达仍需校准；核心已达标。|
|coa--ch02--m02--q005|coa--ch02--m02--k005|awaiting-retest → resolved|coa--ch02--m02--s20261125-fc555b--cognition#source-17|coa--ch02--m02--s20261204-424d57--cognition#q005；coa--s20261204-424d57--dialogue#d002|5位原码两操作数、直接相加11111=-15与正确00011均独立正确，结合前段原码算法证据。|
|coa--ch02--m03--q002|coa--ch02--m03--k003|awaiting-retest → awaiting-retest|coa--ch02--m03--s20261130-b6eff4--cognition#q002|coa--ch02--m03--s20261204-424d57--cognition#q002；coa--s20261204-424d57--dialogue#d002|常规取负编码正确；最小值自反的唯一映射理由不足；补讲模意义取负。按用户要求后置。|
|coa--ch02--m03--q004|coa--ch02--m03--k005|awaiting-retest → awaiting-retest|coa--ch02--m03--s20261130-b6eff4--cognition#q004|coa--ch02--m03--s20261204-424d57--cognition#q004；coa--s20261204-424d57--dialogue#d006|最小负数不可表示相反数并得到自身，范围计算正确；进位术语澄清但没有新的独立运算证据，保留第三章抽验。|
|coa--ch02--m04--q002|coa--ch02--m04--k002|awaiting-retest → resolved|coa--ch02--m04--s20261202-5308b9--cognition#q002|coa--ch02--m04--s20261204-424d57--cognition#q002；coa--s20261204-424d57--dialogue#d002|101011为−21，取负010101，偏置32移码001011正确。|
|coa--ch02--m05--q003|coa--ch02--m05--k007|awaiting-retest → resolved|coa--ch02--m05--s20261202-7ba542--cognition#q003|coa--ch02--m05--s20261204-424d57--cognition#q003；coa--s20261204-424d57--dialogue#d002|20位原码阶5数值位+1、尾13数值位+1，最大/最小正确；优化目标通过。|
|coa--ch02--m05--q005|coa--ch02--m05--k006|awaiting-retest → resolved|coa--ch02--m05--s20261202-7ba542--cognition#q005|coa--ch02--m05--s20261204-424d57--cognition#q005；coa--s20261204-424d57--dialogue#d002|真零与下溢、机器当零运算的含义正确；结合历史精确条件证据。|
|coa--ch02--m06--q001|coa--ch02--m06--k003|awaiting-retest → resolved|coa--ch02--m06--s20261203-3a7bca--cognition#q001|coa--ch02--m06--s20261204-424d57--cognition#q001；coa--s20261204-424d57--dialogue#d002|r=4左规4位阶−2；右规2位阶+1；两个真值均正确。|
|coa--ch02--m06--q002|coa--ch02--m06--k004|awaiting-retest → awaiting-retest|coa--ch02--m06--s20261203-3a7bca--cognition#q002|coa--ch02--m06--s20261204-424d57--cognition#q002；coa--s20261204-424d57--dialogue#d008|反复将未规格化最小尾数1/32代入；r=8还将最小尾数写成32/1。正确Smin=1/r，最小正值r^(jmin−1)。|
|coa--ch02--m06--q004|coa--ch02--m06--k002|awaiting-retest → awaiting-retest|coa--ch02--m06--s20261203-3a7bca--cognition#q004|coa--ch02--m06--s20261204-424d57--cognition#q004；coa--s20261204-424d57--dialogue#d008|方向正确，两个间隔正确；r=8的1错误地用.10000×8=4，未独立区分绝对间隔与最坏相对间隔。|
|coa--ch02--m07--q006|coa--ch02--m07--k005|awaiting-retest → awaiting-retest|coa--ch02--m07--s20261203-de47fc--cognition#q006|coa--ch02--m07--s20261204-424d57--cognition#q006；coa--s20261204-424d57--dialogue#d008|误将三个字符都作ASCII，答3B、6w。P10传统全角采用GB2312字符、半角ASCII，4B、4w。字模容量已与显示宽度区分。|
|coa--ch02--m08--q002|coa--ch02--m08--k004|awaiting-retest → resolved|coa--ch02--m08--s20261203-684e72--cognition#q002|coa--ch02--m08--s20261204-424d57--cognition#q002；coa--s20261204-424d57--dialogue#d002|dmin=7可纠3、检6，解释限定纠错半径内集合不相交。联合能力为另一扩展问题。|
|coa--ch02--m08--q003|coa--ch02--m08--k007|awaiting-retest → resolved|coa--ch02--m08--s20261203-684e72--cognition#q003|coa--ch02--m08--s20261204-424d57--cognition#q003；coa--s20261204-424d57--dialogue#d002|明确发送方只用数据位、接收方用全部收到位；公式撇号混用，不再单独复验。|
|coa--ch02--m08--q005|coa--ch02--m08--k004|新增 → awaiting-retest|coa--s20261204-424d57--dialogue#d002|coa--ch02--m08--s20261204-424d57--cognition#q005；coa--s20261204-424d57--dialogue#d008|新问题（数学扩展）：分别检错和纠错的能力不能同时取上限。00111来自00000三错或11111两错；联合判断仍未独立通过。|
|coa--ch02--m09--q006|coa--ch02--m09--k006|awaiting-retest → resolved|coa--ch02--m09--s20261204-3ba3f2--cognition#q006|coa--ch02--m09--s20261204-424d57--cognition#q006；coa--s20261204-424d57--dialogue#d008|手写三种多错检错码均正确（d004），后续明确G=0不保证无错、仅单错时G定位。按课内核心目标通过；异或叠加因果说明仍不够完整，不再要求抽象通式。|

## 下一入口与限制

第二章模块已全部覆盖，本专项活动收口，但不等于全部掌握。优先在第三章浮点运算中复验M06规格化范围/相对精度、M03模取负与进位溢出；M07全半角及M08联合能力留延迟专项，后者为数学补充。Q3问法澄清保留，未作新的独立溢出运算验证，不以自述升级。M01有限进制核心判断通过，证明表达不再强制复验；M09计算和单错条件通过，抽象表达不另设新目标。

未发生独立复述，不生成recall；本段按计划结束即时复验但会话级复述未完成，status=partial。AI题目及反馈摘要、两轮文字原话与手写转录保留；原图不入包。未处理的旧知识点与已解决旧问题无状态变化；不覆盖仓库state/issues。随机ID仅校验当前已知索引和本地档案；本地Agent导入须全局验证。
