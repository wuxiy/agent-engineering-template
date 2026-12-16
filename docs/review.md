# 审查结论 · 如何选择项目记忆方案

审查日期为 2026-12-16。对象是原会话中 Codex 与 Zcode 的交接方式和“AGE Lite+”提案。原答复在第 11 节冷启动测试开头达到读取上限，下文的测试设计与结论由本次独立给出。上游取样固定在 [AGE 6c04306](https://github.com/entropy-cloud/attractor-guided-engineering-template/tree/6c043063f97239b7861aeae097c1ea9f92df77ee)。

**建议保留 AGE 的文档归属规则。存量项目继续用原流程，新项目先用[四文件版](../starter/)。** 选择标准是换人或换 Agent 后，能否在没有旧会话的条件下，找到有效规则、识别过期结论并重现验收结果。以这个标准衡量，工程治理、规格管理和会话恢复各有合适的工具，无法根据目录完整度推出某个模板全面领先。

## 对原会话的逐项裁定

| 原建议或判断 | 审查结果 | 对长期使用的影响 |
| --- | --- | --- |
| Git 管项目知识，外部记忆辅助检索 | 保留。把权威范围细化到具体问题 | 需求依据回答预期行为，代码与测试说明某版本表现，发布记录回答环境状态。每项各有依据 |
| 默认 79 个、全量 90 个文件 | 数量可复核。[安装清单](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/install-age.manifest)去掉注释和空行后共 90 项，去除 9 个技术栈可选项和 2 个 pi-only 项后为 79 项 | 包含工具、指南、Hook。不能用清单数量推算每次读取量、维护工时或实际写入数 |
| 小改也会被完整 Plan 流程拖累 | 修正。[正式计划规则](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/docs/guides/plan-authoring-and-execution.md#L5-L18)已允许低风险文案、样式和部分修复免正式计划，仍需验证和日志 | 选用完整 AGE 前，重点确认能否执行正式 Plan 要求的独立审查、执行和闭环审计。两个工具轮换本身不能证明角色独立 |
| 从 AGENTS 直接经 index 找文档 | 补全。[消费者入口](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/template/AGENTS.md#L43-L59)先要求项目上下文和自主权限，再查任务相关文档 | 已装 AGE 的项目按本地版本读取。四文件版将最小权限边界放在入口，不默认加载历史 |
| 决策记录放在 architecture/decisions | 需调整。[上游规范](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/docs/guides/doc-organization.md#L14-L43)要求架构目录保持现行语态，历史叙述与部分日期写法可能触发[时效检查](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/tools/check-doc-timeliness.mjs#L49-L103) | 新项目将历史决策放在独立目录。旧项目先查已有分析和决策文档，保留路径与引用 |
| 通用 handoff、Roadmap、Plan 各记进度 | 采用原会话后段的简化建议，撤掉独立进度副本 | 轻量项目以任务文件交接。完整 AGE 保留工作项与 Plan 各自的状态位置，由指定步骤关闭 |
| Lite、Standard、Enterprise 三套模板 | 暂缓。项目规模、生命周期与单次变更风险可以不同 | 一份基础骨架按触发条件拆分。小工具若涉及不可逆迁移也要写恢复方案和验证依据 |
| 用脚本、CI、定期整理提升质量 | 部分采用 | 优先添加能复现已知错误的测试。链接有效、格式正确、声明已审查均不能证明实际行为或审查人身份 |

## 哪些方案在特定问题上更好

下表判断来自一手资料和本次使用场景，未做多产品跑分。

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
