---
schema_version: 1
course_id: coa
id: coa--s20261207-521af7--settlement
type: settlement
title: M01 阶段收口及 M02 讲授检查点
unit_id: ch04
session_id: s20261207-521af7
created_at: '2026-12-07'
map_revision: 1
kind: learning
mode: initial
scope:
- coa--ch04--m01
- coa--ch04--m02
status: partial
---

# 本段待合并状态增量

日期：2026-12-07。M01主体已取得独立证据，允许推进；并非所有知识点通过。M02已讲未验。未结束全章学习，本包为用户要求的模块检查点，不是完整阶段终结交付。独立证据为应答者按独立作答要求所作实际回答，是否查看资料未知。未取得完整客户端对话及独立答案文件。

| 知识点 | 范围 | 本段处理 | 讲授 | 最近有效验收 | 验收日期 | 复验 | 证据 |
|---|---|---|---|---|---|---|---|
| coa--ch04--m01--k001 | required | covered | taught | independent | 2026-12-07 | unknown | coa--s20261207-521af7--dialogue#d004 |
| coa--ch04--m01--k002 | required | covered | taught | failed | 2026-12-07 | due | coa--s20261207-521af7--dialogue#d005 |
| coa--ch04--m01--k003 | required | covered | taught | independent | 2026-12-07 | unknown | coa--s20261207-521af7--dialogue#d005 |
| coa--ch04--m01--k004 | required | covered | taught | independent | 2026-12-07 | due | coa--s20261207-521af7--dialogue#d003 |
| coa--ch04--m01--k005 | required | covered | taught | independent | 2026-12-07 | unknown | coa--s20261207-521af7--dialogue#d004 |
| coa--ch04--m01--k006 | required | covered | taught | independent | 2026-12-07 | unknown | coa--s20261207-521af7--dialogue#d004 |
| coa--ch04--m01--k007 | required | covered | taught | failed | 2026-12-07 | due | coa--s20261207-521af7--dialogue#d005 |
| coa--ch04--m01--k008 | required | deferred | unknown | untested | — | due | coa--s20261207-521af7--dialogue#d005 |
| coa--ch04--m02--k001 | required | covered | taught | untested | — | unknown | coa--s20261207-521af7--dialogue#d006 |
| coa--ch04--m02--k002 | required | covered | taught | untested | — | unknown | coa--s20261207-521af7--dialogue#d006 |
| coa--ch04--m02--k003 | required | covered | taught | untested | — | unknown | coa--s20261207-521af7--dialogue#d006 |
| coa--ch04--m02--k004 | required | covered | taught | untested | — | unknown | coa--s20261207-521af7--dialogue#d006 |
| coa--ch04--m02--k005 | required | covered | taught | untested | — | unknown | coa--s20261207-521af7--dialogue#d006 |

## 问题增量（编号待导入核定）
| 问题候选ID | 关联知识点 | 内容 | 状态 | 首次证据 | 最近证据 | 后续入口 |
|---|---|---|---|---|---|---|
| coa--ch04--m01--candidate-558036 | coa--ch04--m01--k002 | ROM与辅存逻辑卷的归属混淆 | open | coa--s20261207-521af7--dialogue#d004 | coa--s20261207-521af7--dialogue#d005 | 后续ROM芯片模块、非易失设备反例复验 |
| coa--ch04--m01--candidate-aea51e | coa--ch04--m01--k007 | 两层次的控制主体未建立 | open | coa--s20261207-521af7--dialogue#d003 | coa--s20261207-521af7--dialogue#d005 | Cache控制器与缺页处理对比后复验 |
| coa--ch04--m01--candidate-1d5088 | coa--ch04--m01--k004 | 易失性与主存选型因果倒置 | awaiting-retest | coa--s20261207-521af7--dialogue#d005 | coa--s20261207-521af7--dialogue#d005 | 后续SRAM/DRAM对比变式复验 |

## 下一入口
M02 集中独立验收：主存组成/接口、字与字节编址、大小端、容量、存取时间与周期、带宽。使用教材4.4–4.6和自编变式；当前未有作答。M01的逻辑/物理地址及透明性细节后置；不是失败。M03–M08尚未正式完成。

M01个人知识结构更新见 coa--ch04--m01--s20261207-521af7--cognition 及单独交付的阶段 Markdown。M01题5对Cache局部性及选型条件的迁移为初步有效证据，不代替后续Cache模块验收。M02前置讲授涉及的M04扩展示例只记预习/示范，不提前给独立通过。

本包只含新增候选地图和本段证据/结算，不覆盖 state/issues；本地合并前检查最新仓库与ID，旧导入器兼容性尚未测试。后续新证据另建段并关联 continues: s20261207-521af7。
