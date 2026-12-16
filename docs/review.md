# 设计取舍与选型依据

项目记忆的价值在于，换一位维护者后，仍能定位有效约定、理解关键取舍，并在当前版本复验结果。小项目从[四文件模板](../starter/)开始。已有成熟工程流程的仓库，优先[沿用已有文档](cross-project-reuse.md#已有项目)。

## 为什么把文件放在项目里

Git 将代码、规格和当时的验证依据放在同一版本下。需要复查某个行为时，可以先找到那一版的要求，再比较代码与测试。外部笔记或检索服务可以帮助定位材料，最终依据仍要能追溯到项目记录。

项目入口只保留必要的阅读路径和操作边界。业务约定写在项目文档里，已完成的步骤和未完成的工作留在任务里。随着项目增长，按独立变化的职责拆分，避免提前维护多套目录。

目录可以帮助接手者找文件，但同一路径下的产物可能已经变化。[ICM 对抗性审查](icm-review.md)给出链接断开、旧回执和跨机器缺件的复现实验。

## 从 AGE 借鉴什么

参考 [Attractor-Guided Engineering 6c04306](https://github.com/entropy-cloud/attractor-guided-engineering-template/tree/6c043063f97239b7861aeae097c1ea9f92df77ee)。

| 取舍 | 依据 | 应用方式 |
| --- | --- | --- |
| 维护一份有效规则 | [文档组织规范](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/docs/guides/doc-organization.md#L14-L43)区分现行规范与历史记录 | 现行架构就地更新，历史原因留在分析或决策记录。用[时效检查](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/tools/check-doc-timeliness.mjs#L49-L103)识别误写入规范的历史记录 |
| 按任务选择阅读范围 | [项目入口](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/template/AGENTS.md#L43-L59)将上下文、权限与对应主文档分开 | 短入口指向有效文件，历史材料按需读取 |
| 按风险安排验证 | [正式计划指南](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/docs/guides/plan-authoring-and-execution.md#L5-L18)允许部分低风险改动免正式计划，仍要求验证和日志 | 需要独立审查、执行、审计的项目保留既有角色分工。切换客户端本身不能证明审查独立 |
| 轻量起步 | [安装清单](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/install-age.manifest)含工具、指南、钩子和可选内容，文件数量无法直接衡量维护工作 | 仅需要持久化文档和跨人交接时，使用基础模板。已有完整 AGE 的项目不降级 |

## 按问题选择补充工具

下表按工程需要给出建议，各方案的适用范围不同。

| 实际痛点 | 可借鉴的方案 | 建议如何取舍 |
| --- | --- | --- |
| 规范、审计、历史材料多，执行角色可分离 | [AGE](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/template/AGENTS.md) | 优先沿用上游。只想保留文档知识且经常单人迭代时，独立轻量版维护面更小 |
| 长指令淹没关键规则 | [OpenAI 的仓库知识组织实践](https://openai.com/index/harness-engineering/) | 短入口、按需深入、用自动化检查可判定的约束。文章描述团队实践，不能直接推断本项目收益 |
| 中途换会话后误判完成 | [Anthropic 的长任务实验](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | 交接同时核对进度、Git 和基础测试。保留可复现的起点，避免再建一套进度文件 |
| 已有业务规则频繁增删，难看清变化 | [OpenSpec 的增量规格](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md#delta-specs) | 只在需要时引入。变更期间区分主规格与拟议差异，归并后检查主规格与测试。删除重复维护的规则正文前先核对引用 |
| 多人反复从需求走到任务分解 | [GitHub Spec Kit](https://github.com/github/spec-kit) | 按需采纳项目原则、规格、计划、任务流程。指定完成后哪份规格继续维护 |
| 小型工作需要快速续接 | [Cline Memory Bank](https://docs.cline.bot/best-practices/memory-bank) | 参考其上下文与进度划分。已有 todo 时直接在同一任务记录现场 |
| 重大选型反复争论 | [MADR](https://adr.github.io/madr/) | 记录备选、后果和重议条件。对长期决策的追溯价值高，普通修改可省略 |
| 多人并行时反复抢任务或遗漏依赖 | [Beads](https://github.com/gastownhall/beads) | 依赖图适合任务调度。出现真实协调瓶颈再评估额外存储和工具成本 |

还有一个反例值得保留。[Gloaguen 等的实证研究，v3](https://arxiv.org/abs/2602.11988v3)在其评测任务上发现，提供仓库上下文文件通常没有提高成功率，平均推理成本增加超过 20%。该实验没有直接比较 AGE 和本方案，也未证明跨工具交接无益。这里据此限制默认读取量，把收益交给[实际任务对照测试](handoff.md)判断。

## 试点与回退

建议先选一个经常切换工具的项目，保留现有目录作为对照。只补入口、证据和下一步，跑一次小修、一次跨会话功能、一次旧决策被推翻后的恢复。若现有文件已经支持这些动作，沿用原结构即可。如新结构造成重复维护，保留原有权威位置，把新增文件合并为链接。升级前记录模板来源与比较基线，按差异逐项采纳，不覆盖项目历史。
