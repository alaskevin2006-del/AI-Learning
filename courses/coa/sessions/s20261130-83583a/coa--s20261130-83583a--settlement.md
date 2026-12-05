---
schema_version: 1
id: coa--s20261130-83583a--settlement
type: settlement
course_id: coa
unit_id: ch03
session_id: s20261130-83583a
created_at: '2026-12-04'
map_revision: 1
title: 第三章 M01 阶段结算
kind: learning
mode: mixed
scope:
- coa--ch03--m01
status: partial
---

# 阶段结算

本段仅结算第三章 M01，地图 revision 1，依据课件3.1 P3–14。2026-11-30 开始学习段；2026-12-02 前置诊断及 M01 初次诊断；2026-12-04 正式验收、独立复述、定点复验。此前全章讲授属于同一学习过程，其他模块暂不在本包内结算，下一段继续 M02。独立复述为模块级，未实际发生全章复述，不生成会话级 recall。

实际范围：M01 所有9项必学目标，均有讲授；部分验收仍待补足。前置第二章内容不重复结算，仓库另有未合并的 M03/M05 结算，保留其历史证据。以下仅列 M01 增量，不覆盖 state/issues。

|对象 ID|本轮处理|讲授变化|验收结果|证据日期|复验|证据|备注/后置理由|
|---|---|---|---|---|---|---|---|
|coa--ch03--m01--k001|covered|unknown → taught|independent|2026-12-02|due|coa--ch03--m01--s20261130-83583a--dialogue#d002|位权推导独立正确；右移精度/溢出另复验|
|coa--ch03--m01--k002|covered|unknown → taught|prompted|2026-12-04|due|coa--ch03--m01--s20261130-83583a--recall#r001|两种右移描述可联结，符号位概念仍不稳|
|coa--ch03--m01--k003|covered|unknown → taught|independent|2026-12-04|not-due|coa--ch03--m01--s20261130-83583a--recall#r001|按码制填补规则及理由|
|coa--ch03--m01--k004|covered|unknown → taught|independent|2026-12-04|not-due|coa--ch03--m01--s20261130-83583a--recall#r001|正数规则正确|
|coa--ch03--m01--k005|covered|unknown → taught|independent|2026-12-04|not-due|coa--ch03--m01--s20261130-83583a--recall#r001|原码规则及绝对值依据|
|coa--ch03--m01--k006|covered|unknown → taught|independent|2026-12-04|not-due|coa--ch03--m01--s20261130-83583a--recall#r001|反码与原码关系|
|coa--ch03--m01--k007|covered|unknown → taught|independent|2026-12-04|due|coa--ch03--m01--s20261130-83583a--dialogue#d005|左移同余、右移补偿原理独立通过，见 recall#r001；解码和边界失败|
|coa--ch03--m01--k008|covered|unknown → taught|prompted|2026-12-04|due|coa--ch03--m01--s20261130-83583a--dialogue#d005|位串正确；定义仍不稳，见 recall#r001|
|coa--ch03--m01--k009|covered|unknown → taught|failed|2026-12-04|due|coa--ch03--m01--s20261130-83583a--dialogue#d003|明确不能回答线路；d005 未作答，不产生新失败|

## 问题增量

|问题 ID|状态变化|证据|
|---|---|---|
|coa--ch03--m01--q001|新增 → resolved|coa--ch03--m01--s20261130-83583a--cognition#q001|
|coa--ch03--m01--q002|新增 → awaiting-retest|coa--ch03--m01--s20261130-83583a--cognition#q002|
|coa--ch03--m01--q003|新增 → awaiting-retest|coa--ch03--m01--s20261130-83583a--cognition#q003|

移码疑问暂存于 coa--ch03--m01--s20261130-83583a--cognition#deferred-observation，合并时核对 M04 历史归属，不自行分配重复 ID。

## 下一入口及限制

M02 补码定点加减法与溢出，已讲授并开始诊断，具体作答及后续复述单独结算。M01 章末复验补码解码、左右移边界、逻辑/算术移位线路，保留已通过原理不重复全讲。段状态 partial，非整章掌握。对话为节选，部分早期讲授原文及图示未收入。实际可核实日期见表；本段创建日期为 2026-12-04，而非每次作答日期。当前仓库已检查规则 V1.1、地图和问题索引及现有 session 目录，本段 ID 未发现冲突；本地合并仍需复查其他未导入文件。未写入 GitHub。
