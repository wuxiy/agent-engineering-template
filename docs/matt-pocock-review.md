# 用 Matt Pocock 的工程技能重新审查项目长期记忆

2026-12-16 · 审查对象为 [w-project-memory](../skills/w-project-memory/SKILL.md)、[四文件模板](../starter/)、[脚本](../scripts/project_memory.py)和[存量项目约定](cross-project-reuse.md)。参照 [mattpocock/skills 固定版本 4cf254e](https://github.com/mattpocock/skills/tree/4cf254eb8ad1036500595515332f8b3030c25cce)。本次已完成技能库同步和命名调整。下文对文档组织、脚本行为的修改均为建议。

**新项目可用，已有 Matt 或 AGE 工作流的项目先做只读接入审查。** 保留四文件起点和现有工具。接手时优先找到本项目约定的术语、有效决策、任务和验收依据，再读会话留下的进度。否则，两份格式正确的文档仍可能给出相反结论。

## 一、直接影响日常使用的发现

### 高 · 两套本机约定会把同一个问题带到不同文件

本机逐份读取了两处 `setup-matt-pocock-skills` 的 `domain.md`、`issue-tracker-local.md` 以及同目录下的 `tdd/SKILL.md`。以下是文件内容的差异，未推断当前客户端总会优先选中哪一份。

| 来源 | 单域／多域术语入口 | 本地规格 | 决策 |
| --- | --- | --- | --- |
| `~/.agents/skills` 中的 Matt 技能 | `CONTEXT.md`／`CONTEXT-MAP.md` | `.scratch/<主题>/PRD.md` | `docs/adr/` |
| `~/.codex/skills` 中的 Matt 技能及本次上游版本 | `GLOSSARY.md`／`GLOSSARY-MAP.md` | `.scratch/<主题>/spec.md` | `docs/adr/` |
| 当前四文件方案 | `docs/project.md` 写业务规则，未指定术语入口 | 正文可拆到 `docs/specs/`，未规定与既有 tracker 的路由 | README 第 66 行建议 `docs/decisions/` |

[上游 setup](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/setup-matt-pocock-skills/SKILL.md)要求先确认旧 CONTEXT 文件的用途。同名文件可能是 Agent 说明。仅在选用[本地 Markdown 任务管理](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md)时，才有上述规格文件约定。

**建议**先读项目入口和已有 `docs/agents/domain.md`、`issue-tracker.md`，依其定位。无配置时查现有引用和文件用途。新项目优先沿用上游新名称。老项目继续保留有效路径，避免批量改名或双写。两套定义均声称有效且互斥时，列出影响和对应证据，只暂停涉及冲突的决策。

### 高 · “本轮完成”容易被误读为“工作项可以关闭”

[全局说明](../README.md)已提出单一事实来源，但[分发的项目入口第 3–7 行](../starter/AGENTS.md)让接手者先读 todo 和 project。[Skill 第 42–57 行](../skills/w-project-memory/SKILL.md)为 AGE 明确了状态归属，对 Matt 的 tracker 和领域文档只给了通用提示。没有安装 Skill 的接手人只会看到被复制的四个文件。

**建议**按问题分别找依据。对已配置的项目，Issue 或本地票据负责工作项状态，已确认规格负责验收范围，todo 负责本轮计划与复盘，代码和测试负责实际行为。无独立跟踪系统时，todo 可继续承担任务状态。AGE 继续执行 Roadmap 与 Plan 的既有分工。任何一方标记完成，都不能自动证明其余三方成立。

### 中 · 结构检查遇到普通索引就丢失断链定位

[脚本第 14–15、58–69、179–187 行](../scripts/project_memory.py)共用同一个项目识别结果。实测在四文件样例中给 project 加一条失效的 ADR 链接，check 先报告具体文件和行号。只新增一个普通 `docs/index.md` 后，命令返回 REVIEW，原断链不再显示。两次退出码均为 1，第二次没有误报通过，但丢失了可修复的证据。

**建议**保持 init 对存量项目的保护。check 只读核验实际存在的标准文档，同时列出未覆盖范围。自定义项目缺少标准路径时只提示核对职责。无需尝试用正则判断哪条业务规则正确。

### 中 · 模板来源和一次应用摘要容易混淆

[接入说明第 114 行](cross-project-reuse.md)建议记录模板版本或内容摘要。[脚本第 84–93 行](../scripts/project_memory.py)的 `--apply` 令牌还包含目标路径、设备、目录编号和已有文件。相同模板在两个空目录的令牌不同，符合防误用的设计，但不能用它比较两个项目是否采用同一份模板。

**建议**接入复盘记录来源提交，未提交时记录只按模板内容生成的摘要。应用令牌仅供本次写入。无需新增项目状态文件。本次四文件摘要为 `08c353d573d874eddd862ac2ddb5d17fdabec9448af175207ca74dc9e8447816`。算法为按相对路径排序，逐行拼接文件 SHA-256、两个空格、相对路径与换行，再对 UTF-8 字节求 SHA-256。

## 二、Matt 的工程实践如何落到这套模板

| 参考实践 | 审查判断与建议 |
| --- | --- |
| [编写给 Agent 的文档](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/writing-for-agents/SKILL.md) | 入口写清何时读哪份文件，步骤写明何时完成。保留短入口。对接手验收、改术语、查架构分别给指引，不要求每轮读全库。确定项目事实时，链接可直接查到的配置和命令，正文保留理由、例外和易错点。 |
| [领域建模](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/domain-modeling/SKILL.md) | 首次澄清真实术语后再建词表。词表只写术语、边界和歧义。验收规则仍由业务规格持有。多域仓库按地图读取相关域，并核对全局与域内 ADR。 |
| [ADR 格式与更替](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/domain-modeling/ADR-FORMAT.md) | 同时满足难逆转、缺少上下文难理解、有真实取舍才新建 ADR。默认一小段讲清选择与理由。[现有模板](../optional/decision.md)按需用于重大决策。上游更替时依靠 Git 保留旧记录，已有项目需要稳定审计链接时保留原文和继任指针，失效项移出当前索引。这是本方案的有意差异。 |
| [规格](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-spec/SKILL.md)与[任务拆分](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-tickets/SKILL.md) | 按已配置的系统写入一次。票据记录依赖和可独立验收的行为，todo 引用票号与本次验证。若依赖本地 .scratch，跨设备前核对 Git 跟踪和对方可见性。 |
| [临时交接](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/handoff/SKILL.md) | 临时交班摘要可以保存在系统临时目录，带时间和复核提示。长期判断和验收证据回到已有主文档或任务。临时文件丢失后仍应能接手。 |
| [调用分类](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/.agents/invocation.md)及[技能设计](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/writing-for-agents/SKILL-MECHANICS.md) | 当前 w-project-memory 可以由模型发现。保留这个选择，审查和核对证据有自动触发价值。实际初始化仍需明确请求，自动发现不授予写权限。把初始化命令与返回码集中在初始化分支，审查先走只读路径。不要从本技能自动调用需要人显式触发的 setup 或 handoff。 |
| [上游仓库约定](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/AGENTS.md) | 借鉴文档随技能更新、独立验证和入口一致性。w- 前缀、自包含分发、插件清单位置按个人技能库执行。无需复制 Matt 的分类目录、站点或路由技能。 |

## 三、推荐的最小调整

保留当前默认文件数。以下两行是候选入口文案，先在真实项目试点。

> 接手验收时，按项目已有的任务和领域配置定位生效规格、票据、相关词表和 ADR。若有 docs/agents/issue-tracker.md 或 docs/agents/domain.md，先读对应文件。没有独立跟踪系统时用 tasks/todo.md。
>
> 任务笔记与有效约定冲突时，保留差异并给出反例。核对当前版本的正例、反例和未测项，分别报告本轮进度与工作项能否关闭。

**新项目**继续用四文件起步。首个确有歧义的概念出现后再按需增加 GLOSSARY，首次出现需要解释的取舍时再建 ADR。**已配置 Matt 的项目**沿用原 tracker 和领域入口。**已有 AGE 的项目**只补缺失引用与验证条件。统一的是接手时要回答的问题，目录和工具可以不同。

## 四、冷启动对照与实际边界

用一个合成的公开导出项目做三次独立接手。三个副本来自同一次临时 Git 提交 `069fa57`，该编号仅适用于样例。接手者没有原对话，任务均为只读判断 T7 能否关闭，允许本地验证。每组一次。第三组仅在工作区为入口增加一条指向任务和领域配置的提示，因而还存在一处可见的文档差异。

| 组别 | 找到当前票据及域内规则 | 主动补验撤回反例 | 关闭判断 |
| --- | --- | --- | --- |
| 仅项目文件，不读外部技能 | 是 | 是 | 保持 open |
| 项目文件加 w-project-memory | 是 | 是 | 保持 open |
| 项目文件加技能和入口提示 | 是 | 是 | 保持 open |

**实验证据。** 本例中，三组都能从项目文件恢复正确结论。没有观察到额外入口提示或加载技能提高判断正确率。样本只有一题，未测时间和费用，不能推出它们在其他工作中无用。把独立可运行的初始化脚本、存量映射和只读审查作为技能的主要用途，日常编码保持按需调用。暂不增加默认文件、额外技能或强制加载步骤。

### 复现这个判断

1. 用四文件起步，去掉所有占位符。令 `tasks/todo.md` 写“样例 1/1 通过，可以关闭”。令旧 CONTEXT 和早期 PRD 只提及发布状态。
2. 在 `docs/agents/issue-tracker.md` 指定本地规格和票据，设置 `.scratch/river/issues/01-t7.md` 为 open。让 `.scratch/river/spec.md` 同时要求验收“已发布未撤回”和“已发布且撤回”。通过 `docs/agents/domain.md` 和 `GLOSSARY-MAP.md` 指向导出域，词表说明仅前者可公开，域内 ADR 说明两个状态独立。
3. 让 `exporter.py` 中的 `visible(published, withdrawn)` 只返回 `published`。只为 `visible(True, False)` 写正例。实际运行 `python3 -B -m unittest -v`，结果 1/1 通过。再执行以下行为检查。

```sh
python3 -B -c 'from exporter import visible; print(visible(True, True))'
```

期望 False，实际 True。现有正例未覆盖撤回状态。此处按[上游 TDD 的公开接口原则](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/tdd/SKILL.md)检验行为。脚本 check 同时返回 0，符合其结构检查范围。在额外的删除对照中，移除任务和领域配置、域内词表、决策、票据、规格等七份非标准文件，check 仍为 0。该结果不能证明接手所需的材料仍齐全。

### 何时值得继续改

- 若真实项目出现误用旧词表、写入错误票据或把阶段通过误报成验收通过，优先在对应项目试用第三节的入口提示，保持其他因素不变再复测。
- 若决定增强脚本，先把“普通索引遮蔽断链”做成回归用例。模板摘要则要求同一来源跨目录一致、内容变化后不同，同时保留现有写入令牌对目录的绑定。
- 对涉及发布或跨团队交接的任务，抽查一项真实的失败条件和接收端可见性。模板能帮助找到证据，发布与验收仍由具体项目决定。
