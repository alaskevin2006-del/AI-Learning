---
schema_version: 1
course_id: coa
unit_id: ch04
session_id: s20261207-5e4e0c
created_at: '2026-12-07'
map_revision: 1
id: coa--s20261207-5e4e0c--settlement
type: settlement
title: M02 主体收口及 M03 续学入口
kind: learning
mode: continuation
scope:
- coa--ch04--m02
status: partial
continues: s20261207-521af7
---

# 状态增量
M02主体允许推进，不代表完整独立通过或长期保持。M01原段保持不变；本段没有新增M01验收。

| 知识点ID | 范围 | 处理 | 讲授 | 最近有效验收 | 日期 | 复验 | 证据及边界 |
|---|---|---|---|---|---|---|---|
| coa--ch04--m02--k001 | required | covered | taught | failed | 2026-12-07 | due | coa--s20261207-5e4e0c--dialogue#d002 核心部分独立正确，整体CPU组成/总线方向仍待确认 |
| coa--ch04--m02--k002 | required | covered | taught | independent | 2026-12-07 | due | coa--s20261207-5e4e0c--dialogue#d003 字长与两种编址应用正确；机器字长区别后续混合复验 |
| coa--ch04--m02--k003 | required | covered | taught | failed | 2026-12-07 | due | coa--s20261207-5e4e0c--dialogue#d001 定义矛盾但排列正确；#d002 小端正确，大端歧义不新增失败 |
| coa--ch04--m02--k004 | required | covered | taught | failed | 2026-12-07 | due | coa--s20261207-5e4e0c--dialogue#d002 大容量换算未通过；#d003 小容量位置数、最小位数及芯片容量独立正确，整体仍待验证 |
| coa--ch04--m02--k005 | required | covered | taught | failed | 2026-12-07 | due | coa--s20261207-5e4e0c--dialogue#d001 时间周期独立正确；#d002 带宽计算未通过；#d003 传输位数/状态数独立正确，带宽定义仍待确认 |

## 问题增量（候选编号，待导入核定）
| ID | 关联 | 内容 | 状态 | 首次证据 | 最近证据 | 后续 |
|---|---|---|---|---|---|---|
| coa--ch04--m02--candidate-38eb6d | coa--ch04--m02--k001 | 功能/物理归属、CPU/主机 | awaiting-retest | coa--s20261207-5e4e0c--dialogue#d001 | coa--s20261207-5e4e0c--dialogue#d002 | CPU/控制总线混合复习 |
| coa--ch04--m02--candidate-bb3af1 | coa--ch04--m02--k002、k004 | 字/字节与容量单位 | awaiting-retest | coa--s20261207-5e4e0c--dialogue#d001 | coa--s20261207-5e4e0c--dialogue#d003 | 基本分组已通过；较大容量、KB单位在M04复验 |
| coa--ch04--m02--candidate-779d4d | coa--ch04--m02--k005 | 位数与状态数混淆 | resolved | coa--s20261207-5e4e0c--dialogue#d001 | coa--s20261207-5e4e0c--dialogue#d003 | 基础辨析通过，带宽剩余问题另见下项 |
| coa--ch04--m02--candidate-ea90fa | coa--ch04--m02--k003 | 大小端定义与单位 | awaiting-retest | coa--s20261207-5e4e0c--dialogue#d001 | coa--s20261207-5e4e0c--dialogue#d002 | 后续混合练习 |
| coa--ch04--m02--candidate-5dcdf6 | coa--ch04--m02--k005 | 数据宽度与带宽、实际计算 | awaiting-retest | coa--s20261207-5e4e0c--dialogue#d002 | coa--s20261207-5e4e0c--dialogue#d003 | 后续带宽/Cache性能计算 |

下一入口：M03 半导体存储芯片组织、译码与片选；M04 扩展、连接及编址混合练习。复习源单独交付。对话为真实节选；未取得完整客户端导出。未修改仓库，不覆盖state/issues，未测试旧导入器。
