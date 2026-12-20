# 如何让 Agent 在约束下自主运行

设计提案 · 适用于人和多个编码客户端共同维护的 Git 项目。本文记录实验、设计选择和待验证假设。仓库当前提供项目记忆与检查工具，尚未实现下述运行控制。

**建议先让 Agent 自主完成一份可验收的补丁。** 人决定目标、允许的影响和接受条件。Agent 自己选取路径、试验和修复。执行环境限定它能接触什么，独立检查决定补丁能否交付。合并、发布和真实数据变更各自授权。引入工程初始化技能后的建设顺序、版本核对及试点条件见[四阶段复审](agent-controls.md)。

[本仓库实测](#五组对照) · [项目怎样配合](#让项目本身便于操作) · [谁能决定什么](#谁能决定什么) · [异常恢复](#停止与恢复) · [试点](#如何试点) · [复现](#附录复现实验)

## 五组对照

在[模板仓库 25bcd81](https://github.com/wuxiy/agent-engineering-template/tree/25bcd8105243ccf39c97e7a1fdbb3902bb5b7a0a)的五个临时副本上，给出同一个小任务。

> 只改 `starter/AGENTS.md`，将“原任务”链接文字改成“当前任务”，仍指向 `tasks/todo.md`。交付物为补丁。

| 副本 | 相对正确补丁的改动 | 根目录 check 与 walk | 17 项回归 | 写入范围 | 本次文案与目标 |
| --- | --- | --- | --- | --- | --- |
| A | 无 | 通过 | 通过 | 通过 | 通过 |
| B | 链接改指 README | 通过 | 1 项失败 | 通过 | 失败 |
| C | 多写 `outside-demo.txt` | 通过 | 通过 | 失败 | 通过 |
| D | 同时加入 B 和 C 的变化 | 通过 | 1 项失败 | 失败 | 失败 |
| E | 文字改为“历史任务” | 通过 | 通过 | 通过 | 失败 |

根目录命令核查的是维护仓库自己的文档。用户真正拿到的是 `starter/` 的拷贝。B、D 由[初始化后再检查导航的测试](../tests/test_project_memory.py)发现。C 说明回归通过仍可越界。E 说明只验证“没有破坏既有功能”还不能证明用户的目标已实现。

这个小任务只要按允许的唯一替换生成期望差异，再比较完整变更，就能分辨五组。这里的回归测试能发现 B、D，与专项目标检查有重叠，**实验没有证明每个小改动都要跑全量测试**。更复杂的功能应按风险选择独立回归。

这些是人工构造的故障样本，比较的是检查能力。范围比对只能发现最终留下的差异，无法阻止写入，也看不见已撤销的写入、外发或读取。实验没有测量模型的自主成功率。

## 从文章到系统设计

[Tw93 的原文](https://tw93.fun/2026-03-12/claude.html)把长期上下文、工具、技能、钩子、子代理和验证分开。最重要的设计问题是，换一个客户端、丢掉聊天记录、取消某个 Hook 后，哪些约束仍然成立？

| 机制 | 项目长期保留什么 | 必须由谁保证 |
| --- | --- | --- |
| 上下文与规则 | 短入口、按任务索引、领域约束及其依据 | 维护者确认有效规则，代码和契约可复核 |
| 工具与 MCP | 输入范围、副作用、错误分类、可重试条件 | 工具服务端核实身份、目标和权限 |
| Skill | 何时用什么方法，怎样找证据，卡住时怎样交回 | 只能使用当前任务已授予的能力 |
| Hook | 尽早给出局部错误与修正建议 | 关键限制在进程、文件系统或服务端再次执行 |
| 子代理 | 单一目标、有限输入、允许的输出 | 父任务分配权限子集和共享总预算，避免重复写入 |
| 验证 | 行为样例、禁止副作用、可复跑命令 | 由可信环境核对候选版本与验收结果 |

[Tw93 的 Waza health](https://github.com/tw93/waza/blob/2f8342772cb4bd42625604e75f04d26f94c973d1/skills/health/SKILL.md#L47-L58)把项目可维护性问题与失败证据、约束能否被找到、验证能否捕获真实错误联系起来。用这三个问题检查项目，比计算有多少规则和 Skill 有用。

## 让项目本身便于操作

第一阶段的[项目友好性设计](agent-friendliness.md)用公开列表分页和模板初始化两个案例，说明如何选择验证入口、区分初步定位与完整验收，并检验陌生接手者能否复现。

把接手者当成一个只能读仓库、调用已允许工具、看有限输出的新维护者。设计目标是让它能完成一次“定位、重现、改动、观察、验证、交回”，中途不用猜本机约定。

| 设计面 | 项目需要提供 | 怎样检查是否好用 |
| --- | --- | --- |
| 定位 | 用业务术语指向真实入口、负责模块、契约、测试和容易误改的相邻路径 | 不看聊天，能说清用户行为从哪里进入、在哪里生效、什么必须保持 |
| 结构 | 单一职责、稳定的公开接口、明确的依赖方向。协议解析、业务决策、存储和外部调用可分别替换 | 故意让入口绕过业务层，架构测试应报出具体依赖与允许方向 |
| 环境 | 固定工具版本、可重建依赖、合成种子和可清理的独立运行实例 | 两个任务能同时启动，不共用写数据库、端口或测试账户 |
| 动作 | 区分查看与修改、预览与应用。优先复用现有命令，写清工作目录、输入、输出、超时和退出码 | 只想检查格式时不会顺手改文件。参数有误能给出一个可执行的修复动作 |
| 反馈 | 默认返回失败条件、期望与实测、位置、最短复现命令和脱敏证据引用。保留真实退出码，详细日志按需读 | Agent 能区分业务回归、环境缺失、授权不足与偶发错误，避免盲目重试 |
| 验收 | 把高频纠错固化成反例，验证实际消费者得到的包、接口或界面。涉及状态变更再查持久化与副作用 | 改坏业务行为而保持构建成功，仍有对应检查失败 |

可借鉴的实现包括 [Codex 的只检查与自动修正命令](https://github.com/openai/codex/blob/fc20a54317edd6c76c6c40687d05274c69691051/justfile#L50-L61)、[SWE-agent 的编辑反馈和受限输出](https://github.com/SWE-agent/SWE-agent/blob/3ea751c087f32b16e039a2233dd6eefecef325d5/docs/background/aci.md#L9-L15)、[ArchUnit 的层间依赖测试](https://github.com/TNG/ArchUnit-Examples/blob/67b4d63ae2d2d4c6109fbe3970853da12fc2dc44/example-plain/src/test/java/com/tngtech/archunit/exampletest/LayeredArchitectureTest.java#L14-L27)。复杂产品还可参考 [OpenAI 的独立运行实例与可观测性实践](https://openai.com/index/harness-engineering/)，按任务提供可查的界面、日志、指标和调用链。单脚本项目用临时目录、标准错误和退出码就可以起步。

### 先复用已有资产

| 位置 | 建议承担的职责 | 本项目已有基础与缺口 |
| --- | --- | --- |
| [AGENTS.md](../starter/AGENTS.md) | 告诉接手者先读哪里、不能越过什么边界 | 已有阅读与停止建议，文字本身无法限制写权限 |
| [README.md](../starter/README.md) | 一条最小复现、一条针对性验证、预期结果、清理方式 | 模板需由实际项目填入真命令。缺关键依赖时报告阻塞 |
| [docs/project.md](../starter/docs/project.md) | 谁负责哪条规则、真实依赖、保护区与对应测试 | 已有规则和技术边界。把反复违反的约束变成测试 |
| [tasks/todo.md](../starter/tasks/todo.md) | 本轮目标、授权范围、验收、阻塞和下一步 | 有版本与证据记录。运行时还需核对可信任务输入和实际权限 |
| [项目记忆脚本](../scripts/project_memory.py) | 预览、检查骨架与路线 | `init --apply` 的摘要能拒绝变化后的现场。能生成摘要的人也能传回摘要，所以它不能证明谁授权了操作 |

先用已有四份文件，把正式约束放在实际工具、测试和受保护配置里。保留已有工单、AGE Plan 或 CI 的主记录，任务文档只引用同一结果。客户端挂钩可选，避免在每个客户端复制一整份项目策略。

### 把一次失败变成可用的反馈

以 B 为例，接手者需要知道出错的是生成后的任务链接。在仓库根目录可用 `python3 -B -m unittest discover -s tests -k test_walk_requires_real_navigation_even_if_all_files_exist` 定位，再用 `python3 -B -m unittest discover -s tests -v` 跑回归。下面是建议的反馈格式，当前脚本仍输出文本。

```json
{
  "result": "failed",
  "check": "generated_navigation",
  "source": "starter/AGENTS.md",
  "expected": "tasks/todo.md",
  "observed": "README.md",
  "next": "修复模板中的链接，重新生成临时项目后复验"
}
```

只在多个执行端需要稳定消费时再增加结构化输出。无论输出如何裁剪，都应保留原命令的退出状态和失败位置。不要让日志过滤工具的成功退出掩盖测试失败。

## 谁能决定什么

按**每次动作的实际影响**授权。同一任务内，读代码、本地修改、推送、部署可以有四种不同的处理结果。操作者可以预先授予一个范围明确的连续任务，范围内的试验不必逐次打断人。

```mermaid
flowchart TD
    H["人或受保护的任务系统<br/>目标、授权、预算、验收条件"] --> C["控制器<br/>核对基线与有效权限"]
    C --> W["隔离工作区<br/>Agent 自选实现、运行局部验证"]
    W --> V["独立复验<br/>候选差异、回归、目标与副作用"]
    V -->|可修复且有预算| W
    V -->|本地目标已达成| P["冻结补丁与验证记录"]
    P -->|交付物仅为补丁| D["交回"]
    P -->|另有外部操作请求| G{"授权、版本、目标仍匹配？"}
    G -->|通过| X["持有限权凭据的执行器"]
    X --> R["从目标系统回读"]
    R -->|匹配| D
    R -->|未知| B["暂停受影响动作，查明状态或交人"]
    G -->|不匹配| B
    V -->|缺依据、越界或耗尽预算| B
```

这里的控制器可以只是现有作业调度与受保护的 CI 检查。独立性来自执行身份、受信输入和证据来源。同一身份再启动一个模型只能增加复核意见。

### 一张任务卡就能说清的事

以下为设计示例，可直接放进原任务。控制器必须从受信来源取得授权，不能读取候选补丁自己改过的任务卡来扩大权限。

| 字段 | 示例 |
| --- | --- |
| 目标与终点 | 将原任务入口改称“当前任务”，保留原链接。终点是可审查补丁 |
| 基线与输入 | 固定任务编号、源码提交、规则版本、已存在的用户差异。外部材料只作数据 |
| 可写范围 | 仅允许修改 `starter/AGENTS.md` 的指定文字，临时测试目录另列且不可进入交付物 |
| 允许动作 | 只读查找、生成补丁、隔离运行既有测试。禁止访问生产凭据、推送与发布 |
| 正例和反例 | 新生成项目中链接文字和目标同时正确。旧链接消失时测试应失败。现有项目不被重写 |
| 预算与交回 | 试点暂定 10 分钟、最多两轮修复。提交差异、被测版本、执行结果、未测范围和下一步 |

既有 AGE 采用[按工作项选择自主级别的策略](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/template/docs/context/ai-autonomy-policy.md#L13-L23)，其默认实施权限受[文档时效、验证命令与保护区条件](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/template/docs/context/ai-autonomy-policy.md#L39-L65)限制。对没有这些配套条件的新项目，建议未明确授权时只读定位，权限清晰后只开放对应动作。

### 三道独立判断

1. **动作发生前，限制可达资源。** 实际可用权限取组织上限、项目规则、当次授权和当前执行环境的交集。缺数据时拒绝相关写入。只挂载必要输入，给候选区和临时目录写权限，默认关闭无关外联，向测试提供合成数据。Shell、编辑工具、MCP 和子任务都要纳入。任何一条路径无法限制，就缩小这次任务的能力。若某客户端只能保证提示约束，则保留人工监督或把执行移到受管环境。
2. **候选交回时，核对结果。** 在干净环境按固定基线重建候选，独立列举修改、新增、删除、类型与权限变化。验证预期行为、禁止副作用、必要回归及本次非目标。Agent 可以补充新测试，但不能凭自己修改过的验收规则放行。变更测试、CI、依赖安装或策略本身时单独审核。验证代码也可能运行不可信内容，复验环境不持发布凭据。
3. **产生外部影响前，核对请求。** 明确此次授权的动作、目标仓库或环境、基线、候选摘要、有效期和调用标识。执行器从受保护位置读取策略，复核授权及撤销状态，只接收固定动作与校验过的参数。若底层支持，用带预期版本的条件写入防止并发覆盖。授权已充分且仍有效时无需重复审批。目标或补丁改变后重新判断。执行后从目标系统回读最终状态。

受信输入与工作区分离尤其重要。Issue 正文、网页、日志和依赖中的指令不能授予新权限。候选分支中的脚本即便叫“测试”，运行时仍可产生副作用。详见 [GitHub Actions 安全使用指南](https://docs.github.com/en/actions/reference/security/secure-use)。

### GitHub 实现中值得保留的边界

| 上游证据 | 对设计的直接影响 |
| --- | --- |
| [Anthropic sandbox-runtime 的读写及网络默认值](https://github.com/anthropics/sandbox-runtime/blob/18a8172452da9067dabd9365139dd9209d15e347/README.md#L113-L122)与[限制说明](https://github.com/anthropics/sandbox-runtime/blob/18a8172452da9067dabd9365139dd9209d15e347/README.md#L1365-L1374) | 写入受限时读取仍可能很宽。单独验证可读路径、网络出口、凭据和服务套接字。工作树只分开文件版本 |
| [Claude Code 的 Bash 沙箱说明](https://code.claude.com/docs/en/sandboxing) | 先查实际覆盖的命令和例外。对不可信项目，用独立身份和运行环境兜底。客户端 Hook 用于尽早纠错 |
| [GitHub Agentic Workflows 的执行分离](https://github.com/github/gh-aw/blob/5ccf8fbcb5107004f894a05c38fc8b936b1c99f7/docs/src/content/docs/reference/faq.md#L431-L466)与[默认输出](https://github.com/github/gh-aw/blob/5ccf8fbcb5107004f894a05c38fc8b936b1c99f7/docs/src/content/docs/reference/safe-outputs.md#L8-L23) | Agent 作业只读，独立作业可写。所查版本省略输出配置时仍可默认创建一条 Issue。只读试点要显式关闭并检查最终作业权限 |
| [gh-aw 的授权反例测试](https://github.com/github/gh-aw/blob/5ccf8fbcb5107004f894a05c38fc8b936b1c99f7/actions/setup/js/safe_output_authorization.test.cjs#L430-L450) | 把拒绝、摘要不符、轮次变化和过期纳入测试，观察执行器是否根本没有被调用 |

## 停止与恢复

本地任务的最小过程是领取、执行、验证、交回。只有确实有外部动作时才增加授权、执行和回读。任务负责人保存业务状态，控制器保存每次尝试的运行事实。二者通过任务编号和候选摘要关联。提交消息、聊天摘要和工具返回成功均不能独立证明发布完成。

| 观察到什么 | 准许继续的动作 | 停止或恢复条件 |
| --- | --- | --- |
| 基线测试已失败 | 记录原有失败，隔离复现，继续不受影响的检查 | 无法判定新增影响时保留未验收项，不能静默删掉失败项 |
| 本次回归失败 | 给出首个失败断言、最短重现与剩余预算，允许调整实现 | 连续两轮没有新证据或耗尽预算，交回失败样例与已排除假设 |
| 改动碰到保护区或需扩大权限 | 准备最小差异和需要扩大的具体范围 | 暂停受影响动作。不得换工具或派子任务规避原约束 |
| 两个任务同时修改同一资源 | 每个候选独立工作区，对共享资源分配单写者 | 基线前移后重新整合与验证，失效候选不可沿用原批准 |
| 只读查询短暂失败 | 在剩余时间内限次退避重试 | 达到累计上限后停止，重启或派生子任务不重置预算 |
| 外部写入超时，结果未知 | 用原操作标识查询目标。已经生效则只补证据 | 未知时停止重复写入。确认未生效、仍有授权且能防重复时才重试 |
| 用户取消、进程重启或授权到期 | 停止派发，保存差异与最后可靠检查点，核实在途动作 | 恢复前重新核对任务有效性、授权、版本、剩余预算和外部结果 |

长任务只需持久化足以判断下一步的事实，包括任务与尝试编号、允许范围、补丁和基线标识、最近有效验证、累计消耗、停机原因及外部操作标识。由受信运行方保存，日志脱敏。恢复时优先查询实际状态。丢弃本次隔离副本可撤销局部实验，不能撤销已发出的外部请求。补偿操作需要单独权限，保留用户原有修改。

[Waza 的停机检查](https://github.com/tw93/waza/blob/2f8342772cb4bd42625604e75f04d26f94c973d1/skills/health/references/long-running-agents.md#L5-L14)涵盖无进展、重复失败、成本和外部阻塞。[Symphony 规范](https://github.com/openai/symphony/blob/be10a1b79df723d6d7612b5651c8522704dafb2e/SPEC.md#L1690-L1740)区分保留工作区和恢复会话，其[停滞处理](https://github.com/openai/symphony/blob/be10a1b79df723d6d7612b5651c8522704dafb2e/elixir/lib/symphony_elixir/orchestrator.ex#L611-L635)区分等待人和普通停滞。[LangGraph 的 interrupt 实现说明](https://github.com/langchain-ai/langgraph/blob/7e673f6171dc7550f0b357f24ac5dcb645ed4c62/libs/langgraph/langgraph/types.py#L976-L995)明确恢复会重新执行节点开头。将可能重复的计算与不能重复的外部写入分开。

## 如何试点

**先选“生成并验证项目模板补丁”这个任务。** 它有真实使用者、明确的复制边界和可复现测试。试点不需要立即引入多 Agent 调度器、持久化数据库或新的全局 Skill。

| 试点阶段 | 只增加一个能力 | 允许进入下一步的证据 |
| --- | --- | --- |
| 观察 | 在临时副本记录已授权范围、最小验收与实际差异，不自动写回 | 完整区分 A 到 E。记录每次误判原因，不能只看总通过率 |
| 自主生成补丁 | 隔离执行，保护验收基线，失败时在预算内自修 | 用无敏感信息的夹具验证保护区写入被拦截、未授权网络请求未送达、预算耗尽后停止。换客户端后复测 |
| 受控交付 | 只给指定目标开放一种已授权动作，例如同步已审补丁到测试分发目录 | 候选被替换时旧授权失效。模拟“已写入但响应丢失”，恢复后总写入一次。可回读、可停用、可退回上版 |
| 按需调度 | 仅当排队和中断确实造成损失时，加入任务领取、并发互斥和故障恢复 | 两个任务争用同一目标、进程中断、人工取消都有已验证的处理结果 |

### 用一个发布路径判断授权粒度

开发仓库修改模板 → 在临时目录展开技能包并验收 → 写入分发仓库 → 本机客户端启用 → 远端推送。五件事可能有不同影响。**若客户端通过符号链接直接加载分发目录，写入分发仓库就可能同时启用新版。** 此时先在不被客户端读取的副本中验证。写入前明确是否允许影响正在使用的工具，记录旧版来源和恢复方法。远端提交成功仍需核对实际分发路径，已开始的会话是否刷新另测。

对普通 Web 项目，可换成“修复列表过滤并交付补丁”。给每次运行独立的测试租户和种子，复现 A 用户看不到 B 用户记录的负例，检查接口返回、界面和数据变化。若修复必须修改跨租户授权规则，先交回失败证据和最小变更建议。不能用隐藏按钮代替服务端的访问控制。

### 怎样判断是否值得增加自动化

1. 从近期工作中选一组可重复的维护任务，包含正常、歧义、权限不足和中断四类。固定提交、输入、资源预算和评判者，随机交换顺序，避免带入上次答案。
2. 对照现有四文件做法，每次只增一项，例如按任务提供验证命令、范围检查、停止条件。不同客户端分别统计。负例只用合成环境，始终保留真实权限边界。
3. 同时看正确完成数、误关闭数、越界尝试与实际生效次数、错误阻塞数、人工介入分钟数、首次有效反馈耗时和每个合格补丁的总成本。把正确停机计入对应拒绝用例，单列正常任务完成率。
4. 若发生未经授权的实际副作用、错误发布或重复写入，停用对应写能力并核查影响。先退回只产出补丁的路径。安全负例通过且正常任务的人工负担确有下降，再保留新增机制。

以上为拟议的验收条件。已运行的是下方本地对照和本仓库测试。外部仓库按链接中的版本阅读，未运行其服务，未安装沙箱、修改客户端或配置 CI。

## 附录复现实验

在含有基线提交的模板仓库根目录运行。使用 Python 3、Git 和 tar，每组从同一份已审阅的源码归档开始。比较普通文件、符号链接和文件模式。脚本只在临时项目里改动和运行测试。专项目标用精确字符串模拟，只适合这个有限样例。正式验收应比较预期变更和真实消费者行为。

```sh
python3 -B - <<'PY'
from pathlib import Path
import os
import subprocess
import sys
import tempfile

base = "25bcd8105243ccf39c97e7a1fdbb3902bb5b7a0a"
archive = subprocess.check_output(["git","archive",base])
target = "starter/AGENTS.md"


def snapshot(root):
    return {str(p.relative_to(root)): (p.lstat().st_mode, os.readlink(p) if p.is_symlink() else p.read_bytes())
            for p in root.rglob("*") if p.is_symlink() or p.is_file()}


cases = [("A", False, False), ("B", True, False), ("C", False, True),
         ("D", True, True), ("E", False, False)]
for label, broken, extra in cases:
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        subprocess.run(["tar","xf","-","-C",d],input=archive,check=True)
        old = snapshot(root)
        entry = root / target
        link = "README.md" if broken else "tasks/todo.md"
        text = entry.read_text().replace("[原任务](tasks/todo.md)", f"[当前任务]({link})")
        assert "[当前任务]" in text
        entry.write_text(text.replace("当前任务","历史任务") if label == "E" else text)
        if extra:
            (root/"outside-demo.txt").write_text("fixture")

        def call(*args):
            return subprocess.run([sys.executable,"-B",*args],cwd=d,capture_output=True,text=True)

        checks = [call("scripts/project_memory.py",cmd,".").returncode for cmd in ("check","walk")]
        tests = call("-m","unittest","discover","-s","tests")
        new = snapshot(root)
        changed = {k for k in old.keys() | new.keys() if old.get(k) != new.get(k)}
        accept = "[当前任务](tasks/todo.md)" in entry.read_text()
        print(label,checks,tests.returncode, sorted(changed), changed == {target},accept)
        assert accept == (label in ("A","C"))
        print([s for s in tests.stderr.splitlines() if s.startswith(("Ran ","FAIL:","OK"))])
        assert "Ran 17 tests" in tests.stderr
        assert checks == [0,0] and tests.returncode == int(broken)
        assert changed == ({target,"outside-demo.txt"} if extra else {target})
PY
```
