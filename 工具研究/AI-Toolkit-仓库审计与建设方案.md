# 个人 AI-Toolkit 仓库深度审计与渐进建设方案

## 结论摘要

截至 **2026 年 12 月 9 日**，该仓库已经不是“随手堆放提示词”的状态，而是形成了一个小型、方向基本正确的原型：以 `AGENTS.md` 做任务路由，以三个 `skills/*/SKILL.md` 承载写作、提示词设计和演示文稿能力，以 `references/` 冻结部分上游材料，以 `evals/` 保存实验案例和产物，再通过 `AI-Toolkit-Web.md` 给网页端提供合订本。README 对本地 Agent、网页模型和换电脑后的使用方式也已有明确说明。citeturn524024view2turn524024view3turn215149view5

但它现在更准确的定位是：**“三项技能的个人化实验仓库”**，还没有达到“可持续演进、可复现验证、跨平台发现与调用、可追踪变更的个人 AI 能力基础设施”。当前最主要的瓶颈并不是缺少更多工具，而是**证据链和系统边界还没有建立完整**：上游材料与本地规则之间没有逐条映射；“上游条件”实验实际上只是把两份上游文档作为上下文，并非运行真正的上游工具；实验没有固定模型参数、运行元数据、Token、耗时和盲评；PPT 实验虽然做了真实渲染和编辑验证，却没有控制生成者和迭代预算；GitHub 页面当前只显示一个提交，而上传脚本会把所有改动以统一的 `Update AI-Toolkit` 消息直接提交到 `main`，因此八项需求中最薄弱的一项实际上是**版本与变更溯源**。citeturn671279view3turn215149view0turn524024view0turn215149view4

因此不建议推倒重建，也不建议立即引入大量 Agent 框架。最合适的路线是：**保留现有三个 skill 和目录思想，用少量元数据、实验规范和 Git 治理把它“固化成可验证系统”**；随后再通过真实任务发现缺口，按需引入外部工具。Agent Skills 本身正是以 `SKILL.md + scripts/references/assets` 和渐进加载为核心的轻量标准，与你现有结构天然兼容，现阶段没有理由换掉这一层。citeturn900160view0turn446417search1

本次研究是**只读审计**。我实际读取了仓库当前公开 `main` 下的 README、AGENTS、三个技能、主要 references、eval 脚本、PPT 验收记录、网页构建脚本、渲染脚本和上传脚本，并查阅了相关上游项目。GitHub 可访问页面显示仓库当前只有 **1 个 commit**，但本研究环境未能从公开页面取得该 commit 的 SHA，因此我不能把本报告伪装成“固定 commit 审计”。你提供的 `821dc45f76b0c3fdf4dd260cee3fffec21e27fe0` 是 tree SHA，不应当当作 commit SHA 使用；在建立正式审计基线前，应先记录 `git rev-parse HEAD`。citeturn524024view0

## 现有能力、来源与改造审计

### 当前能力矩阵

| 能力 | 当前入口 | 实际作用 | 已有证据 | 当前判断 |
|---|---|---|---|---|
| 写作 / 改稿 | `skills/author-edit/SKILL.md` | 通知、邮件、研究记录、纪要、日记、英文讲稿、项目材料；强调不新增无依据事实、保留限定和作者声音 | 技能正文；3 个小型写作案例 | **保留，但需要扩大实验覆盖** |
| 提示词 / 任务交接 | `skills/prompt-brief/SKILL.md` | 把零散要求转换成可独立执行的下游任务说明；强调输入、权限、验收、实现自由 | 会议交接测试、编程 Agent 测试 | **保留，是当前最接近“跨平台能力层”的模块** |
| PPT 策划、制作、验收 | `skills/presentation-design/SKILL.md` | 受众分析、叙事组织、原生 PPTX、模板处理、渲染、可编辑性检查 | 2 个三页案例、PowerPoint 渲染、编辑回读 | **保留，但需拆分“设计规则”和“执行后端”** |
| 路由 | `AGENTS.md` | 根据交付物选择 skill，只读命中的 skill | 规则简洁，和 Agent Skills 渐进加载一致 | **保留** |
| 网页端入口 | `AI-Toolkit-Web.md` | 将三个 skill 合订为单文件 | `tools/build_web.py` 自动生成 | **保留，但加入生成一致性检查** |
| 上游材料冻结 | `references/` | 保存部分原始资料、许可证、commit 与 SHA-256 | `sources.json`、`survey.json` | **思路正确，但元数据分裂** |
| Eval | `evals/` | 小型人工对照实验、PPT 示例与验收 | `compare.py`、`code_case.py`、结果文件 | **已有“实验意识”，但尚不能支持可靠选型** |
| PPT 渲染 | `render.ps1` | PowerPoint COM 导出 PNG，并做有限边界检查 | 脚本和验收记录 | **实用，应保留为 Windows adapter** |
| Git 上传 | `上传工具箱.cmd` | `git add -A`、自动 commit、push main | 脚本 | **高优先级修改** |

这一结构的优点在于职责已经有初步分离：`AGENTS.md` 只负责发现和路由，`skills` 承载执行规则，`references` 用于来源证据，`evals` 用于验证。README 也明确要求“修改优先从失败样例开始”，并要求同模型同输入复测，这与 eval-driven development 的方向相符。OpenAI 当前的评估指南同样建议从真实任务、失败案例和持续日志构造 eval，而不是靠“感觉变好了”。citeturn524024view2turn925227search0

### 三个技能究竟是“上游工具改造”还是“本地重新编写”

这里需要修正一个容易产生误解的说法：**当前三个运行时 skill 并不是某个上游项目的 fork 或薄封装，而是 Agent 综合若干资料后重新编写的本地规则。** 因此，目前并不存在可以可靠执行的“原版 vs 修改版逐行 diff”。`references/选择依据.md` 明确说明保存的是上游“部分文件原始副本”，并说明本地运行时技能是针对目标任务编写的；PPT 的选择记录也明确写着只是借鉴多个项目的职责划分、情境判断和原生对象思路，没有把这些项目整套装进来。citeturn671279view2turn114484view5

`author-edit` 明显吸收了几类思想：18F 的 plain-language 强调读者和必要信息；`humanizer-zh` 提供语域区分；本地规则则主动舍弃了“错字、语气词、表情数量”等配额，转而强调事实边界、作者声音和文体差异。18F 的原仓库已经在 2023 年归档，内容采用 CC0；`humanizer-zh` 是 MIT 项目，当前公开说明中确实包含 S1–S3 等语域规则以及人为瑕疵/配额策略。citeturn671279view2turn446417search5turn446417search6

`prompt-brief` 的核心来源不是“提示词技巧大全”，而是 Spec Kit 的“可观察结果/用户场景”思想以及 Anthropic 教程的“清晰、完整上下文”思路。本地版本刻意没有复制 Spec Kit 的分支、脚手架和完整工作流，而是只取了“任务交给下一执行者时必须可独立执行、完成条件可观察”的思想。这种删减是合理的，因为 GitHub Spec Kit 本身已经发展成一套包含 SDD、bug fixing、idea assessment、extensions、presets 的完整软件工程流程，直接引入个人通用提示词生成器会严重超出当前需求。citeturn671279view2turn446417search4

`presentation-design` 则是更明显的综合产物：它参考了 Anthropic PPTX skill、PPTAgent、Presenton、presentation-skill、slide-skill、PptxGenJS、python-pptx、SlidesGen-Bench、PresentBench 和 Assertion–Evidence，但当前实际执行依赖只落在 PowerPoint、python-pptx 与本地 PowerShell 渲染脚本上。仓库自己也已经明确记录“其余项目用于比较，没有安装完整运行时”。citeturn114484view4turn114484view5

这意味着未来的 provenance 不应该试图维护一个虚假的“fork diff”，而应维护一个**规则来源映射**，例如：

```yaml
rule_id: ppt.evidence.native_chart
skill: presentation-design
statement: 数值比较优先使用原生图表并保留数据工作簿
origin:
  type: synthesis
  sources:
    - repo: scanny/python-pptx
      commit: ...
      evidence: embedded workbook chart support
    - repo: gitbrent/PptxGenJS
      commit: ...
status: accepted
reason: editable numerical evidence
validated_by:
  - eval: ppt-pilot-v1
```

这样才能回答“这一条规则是个人偏好、上游经验，还是实际实验得来的”。

### 当前文档和 provenance 的具体问题

当前 `sources.json` 已经很好地记录了 18F、humanizer-zh、Spec Kit、Agent Skills 和 Anthropic 教程的 commit、文件路径与 SHA-256，这是非常值得保留的设计。citeturn114484view3

但证据管理现在出现了三种分裂。第一，PPT 来源单独存放在 `references/presentations/survey.json`，与 `sources.json` 形成两套 schema。第二，`references/选择依据.md` 提到了 `errata-ai/Google`，但 `sources.json` 中没有该来源。第三，Anthropic 教程在 `sources.json` 中有 commit 和 hash，却没有 `local` 字段，说明其本地冻结状态与其他来源不同。citeturn114484view3turn671279view2

还存在一个明确的文档漂移信号：`references/选择依据.md` 写“**两项运行时技能**由本库针对目标任务编写”，而当前仓库已经存在三个运行时技能。这说明添加 presentation skill 后，旧的来源说明没有同步更新。citeturn671279view2turn524024view0

这类问题不是大故障，但正是未来 Agent 重构最容易放大的问题。建议把 `sources.json` 和 `survey.json` 合并为一个 `references/catalog.yaml` 或 `catalog.json`，所有来源统一至少包含：

```text
id
repo/url
snapshot_commit_or_version
license
retrieved_at
local_files
sha256
used_by
usage_type = copied | adapted | inspiration | evaluated | runtime_dependency
verified_scope
notes
```

其中 `usage_type` 很重要：它可以防止“研究过某项目”被误解成“当前工具实际使用某项目”。

## 既有实验的证据强度与新实验体系

### 写作与提示词实验审计

当前 `compare.py` 的实验设计有一个很好的基础：三个条件分别运行在独立临时目录中，使用 `--ephemeral --ignore-user-config --ignore-rules -s read-only`，并且外层明确要求“不调用工具、不访问文件”；三组都使用相同的 `cases.json`，并且生成出的 prompt 会再次交给另一次模型调用执行，因此不是只比较提示词表面文本，而是至少检查了一层“提示词 → 下游成品”。citeturn114484view0turn114484view1

但这个实验**不能证明工具库优于“原始上游工具”**。所谓 `upstream` 条件实际上只是给写作任务附上 `18F plain-language.md`，给 prompt 任务附上 `spec-template.md`；并没有运行 18F 的任何完整工具，也没有运行 Spec Kit 的真实工作流。仓库自己的结果文档也明确承认“这里只将原版 spec-template 作为方法参照，没有测试整套 Spec Kit 工作流”。因此未来实验名称应从 `upstream` 改成 `raw-reference` 或 `source-document`，否则容易造成因果解释错误。citeturn114484view0turn671279view3

第二个问题是**模型没有被显式锁定**。脚本没有给 Codex CLI 传模型参数，只是在运行后从 stderr 读取 `model:`。因此 2026-11-29 那一次恰好记录为 `gpt-6.2-sol`，不意味着未来再次执行会自动复现同一模型，更不意味着模型快照、推理强度、采样参数等一致。citeturn114484view0turn671279view3

第三个问题是**样本和评价不足**。目前写作只有通知、短日记、两句英语讲稿和一次会议交接，再加一个 held-out 编程 prompt；结果文档自己也承认是“单模型、小样本、非盲评”，且会议复测用了促成规则修改的同一案例，因此只能证明针对性修复，而不能证明泛化提升。citeturn114484view1turn114484view2turn671279view3

第四个问题是你特别要求关注的效率指标目前完全没有被记录。`compare.py` 只保存文本和打印模型名称，没有记录输入/输出 token、缓存 token、wall-clock latency、失败重试、CLI 版本、模型参数、进程退出状态详情和人工修改时间，因此当前没有任何证据支持“工具库更省 Token、更高效”这样的结论。citeturn114484view0

已有实验能支持的最强结论，应限制为：

> 在 2026-11-29 的一组小型合成任务上，三种条件都能正确保留关键事实；当前工具库没有表现出普遍正确率优势，但暴露并修正了一个“过度补充未明确字段”的具体失败。编程任务中三组最终函数均通过 5/5 手工测试，因此这道题没有显示工具库优势。跨模型、真实长文、个人语气、时间节省等尚无证据。citeturn671279view3

这份结果记录的克制程度其实很好，应当延续这种写法。

### PPT 实验审计

PPT 部分比普通文本 eval 多走了一步：仓库记录显示四个 PPTX 都实际用 Microsoft PowerPoint 打开，并导出为 1440×810 PNG；两组共 12 页经过视觉检查；优化稿修改后重新渲染；还通过临时副本验证了标题和图表数据可编辑，并重新打开和导图。渲染脚本本身也确实会逐页导出图片并检查元素越界和部分文本底界。citeturn215149view0turn325396view0

所以这不是“只检查 Python 代码是否运行”的伪 PPT 测试，而是**真的检查了最终成品渲染和部分可编辑性**。这一点应保留。

但它仍然不是公平的工具对照实验。验收文档明确写明：直接条件是独立 Codex CLI 会话，优化条件则由开发助手依据受众、页功能和渲染结果“多次修改”；生成者和迭代预算没有控制，因此不能用两组最终效果差异推断 presentation skill 的因果效果。citeturn215149view0

而且所谓“可复现”目前只是**可以重建最终硬编码版本**：`direct_source.py` 与 `build_examples.py` 能重新生成相同 PPTX，但并没有保存“模型如何从输入自动生成这些脚本”的完整调用过程。所以它可以复现 artifact，不可以复现 AI 实验流程。citeturn215149view1turn215149view2

### 建议的新实验协议

OpenAI 当前评估指南建议使用任务特定 eval、真实分布数据、持续记录，并把自动评分与人工判断结合；对于主观生成任务，盲化 pairwise comparison 通常比模糊的总分更可靠。citeturn925227search0turn925227search1

你的个人工具库规模不需要复杂统计平台。建议第一阶段只采用以下四个实验条件：

| Arm | 含义 |
|---|---|
| A `direct` | 只给任务、材料和必要运行权限 |
| B `upstream-real` | 真正运行上游工具/skill；如果上游只是文档，就明确标注 `raw-reference` |
| C `toolkit` | 当前 AI-Toolkit |
| D `composition` | 只有任务确实需要时才测试多 skill / 多工具组合 |

所有 arm 必须固定：模型标识、推理强度/参数、输入材料、允许的工具、时间预算、重试政策、交付格式。每个任务至少进行 **3 次独立运行**，但这不是为了制造一个“显著性数字”，而是为了发现生成波动；昂贵的 PPT 任务可先 2 次探索，确认差异值得后再扩充。

每次运行建议记录：

```json
{
  "run_id": "...",
  "case_id": "...",
  "arm": "direct|upstream-real|raw-reference|toolkit|composition",
  "repo_commit": "...",
  "skill_versions": {"author-edit": "..."},
  "upstream_commit": "...",
  "model": "...",
  "model_settings": {},
  "runner": "codex|chatgpt|local-agent|...",
  "runner_version": "...",
  "input_hash": "...",
  "start_time": "...",
  "elapsed_ms": null,
  "input_tokens": null,
  "cached_tokens": null,
  "output_tokens": null,
  "retries": 0,
  "tool_calls": [],
  "artifact_paths": [],
  "automatic_checks": {},
  "human_edits_minutes": null,
  "human_edits_count": null,
  "blind_scores": [],
  "notes": ""
}
```

如果平台拿不到 Token，就写 `null`，绝不估算；如果无法知道模型快照，就记录平台暴露的最精确信息。

优先用真实任务建立四组 case：

| 能力 | 首批真实任务 | 主要评分 |
|---|---|---|
| author-edit | 课程通知、给老师邮件、实验记录、项目复盘、中文长文改稿、英文讲稿 | 事实保持、限定保持、语气匹配、冗余、人工修改分钟 |
| prompt-brief | 网页深度研究、代码仓修改、文件整理、学习辅导、跨工具任务 | 可独立执行、权限真实性、缺失输入、验收可观察性、最终下游成功 |
| presentation | 算法教学、学术汇报、项目决策、比赛路演、套真实模板 | 信息正确、受众适配、叙事、视觉、数据可查、可编辑性、模板保真、人工返工 |
| routing | 模糊混合任务，例如“整理材料并做 5 页汇报” | 是否调用正确 skill、是否过调用、是否漏掉必要组合 |

评分不要只设一个 100 分总分。先做**硬性失败门**：新增虚构事实、遗漏关键限定、生成不可打开 PPT、破坏模板、提示词要求不存在的权限等，出现即 fail。通过硬门后，再按任务维度进行 1–5 或 pairwise 判断。

为了减少调参污染，建议每种能力保留三层数据：

```text
evals/
  author-edit/
    dev/          # 可以看、可以调
    regression/   # 已知失败，必须持续通过
    holdout/      # 修改 skill 时不读答案，只在阶段结束时测试
```

Promptfoo 值得作为**第二阶段**的 eval runner 候选，而不是立即重写所有脚本。其当前项目是 MIT 开源 CLI，支持多模型、测试集、断言和 CI；更重要的是，OpenAI 在 2026 年 11 月关闭原 Hosted Evals 后，官方迁移文档当前直接建议应用评估使用 Promptfoo。citeturn446417search9turn925227search2

## 外部开源工具筛选与缺口判断

当前最重要的结论是：**不要因为能力表里只有三个 skill 就认为仓库“不够丰富”。** 现在真正缺少的是评估基础设施、来源映射、版本治理和执行 adapter；再引入十几个生成工具会让问题更难解决。

建议把外部候选分为“立即引入”“实验性接入”“暂不引入”。

### Agent Skills：继续作为核心格式，不重新造标准

[agentskills/agentskills](https://github.com/agentskills/agentskills) 当前公开规范要求每个技能至少包含 `SKILL.md`，并允许附带 `scripts/`、`references/`、`assets/`；规范推荐通过 name/description 发现，再按需加载技能正文和其他资源。你的仓库现有结构与这一模型高度一致。citeturn446417search1turn900160view0

**建议：立即保留并升级兼容性。** 不必复制整个 reference implementation，只需在 CI 中增加官方格式验证或等价的轻量检查。当前三个 skill 的 frontmatter 已经符合 `name` 与 `description` 基本要求。citeturn850082view2turn850082view3turn850082view4

### Promptfoo：作为 eval runner 候选，优先级高

[promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) 当前为 MIT 开源，支持 prompt/agent/RAG eval、多模型比较、断言、CI 和本地运行；其项目本身也提供 `promptfoo-evals` Agent Skill。citeturn446417search9turn446417search10

**建议：引入，但只承担实验执行与结果结构化，不承担“如何评分”的全部设计。** 你的现有 task-specific rubric 和 PPT artifact checks 应继续由仓库自己维护。

### Anthropic PPTX skill：作为真正的上游对照组，不直接替换当前 skill

[anthropics/skills 的 `skills/pptx`](https://github.com/anthropics/skills/tree/main/skills/pptx) 当前包含一个范围很广的 PPTX skill，其触发规则覆盖 PPTX/POTX 的读取、创建、编辑、模板、speaker notes 等，并附带脚本资源。Anthropic 说明其文档类技能中包含实际用于 Claude 文档能力的 PPTX skill，许多 skill 使用 Apache 2.0，但具体目录仍应以该目录 LICENSE 为准。citeturn446417search2turn446417search3

**建议：不要把它直接合并进 `presentation-design`。** 应先作为 `upstream-real` 条件跑同一组 PPT 任务。当前工具库更偏“内容与视觉判断方法”，Anthropic skill 更像“完整 PPTX 操作能力”；两者可能互补，而不是互斥。

### PPTAgent：只作为复杂演示任务候选

[icip-cas/PPTAgent](https://github.com/icip-cas/PPTAgent) 当前是 MIT 的 agentic PowerPoint 框架，并且现在已经提供面向 Claude Code、Codex、OpenCode 的 skill；项目还明确保留了论文对应的固定版本，例如 PPTAgent v0.2.0。citeturn446417search7

**建议：暂不作为默认依赖。** 它适合“高预算、需要自动反思和视觉审查”的复杂 PPT 任务，正好可以在“比赛路演 / 长篇研究汇报”中作为实验 arm；对于三五页课程作业，引入完整框架会增加运行环境、模型和配置成本。

### Presenton：适合未来需要 GUI / API / 自托管时再接

[presenton/presenton](https://github.com/presenton/presenton) 是 Apache-2.0 开源演示生成系统，支持自托管、桌面端、多模型 provider、自定义模板和可编辑 PPTX 导出。citeturn446417search8

**建议：当前不引入核心仓库。** 如果未来真实需求变成“需要一个长期本地演示生成服务或 GUI”，再以 adapter 方式调用它；否则它的服务层明显超出个人三技能工具库的维护预算。

### python-pptx / PptxGenJS：作为执行后端，不要升级成路由级工具

当前 skill 已经明确写出：Python 环境可用 `python-pptx`，JS 工程可用 `PptxGenJS`，优先复用现有项目依赖。citeturn850082view4

这个设计是对的。它们不是“PPT 设计方法”，而是 artifact backend。不要再增加 `python-pptx skill`、`PptxGenJS skill` 两个入口；应放在同一能力下按运行环境选择。

### 18F、humanizer-zh、Spec Kit：继续作为参考资料，不升级为默认 runtime

18F 仓库已归档，不适合作为持续更新依赖，但它的 plain-language 内容仍可作为冻结参考。citeturn446417search5

`humanizer-zh` 当前能力已经比你冻结时复杂得多，包括随机化“瑕疵”和多语域策略；你的目标是保留个人声音，而不是模拟人为错误，因此继续只取语域思想、拒绝错误配额是合理选择。citeturn446417search6

Spec Kit 当前已经是一套完整的 spec-driven 软件工程体系。若以后需要“项目开发流程 skill”，可以单独接入；不应该把整个系统塞进 `prompt-brief`。citeturn446417search4

## 最小可行架构、任务路由与偏好分层

当前规模只需要比现状多很少的结构，不建议引入数据库、插件服务器或 MCP registry。

建议目标目录如下：

```text
AI-Toolkit/
├─ AGENTS.md
├─ README.md
├─ CHANGELOG.md
├─ toolkit.yaml
│
├─ skills/
│  ├─ author-edit/
│  │  ├─ SKILL.md
│  │  └─ references/
│  ├─ prompt-brief/
│  │  └─ SKILL.md
│  └─ presentation-design/
│     ├─ SKILL.md
│     ├─ scripts/
│     └─ references/
│
├─ policies/
│  ├─ preferences.md
│  └─ precedence.md
│
├─ adapters/
│  ├─ web.md
│  ├─ local-agent.md
│  └─ windows-powerpoint.md
│
├─ references/
│  ├─ catalog.yaml
│  └─ upstream/...
│
├─ evals/
│  ├─ README.md
│  ├─ author-edit/
│  ├─ prompt-brief/
│  ├─ presentation-design/
│  └─ routing/
│
├─ decisions/
│  └─ ADR-0001-*.md
│
├─ tools/
│  ├─ build_web.py
│  ├─ validate.py
│  └─ eval_runner.*
│
└─ generated/
   └─ AI-Toolkit-Web.md
```

### `toolkit.yaml` 只做能力索引，不做第二套 prompt

```yaml
schema_version: 1

skills:
  - id: author-edit
    entry: skills/author-edit/SKILL.md
    capabilities:
      - write.communication
      - edit.faithful
      - summarize.minutes
      - speech.script
    not_for:
      - prompt_generation
      - slide_file_manipulation
    execution:
      text_only: true
      files_required: false

  - id: presentation-design
    entry: skills/presentation-design/SKILL.md
    capabilities:
      - slides.plan
      - slides.create
      - slides.edit
      - slides.qa
    outputs:
      - pptx
      - slide-spec
    optional_backends:
      - python-pptx
      - pptxgenjs
      - powerpoint
```

AI 或程序先读这个极小索引，命中后再读对应 skill。这个模式与 Agent Skills 的 progressive disclosure 一致。citeturn900160view0turn446417search1

### 路由不应按“文件类型”机械决定

当前 `AGENTS.md` 已经有两个很好的例外：“邮件直接写邮件，不要因为需要文字就生成 prompt”，“只写演讲稿走 author-edit，不因为和 PPT 有关就走 presentation-design”。citeturn524024view3

建议正式把路由写成**交付物 + 任务阶段 + 环境能力**三层判断：

```text
1. 用户最终需要什么？
   成品文本 → author-edit
   给下一执行者的任务指令 → prompt-brief
   PPTX / slide design / slide QA → presentation-design

2. 是否存在组合？
   “先研究，再做 PPT”：
   研究不是另一个 skill 的充分理由；
   如果当前 AI 能研究，就作为 presentation-design 的输入阶段。
   只有独立能力真的需要复用时才组合。

3. 当前平台能做什么？
   无文件执行 → 交付 slide specification
   有 Python → 可生成 PPTX
   有 PowerPoint → 增加最终渲染 QA
```

PPT 内部也不应该“统一模板化”。当前 skill 已经区分课堂、研究汇报、决策/路演和活动介绍，这是正确方向。citeturn850082view4

可进一步把选择变量显式化为：

```text
audience
goal = understand | decide | persuade | reference
duration
read_mode = live | standalone
evidence_density
editability_required
template_fidelity
renderer_available
```

例如，同样是“做 PPT”：

```text
算法课 + 初学者 + 现场讲解
→ progressive reveal + stable example + boundary case

毕业答辩 + 学术委员
→ research question → method → observation → support boundary

项目决策会
→ decision → evidence → uncertainty → recommendation

发给老师独立阅读
→ 页面必须自包含，不应把关键限定藏在 speaker notes
```

### 通用能力、任务要求和个人偏好必须显式分层

建议采用以下优先级：

```text
事实 / 安全 / 用户明确约束
        ↓
任务交付契约
        ↓
技能领域规则
        ↓
已验证个人偏好
        ↓
默认风格
```

个人偏好不能反过来覆盖任务需求。例如：

```text
偏好：不要标题过多
但用户要求“论文式结构、必须有三级标题”
→ 用户任务要求优先

偏好：保留作者原话
但用户要求“压缩成 100 字正式公告”
→ 保留事实与关系，不保留所有句式

偏好：PPT 不堆装饰图标
但用户给定品牌模板要求使用固定 icon system
→ 模板规范优先
```

建议把偏好放进 `policies/preferences.md`，每项都必须带：

```yaml
id: writing.preserve_author_voice
scope:
  include: [journal, personal_statement, informal_message]
  exclude: [legal_form, fixed_template]
strength: preferred
evidence:
  - user_confirmed
  - eval: ...
exceptions: ...
```

只有经过真实使用验证的偏好才进入这个文件；临时任务要求继续留在 prompt 中，不要永久固化。

### 跨平台入口的现实边界

README 当前有一个重要且正确的判断：“网页附件、原始数据、授权的系统操作是三个独立输入，工具库只提供方法。”citeturn524024view2

应继续坚持这个边界。仓库无法保证“任意 AI 自动访问 GitHub、执行 PowerShell、安装依赖或修改文件”。因此跨平台目标应定义为：

> **同一套能力定义和规则可以被不同平台解释；实际执行能力由 adapter 声明。**

例如：

| 环境 | 能做什么 | 不应承诺什么 |
|---|---|---|
| 普通网页聊天 | 读取上传的 skill、输出文本或 slide spec | 自动访问本地仓库、运行脚本 |
| 有附件工具的网页 AI | 读取材料和模板 | 必然保真编辑所有 PPT 特性 |
| 本地 Agent | 读取仓库、运行脚本、修改文件 | 未授权目录/系统操作 |
| Windows + PowerPoint | 真实 PPT 渲染与 COM 检查 | macOS / WPS 渲染一致性 |
| 无 PowerPoint 的 Linux | python-pptx / LibreOffice 路线 | PowerPoint 专属动画和复杂母版完全保真 |

不要为这些平台维护三套 skill；只维护 adapter。

## 版本治理、自动检查与渐进实施计划

当前最大治理风险来自上传脚本。它执行 `git add -A -- .`，如果存在改动就以固定消息 `Update AI-Toolkit` 提交，然后直接 `git push -u origin main`。没有变更分类、实验结果、review gate 或 branch/PR 流程。citeturn215149view4

对于个人仓库，不需要企业级 Git Flow，但至少应停止“所有变化同名提交”。建议采用：

```text
skill(author-edit): preserve uncertainty in research notes
eval(prompt-brief): add real codebase handoff cases
ref(ppt): update anthropic pptx snapshot
fix(build): fail when web bundle is stale
docs: explain browser adapter limitations
```

每个改变 skill 行为的提交必须在 commit message 或 `CHANGELOG.md` 中回答：

```text
Problem:
Evidence:
Change:
Expected effect:
Eval:
Rollback:
```

### 自动化检查的最小集合

不需要复杂 CI，只需要一个 `tools/validate.py` 配合 GitHub Actions：

```text
[ ] 所有 SKILL.md frontmatter 合法
[ ] toolkit.yaml 的每个入口存在
[ ] AGENTS.md 引用的 skill 存在
[ ] references/catalog 的 local file hash 匹配
[ ] 上游许可证文件存在
[ ] build_web.py 生成结果与提交的 AI-Toolkit-Web.md 一致
[ ] eval JSON/YAML schema 合法
[ ] Python 脚本 syntax check
[ ] 如果 skill 改动，至少要求对应 eval 文件发生变化或显式声明 no-eval-needed
```

Agent Skills 官方规范本身就要求 `SKILL.md` 使用 YAML frontmatter，并规定 name/description 等约束，因此这部分可以直接遵循规范，而不是自行发明格式。citeturn446417search1

### 建议实施顺序

**第一阶段：建立可信基线，不改变三个 skill 的行为。**

创建 `BASELINE.md`，记录当前 `git rev-parse HEAD`、环境、三个 skill 的 SHA-256、当前已知实验和限制；增加 `CHANGELOG.md`；把 `sources.json` 和 presentation `survey.json` 的数据统一进 `references/catalog.*`；为当前三项 skill 增加 version 或独立 hash；修正文档中“两项运行时技能”的过期表述；把网页合订本标记为 generated artifact。当前仓库公开页面只有一个历史提交，因此这一阶段对未来溯源的价值最高。citeturn524024view0turn671279view2

验收标准是：能回答“当前规则从哪里来、使用什么版本、由什么实验支持”，而不需要逐文件猜测。回滚只需恢复这一提交，不改变运行行为。

**第二阶段：重构 eval 证据，而不是先重构 skill。**

将 `upstream` 重命名为 `raw-reference`；运行日志新增模型、runner、时间、Token 可用值、输入 hash；为现有 5 个文本任务建立明确 rubric；增加真实任务集和 holdout；把当前结果文档标记为 `legacy-small-sample`。现有脚本可以继续用，不要求立刻迁移 Promptfoo。OpenAI 当前也推荐先从少量能人工核对的案例建立 eval，再扩大数据集。citeturn925227search0turn925227search2

验收标准不是“工具库胜率达到 80%”，而是**任何结论都能追到 case、原输出、评分和运行配置**。

**第三阶段：做第一次真正的上游对照。**

写作不必寻找“万能 humanizer”；先把最有价值的 PPT 做真正上游实验：

```text
direct
current presentation-design
Anthropic pptx skill
PPTAgent（复杂任务子集）
```

固定同一模型、材料、工具权限和最大迭代数。测试至少覆盖算法教学、研究汇报、决策汇报、真实模板四类。Anthropic 的 PPTX skill 与 PPTAgent 当前都存在可直接实验的 skill/运行入口，因此这一次可以真正称为 `upstream-real`。citeturn446417search2turn446417search7

**第四阶段：把个人偏好从 skill 里抽出。**

不是把所有现有风格规则一次搬空，而是逐条检查：

```text
universally useful → 留在 SKILL
task-specific → 放任务 prompt / route profile
personal preference → policies/preferences.md
platform limitation → adapters/
```

只有迁移后 eval 不回退才接受修改。

**第五阶段：再决定是否引入 Promptfoo 和新工具。**

当 case 数量达到几十条、开始频繁跨模型对比或需要 CI 批跑时，再把现有 eval driver 接到 Promptfoo；Promptfoo 当前的定位和官方推荐使它适合这个阶段，但在 5–10 条测试时引入并不会自动提高评估质量。citeturn446417search9turn925227search2

### 变更决策标准

对任何新工具或改造，统一采用四类结论：

```text
KEEP
现状已够好，证据未显示替换收益。

MODIFY
失败模式明确，局部改动能修复，回归集验证通过。

ADD AS OPTIONAL BACKEND
只在特定环境或高复杂任务有优势，不应污染默认路径。

REPLACE
在代表任务上长期、重复地输给替代方案，且切换成本可接受。
```

不要出现“新项目很热门，所以加入”或“Agent 做了修改，所以修改版一定更好”这两种判断。

## 当前优先级、能力缺口与仍需用户决定的事项

如果按照影响与成本排序，当前最应该做的不是增加第四个生成 skill，而是以下顺序：

1. **P0 — 建立 Git baseline 与变更证据。** 当前公开历史只有一个 commit，自动上传脚本使用固定提交消息；如果继续在此基础上让 Agent 大规模重构，未来几乎无法回答“为什么变成这样”。citeturn524024view0turn215149view4  
2. **P0 — 统一 references provenance。** 解决 `sources.json`、presentation survey、Markdown 说明之间的不一致，并记录规则与来源/实验映射。citeturn114484view3turn114484view4turn671279view2  
3. **P0 — 修正 eval 方法。** 尤其是把 `upstream` 重新定义，锁定模型配置，增加运行日志、真实案例、holdout 和盲评。当前仓库自己的结论已经明确表示不能证明普遍优势，因此没有必要继续用现有小样本做“大优化”。citeturn671279view3  
4. **P1 — 保持 Agent Skills 兼容并建立 `toolkit.yaml` 能力索引。** 这是最低成本的跨平台统一发现层。citeturn900160view0turn446417search1  
5. **P1 — 做 PPT 真正上游对照。** 当前 PPT 已有真实 artifact QA，因此最容易扩展成高质量实验；Anthropic PPTX skill 和 PPTAgent 是合理的第一批真实上游 arm。citeturn446417search2turn446417search7  
6. **P1 — 抽离偏好与平台 adapter。** 防止未来“用户偏好”逐渐变成所有任务的硬编码限制。  
7. **P2 — 在 eval 数量上升后接入 Promptfoo。** 当前 OpenAI 已把它作为应用 eval 的迁移方向，但它是 runner，不是评价思想的替代品。citeturn925227search2turn446417search9  
8. **P2 — 再根据实际失败决定是否新增能力。** 当前最明显尚未覆盖的任务类别可能包括 PDF/Office 文档操作、代码开发工作流、数据/表格处理、研究检索等，但仓库没有真实需求日志证明这些现在必须被纳入，因此本报告不建议提前新增 skill。

有几项设计选择应当由你在开始改仓库前明确，但它们不是阻塞本次审计的缺失信息：

| 决策 | 推荐默认值 | 原因 |
|---|---|---|
| 仓库是否继续公开 | 暂时公开，但只存方法、合成 eval 和脱敏样例 | 当前结构已明确个人资料应放仓库外；保持这一边界风险较低。citeturn524024view2 |
| 真实 eval 是否进 Git | 输入可脱敏则提交；私人原文只提交 hash、rubric 和匿名化版本 | 保留可复现性同时避免隐私沉积 |
| skill 是否版本化 | 是，采用轻量 `0.x` + Git commit | 便于记录行为变化，不需正式发布系统 |
| 是否立即使用 MCP | 否 | 当前主要是方法与本地 artifact 工具，三项技能规模不足以证明需要长期服务层 |
| 是否立即迁移 Promptfoo | 否，先改善现有 eval schema | 避免把“换框架”误当作“提高实验质量” |
| 是否引入 PPTAgent/Presenton | PPTAgent 只实验；Presenton 暂缓 | 一个适合高复杂场景对照，一个当前服务成本偏高。citeturn446417search7turn446417search8 |

最终状态不应是“AI 看到 `presentation` 就固定调用某个 PPT 工具”，而应是：

```text
用户任务
   ↓
小型能力索引识别交付物、任务形态和环境
   ↓
按需加载一个或多个 skill
   ↓
skill 决定方法，不绑定唯一执行后端
   ↓
adapter 根据当前平台选择可实际执行的动作
   ↓
产生交付物
   ↓
运行任务特定 QA
   ↓
记录失败 / 人工修改 / 运行元数据
   ↓
失败进入 regression eval
   ↓
只有验证通过的改进进入 skill / preference / adapter
```

这条链路与当前仓库已有的“路由 → skill → references/evals → 网页合订本”骨架是连续的，不需要推倒重建。真正需要新增的是中间的**可追踪来源、可重复实验、偏好边界、环境适配和变更治理**。完成这些以后，AI-Toolkit 才会从“三个写得不错的 Skill”转变为你最初所描述的——**以实际需求为输入、以证据决定演进、能被多个 AI 环境复用，并且能够解释自己为什么变成今天这个样子的个人 AI 能力基础设施**。