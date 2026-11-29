# ARCHIVE_SPEC.md — 学习档案与命名规范

版本：1.1。适用于全部课程、专题和长期复习。本文是档案结构、标识和归档规则的唯一事实来源；`AGENTS.md` 负责教学与交互，`README.md` 提供使用入口。下文“必须/不得”为强制要求，“建议”为默认做法，“允许”为可选行为。旧档迁移不要求伪造缺失信息。

## 1. 数据模型

- 学习对象：课程 → 单元（章节或专题）→ 模块 → 可验收知识点。对象 ID 稳定，不随复习、标题修改或目录排序改变。
- 学习事件：一次可独立结算的归档段；同一聊天可包含多个归档段，一个归档段可覆盖同一课程的多个单元/模块。跨课程拆分归档。首次导出前可继续积累同段记录；正式导出后产生新证据时分配新段 ID，并关联上一段。归档段数不等于真实学习次数。
- 历史证据：原始对话、独立复述、认知问题记录、结算。正式归档后不覆盖；补充、纠错或补录另建归档段并引用原记录，不另计为实际学习。
- 当前视图：课程索引、教学地图、当前进度、认知问题索引。依据证据增量维护；当前状态不能替代历史证据。

## 2. ID 与命名

所有受管生成文件和目录使用小写 ASCII 字母、数字及连字符，字段间用 `--` 分隔；扩展名 `.md`。不使用空格、中文、URL 百分号编码、临时标题、`final`、`new` 等自由后缀。原始课件/教材/录音文件不强制改名。

| 对象 | 局部 ID | 完整 ID 示例 |
|---|---|---|
| 课程 | 注册一次的英文 slug（如 `coa`、`discrete-math`） | `coa` |
| 单元 | `ch01` 或稳定专题 slug（如 `graph`） | `coa--ch01` |
| 模块 | `m01` 起，至少两位数字 | `coa--ch01--m05` |
| 知识点 | `k001` 起，至少三位数字 | `coa--ch01--m05--k003` |
| 认知问题 | `q001` 起，至少三位数字 | `coa--ch01--m05--q001` |
| 会话/归档段 | `sYYYYMMDD-xxxxxx`，后缀为六位随机小写十六进制 | `coa--s20261129-a7f3c2` |

- slug 由小写字母开头，可含数字和单连字符，不含 `--`；课程注册在其 index 中，新单元及模块/知识点注册在索引或地图中。已有 ID 必须沿用；新增 ID 不重用已删除编号；拆分/合并保留旧 ID 的映射与历史指向。跨模块问题归一个主要模块，其他知识点用引用关联；无法判断时暂存，不猜测归属。
- 会话日期使用学习段开始日期（用户本地日期）；后缀由可用代码工具随机生成并检查已知冲突。示例 ID 不是实际分配。无法使用随机生成工具时，明确标记候选 ID，由本地 Agent 导入时校验并分配正式 ID；不承诺全局唯一。旧档无法确定日期时仅迁移阶段允许 `sundated-xxxxxx`，元数据注明未知；不以下载日期伪造学习日期。碰撞时本地 Agent 重新分配并维护映射，绝不静默覆盖。
- 认知问题沿用已确认的同一问题 ID；新问题依据当前索引分配。缺少索引时用临时 `candidate-xxxxxx`，归档合并时再分配正式 ID；不自行猜测历史最大编号。

### 固定文件名与位置

```text
courses/<course>/
  <course>--index.md
  units/<unit>/
    <course>--<unit>--map.md
    <course>--<unit>--state.md
    <course>--<unit>--issues.md
  sessions/<session>/
    <course>--<unit>--<module>--<session>--dialogue.md
    <course>--<unit>--<module>--<session>--recall.md
    <course>--<unit>--<module>--<session>--cognition.md
    <course>--<session>--recall.md
    <course>--<session>--settlement.md
inbox/
```

- `index/map/state/issues/dialogue/recall/cognition/settlement` 为固定类型，不增加同义名称。会话级 recall 是整体独立复述，与模块级 recall 作用不同；未实际发生不生成伪记录。每个归档段的同一模块同一类型至多一份，内部按实际顺序记录多轮活动；无法按模块分割的原始记录允许使用 `<course>--<session>--dialogue.md`，模块记录引用其原文位置，不重复抄录。
- ZIP 名 `<course>--<session>--archive.zip`；初建教学地图可单独下载。压缩包只含该段历史证据和必要新增/变更地图候选，不重复输出旧历史。已归档的原始资料不复制进 ZIP。新增课程索引、初始地图及初始视图可随首次归档包导出；已有 state/issues 不在包中以全量新文件覆盖。ZIP 内路径与正式目录一致；不明归属留在 inbox。
- 已归档的同一文件名、相同内容视作重复导入；同名不同内容进入冲突待核验，不覆盖。补录与原归档段通过 `amends` 关联；续学通过 `continues` 关联。

## 3. Markdown 元数据

生成档案使用 YAML frontmatter；字段值与文件名一致。例（仅示意）：

```yaml
---
schema_version: 1
id: coa--ch01--m05--s20261129-a7f3c2--cognition
type: cognition
course_id: coa
unit_id: ch01
module_id: m05
session_id: s20261129-a7f3c2
created_at: '2026-11-29'
map_revision: 1
title: 计算机组成原理第一章模块五认知问题
---
```

- `schema_version/id/type/course_id/title` 必填；按文件作用域添加 `unit_id/module_id/session_id`；历史记录必填 `created_at`（未知为 null）；引用具体地图目标时注明地图版本（`map_revision`）；跨单元结算使用正文逐单元列出地图版本，旧档无法确定时为 null，不虚构。
- `map` 另记 `revision`（正整数）；`state/issues` 另记 `updated_at`（最后有效合并日期）与 `map_revision`。`settlement` 另记 `kind: learning | amendment`、`mode: initial | continuation | targeted-review | comprehensive-review | mixed`（补录可为 null）、`scope`（完整对象 ID 列表）、`continues`、`amends`（适用才填写）、`status: partial | complete`。模式描述目标，不是文件身份。`status` 表示本归档段是否完成计划活动，而非整章掌握程度。补录不新增学习行为；历史段日期和实际作答日期分别保存，不能用导出日期代替。
- `dialogue` 标注 `completeness: verbatim | excerpt | reconstructed | unknown`；只有可核实逐字源才用 verbatim。区分学习者原话、AI 表述、重建和缺失。禁止把摘要标为原始对话。
- 文内证据引用使用完整文件 ID + 消息/小节定位（例如 `#d014`），本地可附相对链接；移动文件时保留 ID 与原定位映射。原始课件引用保留版本、页码、时间戳等。

## 4. 各文件职责

| 类型 | 内容 |
|---|---|
| index | 课程中文名及别名、稳定 ID、单元清单、必要跨单元依赖、原始资料位置 |
| map | 原课程覆盖范围、来源、模块卡、可独立验收知识点 ID、先修依赖、必学/选学/待确认；地图不存个人学习状态 |
| state | 每个知识点当前覆盖状态、最近有效验收结果及日期、证据引用、待复验标记；模块概览与下一入口由这些信息汇总 |
| issues | 每个认知问题的稳定 ID、关联知识点、简明问题和当前状态、首次/最近证据；历史原话在 cognition 中 |
| dialogue | 可核实的真实对话或明确标注的不完整记录 |
| recall | 学习者独立复述原话、是否有提示、AI 校准（分区） |
| cognition | 本段新增或复验问题：原话、类型、纠正、复验结果、证据；学习者感悟单独保留，不自动记作问题或掌握证据 |
| settlement | 实际学习范围、范围内结果、状态增量、问题增量、尚未覆盖/未验收项、下一入口；不重复完整教学内容 |

地图初次生成 revision=1；实质改变范围、目标或映射时递增，保留旧 ID 和历史版本引用（Git 历史或独立旧版快照 `<course>--<unit>--map--v001.md`，不可覆盖；该快照是固定命名的唯一版本后缀例外，`type: map`、`revision: 1`、`id` 与完整文件名主干一致）；微小排版不改变目标版本。新地图不得抹掉既有验收证据。

## 5. 学习状态与复习

覆盖与掌握分开记录，不能由是否出现在复述中直接推断。知识点为最小状态粒度，模块为默认教学组织单位；不把每句课件拆成对象。

- 范围：required / optional / unconfirmed；是否已讲授：not-taught / taught / unknown；本轮处理：covered / skipped / deferred / not-in-scope。跳过须记录原因（既有独立证据、主动后置、非目标等），不自动升级掌握程度。
- 验收：untested / failed / prompted / independent；保留最新有效证据、日期及历史引用；复验标记 due / not-due / unknown。提示后正确不算独立通过；新的真实独立失败可降低当前状态，不抹去过去通过记录。无新证据的跳过不得降级。自述理解不等于独立验收。
- 问题状态：open / awaiting-retest / resolved。只有独立复验满足目标才 resolved；复发重新 open，沿用 ID。教学遗漏不记作学习者错误。
- 首次学习：按地图覆盖范围教学和验收；续学：恢复状态，优先缺口；模块复习：按所选模块查知识点与旧问题，先测后讲；专项复习：按问题 ID 或知识点 ID 选择；全面复习：所有目标模块均纳入范围，先检验覆盖，再按结果分配讲解时间。通过的部分可简测或有理由跳过，必学缺口不可静默遗漏。
- 同一知识点多次学习：不新增对象、不复制教学地图；新增历史证据并更新视图。跨模块专题使用 scope 引用多个已有 ID，只有地图确有新增目标才注册新对象。

### 状态及结算最小结构

状态表每个知识点一行；模块概览由其汇总。以下为字段示例（ID 在当前单元内可用局部形式，跨单元引用必须使用完整 ID）：

| 知识点 | 范围 | 讲授 | 最近有效验收 | 验收日期 | 复验 | 证据 |
|---|---|---|---|---|---|---|
| m05--k003 | required | taught | independent | 2026-11-29 | due | 完整文件 ID + 定位 |
| m05--k004 | required | not-taught | untested | — | unknown | — |

问题索引最少记录：问题 ID、关联知识点、类型、状态、首次证据、最近证据、待处理事项。

每次结算必须给出实际范围及逐知识点增量（只列本轮处理项），至少含：对象 ID、本轮处理、讲授变化、验收结果、实际证据日期及引用、复验标记、跳过/后置理由。问题增量至少含问题 ID（或候选 ID）、状态变化、证据。无新证据填“无变化”，不得把未作答写成 failed。无新独立验收的提示性补讲不覆盖既有独立通过记录，但可标记待复验。无法判定的冲突保留双方证据并标记待核验。

例：首次补讲 k004 后独立未验收，更新 taught/untested；k003 因既有证据跳过，状态不变；后续 k003 独立失败则更新 failed 并重新标记关联问题。历史记录均保留。

## 6. 输出与导入契约

1. 开始前读取 AGENTS.md、本文、课程索引、相关单元地图/状态/问题索引；必要时读取近期尚未合并的 settlement 和原始证据。缺少材料时明确未知，不假定状态。
2. GPT 在开始时确定 course/unit/session ID，进入模块时确认 module ID；每次导出先检查文件名与元数据，确保内容与类型一致。实际发生的模块证据按类型输出；中途结束也必须有 settlement，未发生的独立复述不生成。每个文件都可脱离 ZIP 独立识别。
3. GPT 网页端只生成可下载文件或 ZIP，不直接修改仓库。结算输出增量而不是覆盖全局 state/issues。初始视图由地图初始化，之后由经用户授权的本地 Agent 根据历史证据合并；未合并时下次学习加载旧视图加待处理结算即可。
4. 导入按内容与 ID 核验归属、去重、合并、校验引用，更新当前视图；按实际学习事件的时间和证据顺序判断状态，而非文件修改时间。冲突、旧 ID 对应、历史不完整需明确记录。重复导入不得产生重复学习事件。迁移保留源文件或备份及旧路径/ID→新 ID 映射。无法识别归属、时间或原始来源时列入待核验清单，不按文件名机械分配。不经用户授权不得迁移、删除、提交或推送。
5. 验收：文件名符合固定类型和作用域；元数据一致；ID 无冲突；所有可解析引用有效；状态不超出证据；遗漏、冲突、未分类项可追踪；无静默覆盖或虚构内容。

## 7. 参考设计

- Anki：[历史记录](https://github.com/ankitects/anki-manual/blob/main/src/stats.md)、[筛选复习](https://github.com/ankitects/anki-manual/blob/main/src/filtered-decks.md)（学习对象与复习行为分离，按范围筛选）
- Obsidian Properties：<https://github.com/obsidianmd/obsidian-help>（Markdown 结构化元数据）
- Event Sourcing：<https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing>（追加历史与当前视图分离）
- [Sentry AGENTS.md 编写规范](https://github.com/getsentry/skills/blob/main/skills/agents-md/SKILL.md)（精简指令与职责分离）
- [OpenAI Cookbook 工作流](https://github.com/openai/openai-cookbook/blob/main/examples/codex/iterating-development-workflows-with-codex.md)（持久指令和按需上下文）
- [GitHub Spec Kit](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md) 与 [RFC 2119](https://www.rfc-editor.org/info/rfc2119/)（明确约束、可检查要求与增量修订）

以上为借鉴设计原则，并非引入相关软件或要求实现完整事件溯源框架。
