---
schema_version: 1
id: biochemical-computing--intro--issues
type: issues
course_id: biochemical-computing
title: 初始认知问题索引
unit_id: intro
updated_at: '2026-11-30'
map_revision: 1
---

# 初始问题索引

会话 Q01–Q10 与本表题名中的 Q 标签对应；以下规范 ID 为初次注册候选，导入时核查旧 ID 并建立映射。未有原始答复证据的初始问题保持 open。

| 问题 ID | 知识点 | 类型 | 问题 | 状态 | 首次证据 | 最近证据 | 待处理事项 |
|---|---|---|---|---|---|---|---|
| m01--q001 | m01--k001 | 基础概念 | NAD⁺与 NADH 角色混淆；催化循环再生 | awaiting-retest | `biochemical-computing--s20261130-806982--dialogue#d001` | `biochemical-computing--s20261130-806982--dialogue#d001` | 纠正：NAD⁺ 接受电子形成 NADH，酶在催化循环再生；未独立复验。 |
| m01--q002 | m01--k002 | 基础概念 | 短时速率与长期平衡；平衡到达时间是否可估计 | awaiting-retest | `biochemical-computing--s20261130-806982--dialogue#d001` | `biochemical-computing--s20261130-806982--dialogue#d001` | 短时区别未作答；动力学参数可用于估计有效阈值时间；严格平衡往往是渐近概念。 |
| m01--q003 | m01--k004 | 技术机制 | 竞争反应是否为严格逆反应，信号稳态是否等于整体平衡 | resolved | `biochemical-computing--s20261130-806982--dialogue#d001` | `biochemical-computing--s20261130-806982--dialogue#d002` | MDH 与 LDH 为不同反应，信号浓度可不变但通量非零；R1 核心通过。首次见 d001。 |
| m02--q001 | m02--k003 | 材料待核实 | 非门 NAD⁺/NADH 输出定义不一致、具体反应方向 | open | `biochemical-computing--s20261130-806982--dialogue#d003` | `biochemical-computing--s20261130-806982--dialogue#d003` | XOR p.1 文字与 p.2 图定义待核对；需确认初始化及恢复机制。 |
| m02--q002 | m02--k004 | 技术机制/实现待核实 | Q05 输出有效性、阈值、采样时刻与下一级触发 | open | `biochemical-computing--s20261130-806982--dialogue#d002` | `biochemical-computing--s20261130-806982--dialogue#d002` | 已理解过早传递旧值；原始材料仅提出实时检测与阈值判定，具体时序待确认。 |
| m02--q003 | m02--k002 | 技术机制 | 竞争酶不是输出酶；AND/OR 条件及阈值关系 | awaiting-retest | `biochemical-computing--s20261130-806982--dialogue#d003` | `biochemical-computing--s20261130-806982--dialogue#d003` | 输出是物质浓度；竞争酶改变净通量，阈值要有可区分区间。需独立推导 AND/OR。 |
| m02--q004 | m02--k001 | 实现待核实 | Q01 谁控制固定化酶插拔 | open | 开场问题索引（对话未逐字收录） | 开场问题索引（对话未逐字收录） | 汇报 pp.6–7、XOR p.1 提出插拔和控制接口，具体执行机构待询问。初始问题。 |
| m03--q001 | m03--k001 | 材料联系 | Q04 直接生化级联与电化学接口是否冲突 | awaiting-retest | `biochemical-computing--s20261130-806982--dialogue#d004` | `biochemical-computing--s20261130-806982--dialogue#d004` | 专利同时允许两种接口；XOR 为隔离反应器路线，非逻辑冲突；解释后未独立复验。 |
| m03--q002 | m03--k003 | 实现待核实 | Q08 规模化、串扰、底物供给及并行 | open | `biochemical-computing--s20261130-806982--dialogue#d004` | `biochemical-computing--s20261130-806982--dialogue#d004` | 同容器可能串扰；隔离可复用同一反应体系；真实规模化证据不足。 |
| m04--q001 | m04--k001 | 技术机制 | A/B 会不会相互消耗殆尽；为何是正反馈 | awaiting-retest | `biochemical-computing--s20261130-806982--dialogue#d005` | `biochemical-computing--s20261130-806982--dialogue#d006` | 持续生成和受对方催化消耗，差异可放大；回答部分正确，未完整复述。首次见 d005。 |
| m04--q002 | m04--k002 | 技术机制/实现待核实 | 撤去 S/R 后如何保持状态；是否需要持续物质和能量供给 | open | `biochemical-computing--s20261130-806982--dialogue#d005` | `biochemical-computing--s20261130-806982--dialogue#d007` | 区分写入信号与非信息性供给；具体反应、双稳态条件、存储寿命缺少验证。首次见 d005，d006。 |
| m04--q003 | m04--k003 | 材料待核实 | SR 输入具体是什么；A/B 由何种底物生成 | open | `biochemical-computing--s20261130-806982--dialogue#d006` | `biochemical-computing--s20261130-806982--dialogue#d006` | 专利只给功能角色和相互作用；具体物质组合及反应式未给出。 |
| m05--q001 | m05--k002 | 技术机制 | 负反馈是否足以推出持续振荡 | awaiting-retest | `biochemical-computing--s20261130-806982--dialogue#d008` | `biochemical-computing--s20261130-806982--dialogue#d008` | 不充分；可能收敛稳态或衰减振荡；需独立复验及具体动力学。 |
| m05--q002 | m05--k003 | 实现待核实 | Q06 时钟周期与反应延迟、平衡及有效输出匹配 | open | `biochemical-computing--s20261130-806982--dialogue#d003` | `biochemical-computing--s20261130-806982--dialogue#d003` | 振荡器专利未给出完整同步匹配；本轮后置。 |
| m06--q001 | m06--k001 | 技术机制 | Q02 运算结果如何组织下一次计算 | open | 开场问题索引（对话未逐字收录） | 开场问题索引（对话未逐字收录） | M6 已预览，未验收；初始问题。 |
| m06--q002 | m06--k002 | 架构待核实 | Q03 能否实现存储程序与自主计算 | open | `biochemical-computing--s20261130-806982--dialogue#d003` | `biochemical-computing--s20261130-806982--dialogue#d003` | 逻辑完备性不等于可编程或存储程序；M6 预览后未作答。 |
| m06--q003 | m06--k003 | 架构待核实 | Q07 存算一体具体如何实现 | open | 开场问题索引（对话未逐字收录） | 开场问题索引（对话未逐字收录） | M6 尚未正式学习；初始问题。 |
| m07--q001 | m07--k002 | 研究评价 | Q09 为什么不用电子计算机；实际速度、能耗、成本及应用 | open | `biochemical-computing--s20261130-806982--dialogue#d004` | `biochemical-computing--s20261130-806982--dialogue#d004` | 原位生化信息处理是潜在价值而非已验证优势；电子存储也可能耗能，需实际比较。 |
| m08--q001 | m08--k001 | 理论与研究目标 | Q10 生化计算与模拟生命机制的关系 | open | 开场问题索引（对话未逐字收录） | 开场问题索引（对话未逐字收录） | 后置；初始问题。 |
