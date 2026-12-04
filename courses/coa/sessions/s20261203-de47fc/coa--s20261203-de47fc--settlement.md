---
schema_version: 1
id: coa--s20261203-de47fc--settlement
type: settlement
course_id: coa
unit_id: ch02
session_id: s20261203-de47fc
created_at: '2026-12-03'
map_revision: 1
title: 第二章 M07 阶段结算
kind: learning
mode: continuation
scope:
- coa--ch02--m07
continues: coa--s20261203-3a7bca--settlement
status: partial
---

# M07 阶段结算

实际范围：非数值数据表示，校内课件2.2 P3–18；地图 revision 1。前序讲授已发生，本段2026-12-03四轮诊断、重新讲授与复验。核心目标已通过，完整全半角区别仍待抽验；未进行独立复述，记录partial，不生成recall。

|对象 ID|本轮处理|讲授变化|验收结果|证据日期|复验|证据|备注|
|---|---|---|---|---|---|---|---|
|coa--ch02--m07--k001|covered|not-taught → taught|independent|2026-12-03|not-due|coa--ch02--m07--s20261203-de47fc--dialogue#d008|ASCII起点及位宽通过|
|coa--ch02--m07--k002|covered|not-taught → taught|independent|2026-12-03|not-due|coa--ch02--m07--s20261203-de47fc--dialogue#d008|三类名称和此前功能分工正确；具体实现非必学|
|coa--ch02--m07--k003|covered|not-taught → taught|independent|2026-12-03|not-due|coa--ch02--m07--s20261203-de47fc--dialogue#d011|十进制坐标转双字节正确|
|coa--ch02--m07--k004|covered|not-taught → taught|independent|2026-12-03|not-due|coa--ch02--m07--s20261203-de47fc--dialogue#d011|转换正确；偏移目的见d008|
|coa--ch02--m07--k005|covered|not-taught → taught|independent|2026-12-03|due|coa--ch02--m07--s20261203-de47fc--dialogue#d011|计算正确；全半角区别未完全验收，见d008|
|coa--ch02--m07--k006|covered|not-taught → taught|independent|2026-12-03|not-due|coa--ch02--m07--s20261203-de47fc--dialogue#d005|字符身份与字形分离|
|coa--ch02--m07--k007|covered|not-taught → taught|independent|2026-12-03|not-due|coa--ch02--m07--s20261203-de47fc--dialogue#d011|容量正确；重新采样原理见d008|

## 问题增量

|问题 ID|关联知识点|状态变化|证据|待处理|
|---|---|---|---|---|
|coa--ch02--m07--q001|coa--ch02--m07--k001|新增 → resolved|coa--ch02--m07--s20261203-de47fc--cognition#q001|首轮忘大小写；第二轮误用十进制；末轮三个十六进制起点正确。|
|coa--ch02--m07--q002|coa--ch02--m07--k002|新增 → resolved|coa--ch02--m07--s20261203-de47fc--cognition#q002|流水码、音码、形码分类独立正确；具体输入法实现为非必学补充。|
|coa--ch02--m07--q003|coa--ch02--m07--k003|新增 → resolved|coa--ch02--m07--s20261203-de47fc--cognition#q003|将5448假设为十六进制；3245正确按十进制坐标转换。|
|coa--ch02--m07--q004|coa--ch02--m07--k004|新增 → resolved|coa--ch02--m07--s20261203-de47fc--cognition#q004|第一次避开控制字符和空格、第二次区分ASCII，独立解释正确。早期教学遗漏编码类型前提，非学习者错误；历史选型不作事实断言。|
|coa--ch02--m07--q005|coa--ch02--m07--k005|新增 → resolved|coa--ch02--m07--s20261203-de47fc--cognition#q005|曾加08H而非80H；新题计算正确。|
|coa--ch02--m07--q006|coa--ch02--m07--k005|新增 → awaiting-retest|coa--ch02--m07--s20261203-de47fc--cognition#q006|已独立指出机内码不同，字节数与宽度未独立完整复述。|
|coa--ch02--m07--q007|coa--ch02--m07--k006|新增 → resolved|coa--ch02--m07--s20261203-de47fc--cognition#q007|独立理解字符身份与字形分工；仅像素逆映射不保证唯一，后者为补充。|
|coa--ch02--m07--q008|coa--ch02--m07--k007|新增 → resolved|coa--ch02--m07--s20261203-de47fc--cognition#q008|用户独立解释点阵放大旧像素、矢量重新计算。|
|coa--ch02--m07--q009|coa--ch02--m07--k007|新增 → resolved|coa--ch02--m07--s20261203-de47fc--cognition#q009|2^18误作4096个32×32的容量；8192个16×16正确为2^18 B。|

## 下一入口与归档限制

M08 码距与奇偶校验（前序讲授已发生，尚待独立验收），后续M09。M03、M05、M06残余缺口沿用先前结算，不覆盖。M07全半角后续抽验；不再重复全部题。仓库规则v1.1重新读取，前序四个本地ZIP结算已核验。ID已检查已知索引和本地路径；导入时仍须全局校验。对话为excerpt，用户可见四轮原话、AI摘要；不宣称完整聊天。未修改仓库。
