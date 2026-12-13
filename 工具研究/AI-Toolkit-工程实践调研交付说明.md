# AI-Toolkit 工程实践调研交付

## 交付文件

已完成四份独立 UTF-8 Markdown 文档，并按“研究报告、参考索引、设计输入、需求沉淀”分离职责，避免把同一内容在多份文件中重复维护。研究以官方规范、官方产品文档、项目源码/维护文档为主，包括 AGENTS.md、Agent Skills、MCP、GitHub Spec Kit、ADR/MADR、W3C PROV、RO-Crate、Git、SemVer、Keep a Changelog、SPDX、REUSE、GitHub 安全与供应链文档，以及 OpenAI 和 WorkBuddy 的当前官方能力说明。citeturn484461view0turn865330view1turn865330view2turn436799search0turn436799search2

[下载 ENGINEERING_RESEARCH.md](sandbox:/mnt/data/ENGINEERING_RESEARCH.md)

[下载 REFERENCE_INDEX.md](sandbox:/mnt/data/REFERENCE_INDEX.md)

[下载 DESIGN_INPUT.md](sandbox:/mnt/data/DESIGN_INPUT.md)

[下载 REQUIREMENTS.md](sandbox:/mnt/data/REQUIREMENTS.md)

## 关键研究结论

最有依据的总体方向不是建立一个“大一统 Agent 框架”，而是组合几个职责清晰的成熟机制：用作用域化规则解决“始终需要遵守什么”，用 Agent Skills 的 progressive disclosure 解决“什么时候加载哪种能力”，用 MCP 处理需要标准运行时发现和调用的外部工具，用 provenance 关系记录“输入—执行—输出—验证”，再用真实任务产生的 eval 与失败案例推动工具演进。Agent Skills 官方规范本身就采用“启动只加载 name/description、命中后加载 SKILL.md、需要时再读 scripts/references/assets”的三级披露方式；其维护方实践也明确建议从真实任务、修正、issue 和失败案例中提炼技能，而不是凭空生成冗长规则。citeturn865330view0turn865330view1turn337475view0turn337475view1

AGENTS.md 适合作为本地 coding Agent 的稳定规则和路由入口，但不能当成跨平台统一执行标准。Codex 当前会从全局范围和仓库根到工作目录逐层加载 AGENTS.md，并让更近目录的规则后注入、覆盖更上层规则；Agent Skills 的客户端指南也把 project-level 与 user-level scope、同名 skill 的确定性覆盖和 untrusted-project trust gate 作为成熟实现模式。citeturn484461view1turn337475view3

MCP 与 Skill 解决的是不同层次的问题：MCP 2025-11-25 规范分别定义 tools、resources、prompts，其中 tools 偏模型控制，resources 偏应用控制，prompts 偏用户显式选择；因此它更适合成为外部能力协议，而不是把所有提示词、规则和本地脚本强行包装成同一种对象。citeturn865330view2turn865330view3turn865330view4turn865330view5

## 平台差异与当前时效性结论

网页 ChatGPT 与本地 Codex/WorkBuddy 不应假设具有相同的文件发现、脚本运行和工具权限。WorkBuddy 官方文档显示其支持全局与项目级 Skills、上传/创建 Skill，并在安装时执行安全检查；ChatGPT Projects 则以 project instructions、上传文件、project sources 和项目内记忆为主要上下文机制。citeturn484461view3turn484461view4

这一部分存在重要的当前产品变化：截至 **2026 年 12 月 9 日**，OpenAI 官方已把可复用 ChatGPT 工作流的重点转向 Plugins；标准 Custom GPT 的退休日期为 **2026 年 12 月 11 日**。迁移时 GPT instructions 会成为 plugin 中的 skill，knowledge files 会成为 reference files，而 custom actions 不会自动迁移；官方同时说明 Standard Chat 当前不能运行安装 plugin 内捆绑的脚本。因此文档没有建议把 AI-Toolkit 的长期网页适配绑定到旧 Custom GPT 模型，而是把 ChatGPT 视为需要持续验证的 adapter 面。citeturn394657search0turn394657search1turn394657search3

## 归档、质量与上游维护结论

归档方面，报告采用 W3C PROV 的 `Entity / Activity / Agent` 作为概念骨架，因为该模型天然能表达实体被活动使用、生成和派生的关系；但没有建议直接实现完整 PROV 或 RO-Crate。RO-Crate 1.3.0 已能用一个 JSON-LD metadata document 描述文件集合、标识、软件、许可证和 provenance，能力很强，但对个人工具库起步阶段可能明显过重，因此文档建议先保留能回答“用了什么输入、什么工具版本、产生什么输出、如何验证”的最小关系集。citeturn896582search51turn436799search2

质量改进方面，Agent Skills 官方 eval 实践与项目目标高度一致：先从 2–3 个真实案例开始，同一任务比较 with-skill 与 without-skill 或旧版本，保存 outputs、timing 和 grading；客观性质用 assertions，难以程序化的写作风格、视觉质量等继续人工 review。这样能够避免一开始建立高成本、脱离实际使用的大规模 benchmark。citeturn337475view1

上游维护没有预设“所有工具统一采用 Submodule/Subtree/Vendoring/Fork”这一最终答案。Git 官方文档显示 Submodule 明确记录外部仓库 URL 和 gitlink commit；Git 自身也支持 subtree merge/vendor branch 思路；GitHub 官方 fork 流程则适合持续维护派生版本。因此报告把“修改量、更新频率、是否要求独立历史、完整 clone 体验、许可证和跨平台可访问性”作为逐工具选择条件，而不是提前统一技术方案。citeturn418518search9turn626078search23turn626078search41turn626078search22

## 边界与未完成核验

本阶段没有修改正式仓库，没有对现有 AI-Toolkit 工具质量作无证据评价，也没有确定最终目录、任务 ID、元数据 schema、数据库、MCP server、CI 技术栈或归档协议。用户仓库已确认当前公开可访问，但仓库内容质量调查仍被保留给独立的仓库调查阶段。citeturn759277view0

文档中明确记录了仍需技术验证的事项，包括同一 Agent Skill 在 Codex 与 WorkBuddy 中的实际发现/触发差异、ChatGPT Plugin 的导入与更新成本、网页到本地 Agent 的最低摩擦 handoff、自动 provenance 是否能在不保存敏感 prompt 全文的前提下满足复现需求，以及不同上游维护方案在现有工具上的实际冲突成本。这些均被标记为“待验证”而非已实现能力。