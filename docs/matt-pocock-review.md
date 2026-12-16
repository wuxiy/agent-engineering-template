# 与 Matt Pocock 工程技能协作

依据 [mattpocock/skills 4cf254e](https://github.com/mattpocock/skills/tree/4cf254eb8ad1036500595515332f8b3030c25cce)。项目已有的配置和有效约定决定接手顺序。具体路径由维护者与 Agent 核对。[脚本](../scripts/project_memory.py)的 `check` 只检查默认文件。已有行内链接的自定义文档可用 [walk](cross-project-reuse.md#按交接路线复核) 指定路线。

## 先确认项目使用的约定

1. 读项目入口，查找 `docs/agents/domain.md` 与 `docs/agents/issue-tracker.md`。领域配置决定术语和决策从哪里读，任务配置决定去哪里查规格、任务状态与依赖。
2. 若没有配置，查已有文件的内容和引用，再判断其职责。保留有效路径，避免为了对齐命名创建两份会同时更新的文档。
3. 核对本轮涉及的术语、已生效的决策和正式验收条件。若依据冲突，指出差异与影响，先处理不受冲突影响的部分。

| 需要查找 | 参考版本中的约定 | 兼容处理 |
| --- | --- | --- |
| 领域词表 | 根目录 `GLOSSARY.md`，多域项目从 `GLOSSARY-MAP.md` 进入 | 旧项目可能用 `CONTEXT.md` 或 `CONTEXT-MAP.md`。先确认其确实承载领域术语 |
| 决策 | `docs/adr/`，必要时补查 `src/<域>/docs/adr/` | 已使用 `docs/decisions/` 或其他位置时，保留原路径并明确入口 |
| 规格 | 本地任务模式下的 `.scratch/<主题>/spec.md` | 旧项目可能使用 `PRD.md`。若已使用外部任务系统，以配置指向的有效规格为准 |
| 工作项 | 本地模式下每个任务一份 `.scratch/<主题>/issues/<编号>-<主题>.md` | 票据维护正式状态，todo 记录计划、证据和复盘。无独立任务系统时由 todo 承担任务状态 |

参见上游的[项目配置](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/setup-matt-pocock-skills/SKILL.md)、[领域文档](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/setup-matt-pocock-skills/domain.md)与[本地任务管理](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md)。若项目采用 AGE，继续按[原有职责](cross-project-reuse.md#已有-age-项目)执行。

## 哪些实践适合复用

| 参考实践 | 审查判断与建议 |
| --- | --- |
| [编写给 Agent 的文档](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/writing-for-agents/SKILL.md) | 入口写清何时读哪份文件，步骤写明何时完成。保留短入口。对接手验收、改术语、查架构分别给指引，不要求每轮读全库。确定项目事实时，链接可直接查到的配置和命令，正文保留理由、例外和易错点。 |
| [领域建模](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/domain-modeling/SKILL.md) | 首次澄清真实术语后再建词表。词表只写术语、边界和歧义。验收规则仍由业务规格持有。多域仓库按地图读取相关域，并核对全局与域内 ADR。 |
| [ADR 格式与更替](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/domain-modeling/ADR-FORMAT.md) | 同时满足难逆转、缺少上下文难理解、有真实取舍才新建 ADR。默认用一段话讲清选择与理由。[决策模板](../optional/decision.md)按需用于重大决策。上游更替时依靠 Git 保留旧记录，已有项目需要稳定审计链接时保留原文和继任指针，失效项移出当前索引。这是本方案的有意差异。 |
| [规格](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-spec/SKILL.md)与[任务拆分](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-tickets/SKILL.md) | 按已配置的系统写入一次。票据记录依赖和可独立验收的行为，todo 引用票号与本次验证。若依赖本地 .scratch，跨设备前核对 Git 跟踪和对方可见性。 |
| [临时交接](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/handoff/SKILL.md) | 临时交班摘要可以保存在系统临时目录，带时间和复核提示。长期判断和验收证据回到已有主文档或任务。临时文件丢失后仍应能接手。 |
| [调用分类](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/.agents/invocation.md)及[技能设计](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/writing-for-agents/SKILL-MECHANICS.md) | 当前 w-project-memory 可以由模型发现。保留这个选择，审查和核对证据有自动触发价值。实际初始化仍需明确请求，自动发现不授予写权限。把初始化命令与返回码集中在初始化分支，审查先走只读路径。不要从本技能自动调用需要人显式触发的 setup 或 handoff。 |
| [上游仓库约定](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/AGENTS.md) | 借鉴文档随技能更新、独立验证和入口一致性。w- 前缀、自包含分发、插件清单位置按个人技能库执行。无需复制 Matt 的分类目录、站点或路由技能。 |

## 反例测试

下面的合成项目用于检查一个常见误判。任务笔记写着正例通过，票据却仍有一个未验证条件。

| 证据来源 | 样例内容 |
| --- | --- |
| 正式规格与票据 | 导出功能要覆盖已发布未撤回、已发布又撤回两种状态。第二种尚未验收 |
| 导出域的词表与决策 | “可公开”要求已发布且未撤回。撤回与发布是独立状态 |
| 早期原型 | 只判断记录是否已发布 |
| 现有正例 | 已发布且未撤回，期望可见 |

在空的练习目录创建 `exporter.py`，模拟只判断发布状态的实现。

```python
def visible(published, withdrawn):
    return published
```

按[上游 TDD 的公开接口原则](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/tdd/SKILL.md)补验反例。

```sh
python3 -B -c 'from exporter import visible; print(visible(True, False), visible(True, True))'
```

正确输出应为 `True False`，样例输出为 `True True`。任务应保持未完成。即使四份文档结构检查通过，仍需核对票据、规格与测试覆盖范围。

在该合成项目上，三个独立接手者分别只用仓库文件、增加 w-project-memory、再增加一条指向领域和任务配置的入口提示。三组都定位了撤回反例并拒绝关闭。每组仅一次，额外提示未带来可观察的正确率提升。保留按需调用方式，在真实项目反复出现误读时再评估增加常驻指引。
