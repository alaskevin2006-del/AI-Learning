---
schema_version: 1
id: coa--s20261207-c8f42a--settlement
type: settlement
course_id: coa
unit_id: ch03
session_id: s20261207-c8f42a
created_at: '2026-12-07'
map_revision: 1
title: 第三章 M04 补救及 M05 续学阶段结算
kind: learning
mode: continuation
scope:
- coa--ch03--m04
- coa--ch03--m05
- coa--ch03--m02
status: partial
continues: coa--s20261204-61218f--settlement
---

# 阶段结算

2026-12-07；承接 coa--s20261204-61218f--settlement（此前ZIP尚未合并；先合并前段再合并本段）。范围：M04补救、M02跨模块缺口及M05初次诊断。地图revision 1；规则2.0-rc2。无新完整独立复述，不生成recall。状态partial（当前目标未完成）。

|对象 ID|处理|讲授变化|验收|证据日期|复验|证据|备注|
|---|---|---|---|---|---|---|---|
|coa--ch03--m04--k002|covered|无变化（已讲授；M05补记taught）|prompted|2026-12-07|due|coa--ch03--m04--s20261207-c8f42a--dialogue#d004|自行分离符号与绝对值；仅对应局部，题目方向错误|
|coa--ch03--m04--k003|covered|无变化（已讲授；M05补记taught）|independent|2026-12-07|due|coa--ch03--m04--s20261207-c8f42a--dialogue#d002|2÷5逐位试减与真正余数正确；纸笔高位判断另见d003|
|coa--ch03--m04--k004|covered|无变化（已讲授；M05补记taught）|prompted|2026-12-07|due|coa--ch03--m04--s20261207-c8f42a--dialogue#d005|恢复数学原理正确；X/S及写回配置仍待运用|
|coa--ch03--m04--k005|covered|无变化（已讲授；M05补记taught）|independent|2026-12-07|due|coa--ch03--m04--s20261207-c8f42a--dialogue#d006|仅数学补偿机制独立通过；完整分支、末尾恢复仍待验|
|coa--ch03--m04--k006|covered|无变化（已讲授；M05补记taught）|prompted|2026-12-07|due|coa--ch03--m04--s20261207-c8f42a--dialogue#d005|恢复动作正确，X/S混淆；完整硬件未验|
|coa--ch03--m04--k007|covered|无变化（已讲授；M05补记taught）|failed|2026-12-07|due|coa--ch03--m04--s20261207-c8f42a--dialogue#d007|联合左移和加减编码变式错误；非阻塞后置|
|coa--ch03--m02--k007|covered|无变化（已讲授；M05补记taught）|failed|2026-12-07|due|coa--ch03--m04--s20261207-c8f42a--dialogue#d007|跨模块溢出判断不稳，原问题保留|
|coa--ch03--m05--k002|covered|无变化（已讲授；M05补记taught）|independent|2026-12-07|due|coa--ch03--m05--s20261207-c8f42a--dialogue#d001|对阶正确，理由与舍入细节尚待检查|
|coa--ch03--m05--k003|covered|无变化（已讲授；M05补记taught）|failed|2026-12-07|due|coa--ch03--m05--s20261207-c8f42a--dialogue#d001|所求减法未完成；具体错因待区分|

其余 M04 k001无新充分证据；M05 k001/k004—008已讲授、未独立验收，补记讲授taught，验收保留untested（依据对话先前讲授及本段AI校准）。M01、M03无新独立证据，不覆盖旧状态。

## 问题增量

|问题ID|状态变化|证据|待处理|
|---|---|---|---|
|coa--ch03--m04--q001|awaiting-retest → awaiting-retest|coa--ch03--m04--s20261207-c8f42a--cognition#q001|整数原理已建立，纯小数联动留章末|
|coa--ch03--m04--q002|awaiting-retest → awaiting-retest|coa--ch03--m04--s20261207-c8f42a--cognition#q002|数学补偿已通过，完整硬件/末尾恢复待验|
|candidate-c8f42a|候选 → awaiting-retest|coa--ch03--m04--s20261207-c8f42a--cognition#candidate-c8f42a|与M01/M02既有问题核对后合并|
|candidate-c8f42b|候选 → awaiting-retest|coa--ch03--m05--s20261207-c8f42a--cognition#candidate-c8f42b|浮点尾数减法、右规定点检验|

## 下一入口与限制

M05：用课件3.4 P22—25核验对阶后的双符号位尾数减法与右规；不要重复对阶。M04完整算法与补码联合操作保留章末。教学偏差见 coa--ch03--m04--s20261207-c8f42a--cognition#teaching-deviation。复习源和PDF基于此前本地阶段版本增量整合，另附手写原图包；专题PDF已在先前对话交付。本段证据为实际节选，AI内容摘要，完整客户端对话仍需另存。新ID未与已知索引及前段冲突，导入须再核验。未写GitHub。
