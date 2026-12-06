# 过渡、验收与参考依据（一次性执行清单，非运行指令）

## 执行顺序

以下操作需用户审核和授权；本包不含旧文件快照，不会自动改动仓库。

- [ ] 确认候选规范 2.0-rc2。检查现有脚本对根文件、schema_version、路径、类型和标题的依赖；备份未提交修改。
- [ ] 记录当前提交 SHA。将实际当前 README.md、AGENTS.md、ARCHIVE_SPEC.md 及可确认的历版规则内容（含 Git 历史中存在的版本）逐份原样保存到 `history/rules/<日期>-<版本或提交短SHA>/`，例如 `AGENTS.md.txt`、`README.md.txt`、`ARCHIVE_SPEC.md.txt`。目录内 `index.md` 记录原路径、来源提交、实际生效日期或未知、改动背景；校验保存内容与源一致。避免历史目录存在名为 AGENTS.md/CLAUDE.md 的自动入口；找不到的历史版本注明缺失。不要重新撰写旧规范。保留 Git 历史。
- [ ] 安装本包四份根文件和 checks 文件，更新项目指令和上传材料，只启用现行规则；旧项目会话不保证忘掉旧规则，使用新会话实测路由。没有成功读取时不能声称自动按需加载。
- [ ] 原始课件、习题与参考答案已在 GPT 项目来源，核对下一周实际用到的来源是否可读、版本和答案是否对应，不因仓库缺文件判断材料不足，也不要求复制到仓库。已齐备则不追加搜集任务；优先整理新使用的材料命名，保留现有原件及引用。对历史学习档案不重写、不迁移；只在批准且引用、脚本可校验时做必要命名变更。对于已有机器 ID 不轻易改变路径；可通过课程索引中文标题和人读材料命名改善检索。
- [ ] 合并已有尚未处理的结算，核实真实学习入口：已知 12月4日第三章 M01 阶段结算记录有残余问题，M02 已讲授并开始诊断；实际状态以更新后的证据为准。只校准下一周所需状态，不重做历史档案。
- [ ] 在真实客户端用 `checks/acceptance.md` 验收教学行为和跨会话恢复；取一份测试包在备份/临时目录测试现有导入器，检查幂等、ID、引用、状态及新复习材料分离。额外实测两次同章更新、阶段 PDF 与源一致、文件实际可打开、中文/公式/图示/分页，以及旧源缺失时不覆盖；确认 `review/` 在根目录可直接访问，完整原文的实际补存路径可用。失败先修阻塞问题，不做全库迁移。
- [ ] 启动至少一周实践。粗记实际学习时间、等待/管理耗时、实际完成内容、独立结果、延迟复验与典型偏差。非阻塞问题集中复盘；不提前构建复习调度器。期末依证据决定继续试行、调整或回退。新旧内容难度及历史计时不足，不能由一周直接证明因果或长期最优。

## 设计取舍

- 根 AGENTS 精简，仅两层；README 面向人；教学专项按行为分节，档案专项保持路径兼容；测试和过渡不进日常上下文。规则之间单一职责，避免冲突。
- 保留既有 schema_version: 1 和核心文件类型，新增根目录 `review/<course>/` 作为章节知识结构的持续更新入口（Markdown 唯一可编辑源，同版本 PDF 人读呈现），可选 `dialogues/` 保存原始对话 PDF 阅读副本；二者均非旧导入器新类型。旧工具尚未运行测试，兼容性是设计目标，不是已验证事实。
- 历史规则快照使用 `.md.txt` 原样保存内容并索引出处；旧指令不触发自动发现，不上传到网页项目。现有档案内容保留原状，命名仅在安全必要时改动。
- 网页 GPT 不保证自动加载、持久状态或完整逐字导出；可见节选如实标记。原始聊天和文件依实际可用渠道保存。试行期间不新增 Agent 软件、复杂调度、全面数据迁移或自动诊断算法。

## 工程参考（2026-12-05 核查）

- Sentry [agents-md/SKILL.md](https://github.com/getsentry/skills/blob/main/skills/agents-md/SKILL.md)：精简根指令、引用准确路径、避免重复。读取的 blob SHA `bd92e4a9df47f63bd943bc3d5011da0b3d6e04ff`。
- GitHub [Custom instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)：全局与专项指令、短小自包含。不同客户端加载机制不等同网页 GPT。
- Anthropic [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)：最小上下文与真实失败驱动修订。
- Anthropic [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)：按需加载、渐进披露；借鉴原则，不强制采用 Skill 文件结构。
- OpenAI [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)：真实任务级评估、持续回归验证。
- 用户 [AI-Toolkit author-edit](https://github.com/alaskevin2006-del/AI-Toolkit/blob/main/skills/author-edit/SKILL.md)：保留有效原话、事实与推测分离、简明写作。
- 原 AI-Learning 文件读取时的 blob SHA：README `c0cbee2ffe9af71098f64d84646e6f0828604555`；AGENTS `17fe49c1d588a20b65f1b399d1070c86df761f21`；ARCHIVE_SPEC `16fe78378b64eb1fb77a8b0a853747c87e63bbaf`。执行迁移前重新确认当前版本。

教学内容依据已审核的 V0.4 八条原则、此前问题分析及学习科学研究（KLI、形成性反馈、示例学习/渐隐、自我解释、概念图、提取练习及连续再学习）；工程参考仅支撑规范组织，不证明教学组合有效。新规则的执行稳定性及学习收益均需实践验证。
