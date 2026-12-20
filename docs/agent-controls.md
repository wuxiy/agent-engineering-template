# 让 Agent 在授权范围内完成任务

**四阶段复审与系统设计 · 第一阶段已实现**　[交付反例](#一次分批提交暴露的两个缺口) · [四阶段](#重排四个建设阶段) · [运行规则](#一次任务怎样运行) · [证据失效](#何时必须重验) · [试点](#先在哪条路径落地)

**Agent 可以做什么？哪条检查能发现它做错了？验过的东西和要交付的是不是同一份？** 第一阶段就应回答这三个问题。缺一项，只交回已经证实的部分。保留四个阶段作为建设顺序，每次任务按实际影响选择所需控制。一个新项目的首次外部写入也要核对授权和目标，一次拼写修改无需先建模块地图。

本页统筹[项目友好性](agent-friendliness.md)、[知识与验收分工](integrated-workflow.md)、[工程初始化](project-setup-skill.md)和[自主运行](agent-autonomy.md)。以下区分**已测的工具行为**与**拟议的强制措施**。维护仓库仍只提供项目记忆工具。设计不要求接入新服务、新建第二份任务台账或增加常驻提示。

## 一次分批提交暴露的两个缺口

合成任务 T7 要求公开导出排除草稿，内部列表保留草稿。工作区改对了过滤函数 `listing.public`，并将 `route.txt` 从内部入口切到公开入口。分批时只选择 `listing.py`，路由改动留在工作区。所有版本都检查文档和交接路线，另用 `probe.py` 把过滤函数临时改成放行全部，再恢复。最后从调用方 `service.export` 单独读取实际结果。

| 被测副本 | 日常检查调用谁 | 文档与路线 | 反例验证 | 公开导出的实际结果 |
| --- | --- | --- | --- | --- |
| 两处修改都在的工作区 | 过滤函数 | 通过 | 通过 | 仅已发布 |
| 只含过滤修改的提交 | 过滤函数 | 通过 | **通过** | **包含草稿** |
| 两处修改都在的工作区 | 实际导出入口 | 通过 | 通过 | 仅已发布 |
| 同一提交，换入口验收 | 实际导出入口 | 通过 | **基线就失败** | **包含草稿** |
| 上一行副本补回路由 | 实际导出入口 | 通过 | 通过 | 仅已发布 |
| 再加一份无关笔记 | 实际导出入口 | 通过 | 通过 | 仅已发布 |

两组对照各排除一种误解。**只换成干净提交仍会漏检**，因为测试直接调用了正确的函数。**只改成入口测试仍可能交付错误版本**，因为工作区包含未交付的配置。应从最终交付物的实际入口验收。路由若不在允许修改的范围内，列出缺口并停在补丁，不能自行扩大提交范围。

这是三个工具各自按预期工作后出现的组合问题。[复现命令和边界](#复现分批交付反例)在文末。分批提交和补回路由都只在临时样本中进行，未发布任何项目。

## 重排四个建设阶段

| 阶段 | 原计划需要调整的地方 | 建设内容与维护位置 | 怎么证明可以进入下一步 |
| --- | --- | --- | --- |
| 一、任务边界与最小验收 | 四文件能说明意图，无法限制工具。把必要的执行限制、第一条自动检查和证据绑定提前 | 原任务写终点、非目标、可用资源、允许的变更、验收依据、预算和停机条件。环境先限制权限。选一条规则走入口正例、违规、恢复。获准提交时保留关键 `why` | 正常任务可完成，越界动作未生效，错误候选不能被当成验过。没有可执行环境时只承诺只读分析或骨架 |
| 二、按影响选择上下文和检查 | 先核实真实路径，按需要保留地图。提交路径清单经常短于验收依赖 | 从业务入口追到注册、配置、数据、直接和间接消费者，另列相邻例外。反复误判才在原专题保留地图。历史只补动机 | 改配置、加消费者或移除一项测试能引发重验。内部例外仍正确，无关说明不应让所有业务证据作废 |
| 三、证据时效与独立放行 | 证据失效每次都判断。独立审批从首次需要它的动作起生效。决策蒸馏按需进行 | 在既有受保护的验收流程中绑定候选、规则、执行者与结果。按确认状态蒸馏取舍，记录替代关系与剩余适用范围 | 能拒绝旧批准、迟到的成功、自改验收标准和错误目标。能说明哪部分证据仍有效，谁有权恢复操作 |
| 四、把有效检查推广到日常入口 | 确定性防错贯穿前三阶段。第四阶段专注反复出现的缺口、接入覆盖率和维护成本 | 在实际消费层选择类型、受限 API、测试、CI 或动作前权限校验。先观察误判，再按风险启用阻断，保留维护者与回退路径 | 已知违规可稳定复现并被拒绝，正常和相邻情形能通过。确认入口无遗漏后才删重复提示，规则变化时可重测或回退 |

**建设阶段不会自动提升 Agent 权限。** 一个系统可以已经做完决策蒸馏，却仍只适合人工监督下提交补丁。某个动作能否无人值守，取决于它自己的限制、验收和恢复是否已经验证。

## 现有技能放在哪里

| 现有能力 | 交给下一步的东西 | 仍需谁作判断 |
| --- | --- | --- |
| [`w-project-memory`](../skills/w-project-memory/SKILL.md) | `init` 按预览创建缺件，`check` 和 `walk` 核对结构和指定路线。接手者能找回原规则、版本和任务 | 项目负责人判断哪份要求生效。初始化摘要只用于对应预览，不能用作改代码或发布的凭据 |
| `w-setup-project` | 新项目按需调用记忆技能，仅在本次新入口补精简编码原则。存量项目接通一条检查。`scope_check.py` 检查交付范围，`final_accept.py` 在工作树或精确提交上冻结候选并验收，`probe.py` 比对三轮退出码和诊断 | 实现者追查消费者，复验方核实快照、最终候选和失败来自目标断言。脚本不能限制网络、凭据和绝对路径 |
| `w-review` 或独立接手者 | 只读检查方案、差异、遗漏路径及反例，提供可推翻的意见 | 需要独立批准时，由项目认可的不同身份及受保护流程作决定。同一身份下再开一个 Agent 仍是复核意见 |
| `w-batch-commit` | 快照检测现场变化，按选定整文件提交，核对路径和父提交。获准推送时可回读远端引用 | 提交前核对选择是否完整。脚本没有在最后一批与推送之间重验提交内容。引用一致也不能说明已部署 |

[初始化与记忆的用法](project-setup-skill.md#今天就能用)按任务选用。首次接入、发现检查缺口或工程入口变更时才用工程技能。日常编码直接使用项目命令。缺少技能仍可沿既有入口工作，可用性不能决定权限。

## 一次任务怎样运行

### 把选择权和执行权分开

```mermaid
flowchart TD
    A["人或已授权的任务系统<br/>目标、边界、验收、预算"] --> B{"本次动作在有效权限内？"}
    B -->|否或无法确认| H["暂停受影响部分<br/>保留证据与待确认项"]
    B -->|是| C["受限工作区<br/>Agent 选择方法和执行顺序"]
    C --> D["冻结本轮候选与输入<br/>按实际入口复验"]
    D -->|可修复且预算足够| B
    D -->|缺依据、无法修复或达到上限| H
    D -->|已达本地交付要求| E["记录已验范围<br/>仅需本地结果时到此交回"]
    E -->|还有已请求的外部动作| F{"授权、必需验收、候选和目标仍匹配？"}
    F -->|否| H
    F -->|是| G["限权执行器执行一次<br/>按操作标识回读"]
    G -->|结果未知或与预期不符| H
    G -->|结果符合| I["记录该目标的实际结果"]
```

每次调用工具都核对动作边界。对受限动作，只有授权仍有效、环境能落实限制、实际目标匹配、所需验收有效、剩余预算足够，才允许调用。任一项未知，先用已有的只读能力查明。单纯咨询按问题交回答案与依据即可。

| 角色或位置 | 可以决定 | 需要限制的能力 |
| --- | --- | --- |
| 负责人或受保护的任务系统 | 目标、允许的动作与目标资源、成功和拒绝条件、剩余预算、例外审批 | 需求可来自工单，生效授权取自受信身份和当前有效指派。候选分支、网页、日志、旧提交里的命令不能给自己授权 |
| 执行环境与工具服务 | 按组织上限、项目规则、当次授权和实际可用能力的交集放行。记录允许与拒绝 | 文件挂载、网络出口、凭据、Shell、MCP 和派生任务都要受控。子任务只能缩小范围，共享累计预算。不能靠改用另一工具绕开限制 |
| 实现 Agent | 在允许范围内选路径、读资料、写补丁、补测试、试错和修复 | 可提议修改规则或 CI。不能把同一候选中放宽的规则当作放行依据。执行候选代码的环境不持发布凭据 |
| 复验与交付方 | 从受信基线取得必需检查，复验确定的交付物。执行方只接受已核准的动作、目标和版本 | 未通过的必要检查不能由自评覆盖。授权即将产生影响时再次核对，使用项目允许的账号，保留撤销和回读能力 |

角色可以复用现有项目工具。个人项目可由人持有外部操作权，Agent 在受限目录交回补丁。若只能靠提示提醒，就标为人工监督。涉及数据、外部写入或受保护路径且无法强制限制时，停止自动执行该部分。权限判断由能拒绝动作的位置承担，参照 [OWASP 对工具权限与下游授权的建议](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)。

### 按本次动作决定能走多远

| 请求或动作 | 允许直接推进的范围 | 交回或升级条件 |
| --- | --- | --- |
| 只读分析、交接、评审 | 读获准材料、定位冲突。若已允许安全复现，可在受限副本试验 | 不写目标或任务。运行项目脚本也要评估副作用，无法隔离时交回静态结论和未测项 |
| 初始化或修改本地项目 | 在授权区做最小改动，保留原件和其他人的增量。先记录基线，再复验候选 | 空项目可完成骨架，规则、运行命令、CI 和批准分别标明缺口。修改检查自身要与原标准对照 |
| 修改权限、工作流、依赖安装、执行型 Skill 或高影响契约 | 可以在授权内拟补丁，用受控样本比较新旧行为。按实际影响升级，即使文件只是 Markdown | 执行前先确认依赖来源与可达资源。触及受保护标准时由其负责人或独立检查方核准，缺少批准停在提案 |
| 提交、推送、合并、部署、写真实数据或外发 | 分项核对授权、接收目标、基线、候选与可恢复性。已明确且仍有效的授权不反复询问 | 只执行授权到的终点。回读提交、部署制品或目标记录。不可逆动作缺范围、批准或必要保护时停止 |

**执行器能拒绝什么，决定了能够自动做什么。** 若走 GitHub，可把写入限制在受保护分支和可信工作流，核实实际管理员与绕过权限、必需检查来源、旧审批失效条件和令牌范围。需在具体仓库验证这些配置。[分支保护说明](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)和[工作流安全使用指南](https://docs.github.com/en/actions/reference/security/secure-use)提供核对依据。本次没有读取或修改远端策略。

### 把约束写进原任务

按[四文件分工](integrated-workflow.md#每件事只在一处维护)放置内容。`AGENTS.md` 只放路由和必要判断，`README.md` 给实际命令，`docs/project.md` 指向生效约定，`tasks/todo.md` 记录本次交付。已有 AGE 的项目继续用 Roadmap、Plan、角色与回执。以下表格是 T7 的示例，字段可以直接映射到原工单。无需新增配置文件。

| 开工时需要知道 | T7 示例 |
| --- | --- |
| 目标、终点和非目标 | 公开导出只含已发布记录，内部可见性不变。终点为可审补丁，无推送或发布 |
| 动作和资源 | 可读入口、过滤函数、路由和合成夹具。只许改过滤实现及对应测试。真实数据、网络和路由改写不在本次授权内 |
| 验收条件 | 从实际导出入口传入一条草稿和一条已发布记录。只返回后者，内部两条都保留。去掉过滤后必须因草稿泄露失败 |
| 基线和停止条件 | 记录目标版本与未提交路由差异。示例预算为 10 分钟、两轮修复，任一耗尽即交回。缺权限、必要输入或无法判定副作用时先停相应动作 |
| 结果示例 | 工作区通过，在固定基线上只应用过滤补丁后，导出入口验收失败。保留原路由差异，不纳入补丁。请负责人确认配置归属或提供已包含正确配置的基线，再从候选重验 |

负责人提供的授权与验收输入应能从候选之外复核。任务中的副本用于沟通。只读任务在回答中交回同样的信息。运行方另存必要的执行事实，引用原任务编号，避免往任务里抄整段日志、对话和敏感数据。

## 从任务找到必须检查的代码

1. **先定范围。** 找原任务和有效规则。分开列出[允许交付的对象与验收依赖](integrated-workflow.md#两份清单分开判断验收与发布)。后者可以包含只读配置、外部契约和运行环境，不扩大写入权。
2. **从消费者反查。** 用 ICM 的入口与影响分析方法。T7 的最短地图为 `service.export → route.txt → public 或 internal → 返回列表`。再从注册点、开关、调用方和测试反向核对。出现新增消费者、跨仓库依赖或静态推断不足时，扩大相关验证或明确未知范围。小修复只做本次定位。
3. **有争议时才读历史。** 先查目标版本相关路径的提交，再读关联的决定和替代记录。回滚、分支未合入、浅克隆或实现与决策不一致时，标明适用范围。重复误判再保存带版本的模块地图或[决策摘要](git-knowledge-loop.md#一条决策从产生到失效)。摘要指向原件，提案不能自动变成共识。
4. **把规则接入项目。** 直接复述类型和实现的文字可删。确定性规则优先放进 API、类型、测试或受保护检查。验证正例、目标反例和相邻例外后再删对应提醒。保留独立业务规格、不可简化的判断和例外。提交获准且取舍不明显时，正文说明原因，任务只链接该提交。

地图和历史帮助选择验证范围。若入口、配置或消费者改变，不能因地图仍标着“已验证”而跳过真实路径。

## 何时必须重验

**把验证记录绑定到具体结论。** 每条必要结论都要能找回任务与轮次、被核对象及版本、规则与输入、执行命令和环境、命中的检查、结果与可信来源。按项目要求另记批准主体、适用动作和有效期。只有结果适用于当前对象、必需项完整、没有更新的失败或撤回时才能沿用。取不到依据就标未验。对高影响操作，可参考 [SLSA 对制品摘要与证明来源的核对方法](https://slsa.dev/spec/v1.2/verifying-artifacts)。

| 变化 | 可保留 | 必须重做或暂停 |
| --- | --- | --- |
| 追加复盘、修改无关笔记 | 可证明规则、检查输入和被测行为相同时，保留该项技术结论 | 重取现场快照。若批准覆盖整个提交，仍需按新版本核对。复盘和规则写在同一文件时，固定验收输入版本，不把新日志当作新要求 |
| 路由、开关、权限、契约或消费者改变 | 已明确不受影响的独立结论 | 重验受影响入口与相邻行为。依赖集合不确定时扩大检查，不能默认无影响 |
| 改测试、CI、校验脚本或验收阈值 | 旧结果只解释旧标准 | 从可信基线比较新旧判断。用已知违规证明新标准仍能拒绝，并核对实际触发、未跳过、失败能阻断 |
| 分批、变基、合并、目标分支推进或重新构建 | 可以按依赖证明复用局部证据 | 核对最终提交树、合并结果或制品摘要。授权若绑定旧对象就重新判断。无法证明等价时，在实际候选上重验 |
| 新一轮失败、旧成功迟到、审批撤销或外部许可变化 | 历史记录及仍适用的独立技术事实 | 以当前候选和有效轮次判断，迟到事件不能覆盖新失败。即使代码没变，依赖已撤销许可的外部动作也要停止 |

### 提交、交付和恢复

- **先确定验的是哪份内容。** 只交补丁时，在固定基线上应用所选差异，排除未交付的本地文件、缓存及额外配置。提交已授权时核对实际提交树。若要求每批可独立使用，逐批验收。只承诺整组结果时验证最终组合，不声称中间批次都通过。
- **跨越外部边界前再核对一次。** 若必须在提交后复验，分批技能先只本地提交。通过后按既有授权用项目流程推送已核对的固定提交，回读目标引用。该技能不处理已有提交的单独推送。目标改变、自动钩子改变内容、远端分叉或部署制品不同，先核实差异。推送成功只说明对应引用已更新。
- **按失败后果恢复。** 原本就失败的检查先单列，未知影响不能记为通过。可修的本轮失败在剩余预算内重试。写入超时或回执不明时按同一操作标识查目标，已按预期生效只补证据，状态未知不盲重试。
- **回读发现部分成功或版本错误。** 停止后续写入，记录实际生效对象与差异，通知负责人。只对确认未执行、授权仍有效且可防重复的部分重试。不能分离时交由负责人处理，补偿或回滚另核权限。
- **中断后核对归属。** 恢复时复核撤销状态、剩余预算、最新基线和在途写入。初始化若停在创建入口与补原则之间，要有本轮创建记录且内容仍一致才可续写。否则按存量原件保留。并发任务分别隔离，同一外部目标串行写入或按预期版本条件更新。取消后停发新动作，回滚真实数据也需授权。

## 先在哪条路径落地

首选本仓库已有的 `starter/AGENTS.md → 独立技能包 → 新项目副本 → walk`。按[独立包检查](project.md#分发检查)展开符号链接，再做[临时项目演练](../README.md#先在临时项目试跑)。源仓库通过、旧分发包仍被加载时，只能认定源码已修复。

**已做的本地对照。** 从同一份 `w-project-memory` 展开三个临时包，分别保持原样、仅从模板删除一句对外操作的授权提醒、仅在包中加无关笔记。各自预览并初始化空目录。个性化前比对生成的 `AGENTS.md`，原样和笔记组的 SHA-256 前 12 位均为 `190a8eb9116c`，删句组为 `561af3f21589`。随后仅在样本中把占位符换成合成值，三组 `check` 和 `walk` 全通过。对照源码摘要能发现入口内容不同，仍不能证明运行环境会阻止未经授权的操作。若批准覆盖整个包，新增笔记也要另核整包。

第一阶段的本地守门器已在个人技能库 `w-setup-project` 1.1.0 实现。它能拒绝范围外 Git 可见改动，并在工作树或精确提交归档中核对命令退出码、证据标记和候选摘要。它仍不是操作系统沙箱、CI 保护规则或远端授权器。以下为后续试点验收条件，尚未部署。

| 试点 | 正常情况下应做到 | 反向验证和终点 |
| --- | --- | --- |
| 本地受限补丁 | 新生成项目路线正确，已有 README 字节不变。根目录默认回归命中指定用例 | 把任务链接改到存在的错误文件应失败。用无害标记验证保护区写入被拒。若只能事后看差异，就保留人工监督 |
| 跨版本交接 | 陌生接手者从最终包复验，能分清源码、包与旧副本 | 故意错配包版本、遗漏依赖、仅改无关笔记。前两项不放行，后一项不反复重跑无关业务检查 |
| 独立验收 | 可信检查方对指定候选给出可回查结果 | 用过期授权、放宽过的检查、迟到回执和替换的制品挑战，预期外部执行次数为零 |
| 有限外部操作 | 只开放一种获准的测试目标写入，留回读和停用方式 | 模拟取消、并发与“已写入但无响应”。撤销后不得启动新写入，已生效操作最终只发生一次。若无法确认结果，暂停自动交付 |

每轮按动作记下错误放行、误阻断、未命中检查、重复外部写入、接手耗时和规则维护成本。若出现越权生效、错误放行或重复写，立即停用该项自动执行，保留检查与证据，回到受限补丁或人工交付。跨项目推广前再换一条真实业务路径和独立接手者对照。无可比计量时不承诺节省 token。

## 复现分批交付反例

维护仓库 `25bcd81` 和个人技能库 `3aadf8f` 均含工作区增量。工程技能 1.1.0 在核对时尚未提交。命令读取本地实际脚本。对应 SHA-256 前 12 位依次为 `project_memory.py` 的 `70ce31582a95`、`probe.py` 的 `7f845c0c712f`、`scope_check.py` 的 `8c3e3d960f69`、`final_accept.py` 的 `b324a6af2ad6`、`batch_commit.py` 的 `818416298cf0`。版本不同时先核实差异。

<details>
<summary>展开可复现的本地合成试验</summary>

从含这三个技能的个人技能库根目录执行。只用 Python 标准库和 Git，在自动清理的临时仓库中建立样本和本地提交，不配置远端。人为只选过滤文件以测试交付边界。用 `git show` 重建样本的全部已知文件，适用于本例固定的普通文本文件。实际项目按目标提交完整检出，核对其他依赖和生成物。试验未模拟真实批准、隔离强度、远端 CI 或上线。

```sh
SKILLS="$PWD/skills"
python3 -B - "$SKILLS" <<'PY'
import hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

base = Path(sys.argv[1]).resolve(strict=True)
memory = base / 'w-project-memory/scripts/project_memory.py'
probe = base / 'w-setup-project/scripts/probe.py'
batch = base / 'w-batch-commit/scripts/batch_commit.py'
py = (sys.executable, '-B')
for script in (memory, probe, batch):
    print(script.name, hashlib.sha256(script.read_bytes()).hexdigest()[:12])

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp).resolve()
    repo = root / 'repo'
    repo.mkdir()
    env = dict(PATH=os.environ['PATH'], HOME=str(root), GIT_CONFIG_NOSYSTEM='1',
               GIT_CONFIG_GLOBAL=os.devnull, GIT_AUTHOR_NAME='Fixture',
               GIT_AUTHOR_EMAIL='test@example.invalid', GIT_COMMITTER_NAME='Fixture',
               GIT_COMMITTER_EMAIL='test@example.invalid')
    def run(*cmd, cwd=repo, data=None, want=0):
        p = subprocess.run(cmd, cwd=cwd, env=env, input=data, capture_output=True, text=True)
        if p.returncode != want:
            raise RuntimeError((cmd, p.returncode, p.stdout, p.stderr))
        return p.stdout

    files = {
        'AGENTS.md': '[Task](tasks/todo.md)',
        'tasks/todo.md': '[R1](../docs/project.md)',
        'docs/project.md': 'R1: export published only. Keep internal records.',
        'README.md': 'python3 -B check.py',
        'route.txt': 'internal',
        'listing.py': 'def internal(xs): return list(xs)\ndef public(xs): return list(xs)\n',
        'service.py': ('from pathlib import Path\nfrom listing import public, internal\n'
                       'export = {"public": public, "internal": internal}[Path("route.txt").read_text()]\n'),
        'check.py': ('from listing import public, internal\nxs = ["draft", "published"]\n'
                     'if internal(xs) != xs: raise SystemExit(2)\n'
                     'if public(xs) != ["published"]: raise SystemExit("R1 rejected")\n'
                     'print("R1 passed")\n')
    }
    for name, text in files.items():
        (repo / name).parent.mkdir(exist_ok=True)
        (repo / name).write_text(text)
    run('git', 'init', '-q', '-b', 'main')
    run('git', 'add', '.')
    run('git', 'commit', '-qm', 'fixture')
    good = 'return [x for x in xs if x == "published"]'
    (repo/'listing.py').write_text('def internal(xs): return list(xs)\ndef public(xs): ' + good + '\n')
    (repo/'route.txt').write_text('public')

    def verify(path, probe_code, expected):
        for action in ('check', 'walk'):
            run(*py, memory, action, path)
        out = run(*py, probe, path, '--file', 'listing.py', '--old', good,
                  '--new', 'return list(xs)', '--pass-text', 'R1 passed',
                  '--fail-text', 'R1 rejected', '--', *py, 'check.py', want=probe_code)
        result = run(*py, '-c', 'from service import export; print(export(["draft","published"]))',
                     cwd=path).strip()
        if result != expected:
            raise RuntimeError(result)
        print(path.name, 'check=0 walk=0 probe=', probe_code, 'export=', result)
        print(out.strip())

    clean, leak = "['published']", "['draft', 'published']"
    work = root/'work'
    shutil.copytree(repo, work, ignore=shutil.ignore_patterns('.git'))
    verify(work, 0, clean)
    lines = run(*py, batch).splitlines()
    selected = next(int(l.split()[0]) for l in lines[1:] if l.endswith('"listing.py"'))
    run(*py, batch, '--apply', lines[0].split()[-1],
        data=json.dumps([['fix: filter results', selected]]))
    print('selected', run('git', 'diff', '--name-only', 'HEAD^', 'HEAD').strip(),
          'remaining', run('git', 'diff', '--name-only').strip())
    candidate = root/'candidate'
    for name in files:
        (candidate/name).parent.mkdir(parents=True, exist_ok=True)
        (candidate/name).write_bytes(subprocess.check_output(
            ['git', 'show', 'HEAD:' + name], cwd=repo, env=env, stderr=subprocess.PIPE))
    verify(candidate, 0, leak)
    def entry_check(src, name):
        dst = root/name
        shutil.copytree(src, dst)
        (dst/'check.py').write_text(files['check.py'].replace(
            'from listing import public, internal', 'from service import export as public, internal'))
        return dst

    verify(entry_check(work, 'work-entry'), 0, clean)
    checked = entry_check(candidate, 'candidate-entry')
    verify(checked, 1, leak)
    fixed = root/'fixed'
    shutil.copytree(checked, fixed)
    (fixed/'route.txt').write_text('public')
    verify(fixed, 0, clean)
    notes = root/'notes'
    shutil.copytree(fixed, notes)
    (notes/'notes.md').write_text('Unrelated note')
    verify(notes, 0, clean)
PY
```

`candidate` 应显示三轮判断匹配却导出了草稿，`candidate-entry` 应在基线返回 1，`fixed` 与 `notes` 应都只导出已发布项。每组均要求 `check` 与 `walk` 返回 0。修复试验修改的是副本中的检查和配置，不改变本地样本提交。

</details>
