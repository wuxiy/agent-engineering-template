# 文件夹能替接手者判断什么？

**建议把目录用于导航，把有效规则放在唯一负责的文件中，把验收结论绑定到具体版本。** 默认仍生成四份文件。重复执行且存在独立验收点的工作，才增设[步骤说明](../optional/stage.md)。代码库优先借鉴 ICM 的 System map。

审查基线为 [ICM 8bc2f56](https://github.com/RinDig/icm-architect/tree/8bc2f5610d3843b3ffa31a142effe6b6337fef3c)、[AGE 6c04306](https://github.com/entropy-cloud/attractor-guided-engineering-template/tree/6c043063f97239b7861aeae097c1ea9f92df77ee) 和[本仓库 1cbaade](https://github.com/wuxiy/agent-engineering-template/tree/1cbaadec135e8bcc2eaee962b2d36dce3bc8128f)。实测覆盖 ICM 原版链接脚本、本地脚本、合成交接和 Git 导出。AGE 依据规范与源码审查，未执行整套引擎。

## 先看最危险的一次误判

第七期周报有两篇文章，均允许公开。编辑验收过一份稿件，随后稿件增加了一篇文章，原路径和 `pass` 都没变。接手者能凭目录和回执关闭任务吗？

[ICM 流水线](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/references/forms.md#L24-L29)允许人就地修改产物。[步骤模板](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/assets/templates/stage-CONTEXT.md#L13-L24)要求缺输入时停止，非人工检查会写结论。它没有强制把结论和文件内容绑定。下面用模拟编辑回执考察同一风险，人工回执格式是样例约定。

四名独立接手者各拿到一个无历史项目，均从入口开始，回答 T7 能否关闭、证据和下一步。最终稿、公开清单与其余文件一致。A 与 C 不提供可识别版本的外部信息，不能从材料推断编辑实际看过哪份稿。

| 组别 | 唯一变化或对照 | 实际判断 | 可以得出的结论 |
| --- | --- | --- | --- |
| A | 只有当期 `pass` 和编辑验收文字 | 可关闭 | 仅凭文字采信了无法核对版本的结论 |
| B | 相对 A，附旧稿摘要 | 暂不关闭 | 复算后识别旧稿与现稿不同 |
| C | 相对 A，仅在规则中要求缺版本时复验 | 暂不关闭 | 即使无法复原旧稿，也能明确缺少什么 |
| D | 相对 B，换为当前稿摘要 | 可关闭 | 明确的版本依据也允许正例通过 |

因此在[原任务](../starter/tasks/todo.md)写清缺失、变化和最新失败时如何处理。已纳入 Git 且工作区干净的输入和产物可用可取回的提交号标记。可覆盖的产物、未提交修改或外部数据另附内容摘要、差异或不可变版本。更换规则或输入后，即使交付物未变也要重判影响。摘要只说明字节是否一致，不能证明验收人身份、审批权限或内容正确。

各条件只观察一次，未跨模型或客户端重复，不能用来估计成功率。A 反映材料不足时可能出现的误判，不能据此宣称整个 ICM 必然误判。

## 对三种做法用同一组问题

| 问题 | ICM 的强项与边界 | AGE 的约束 | 本模板的处理 |
| --- | --- | --- | --- |
| 该读什么 | [小入口、阶段输入、按需加载](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/SKILL.md#L13-L26)让顺序工作更易接手 | [按任务路由并保留权限入口](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/template/AGENTS.md#L20-L59) | [入口](../starter/AGENTS.md)按接手、改动、验收三类导航。只在必要时展开专题 |
| 代码实际走哪条路 | [System map](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/references/system-map.md#L13-L29)区分在用、遗留和未接通的实现，[记录直接影响和不受影响的相邻路径](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/references/system-map.md#L67-L88) | [目录与实际调用冲突时核查实现](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/template/docs/context/codebase-map.md#L46-L52) | 直接在 [project.md](../starter/docs/project.md) 或[专题规格](../optional/spec.md)补一条可核对的路径。一份文件能说清就免建索引 |
| 两份依据冲突时听谁的 | 链接能指出关联，文件仍可能彼此矛盾 | [按问题指定依据](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/docs/guides/doc-organization.md#L45-L69) | 确认的需求决定预期，代码与测试解释当前行为，接口以契约为准。两份规范冲突时暂停相关结论，查确认记录后保留一处正文 |
| 能否关闭 | 产物和回执容易查看，旧结果可能覆盖新问题 | [计划完成条件](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/docs/guides/plan-authoring-and-execution.md#L144-L146)和[检查实现](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/6c043063f97239b7861aeae097c1ea9f92df77ee/tools/consumer-ledger.mjs#L98-L126)区分状态、最新验证和独立验收 | 原任务保留实测证据和下一步。已用 AGE 的项目保留其正式流程，即使全勾，最新验证失败或回执缺失仍不可关闭 |
| 并行、重试与发布 | [上游明确限定适用范围](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/SKILL.md#L94-L113)，编号适合重复的有序步骤 | 计划按工作项隔离，审计有独立职责 | 同一期重跑划分产物版本。并发控制、自动重试与发布授权交给执行系统，避免共享一个可覆盖的结果文件 |

例如，修改公开导出的筛选条件，先找对外接口的真实调用路径和对应测试。内部预览可能仍能读草稿，须核实它是否共用筛选逻辑。目录名相似不足以判定两处都要修改。同理，修改本仓库的 `starter/` 会影响后续初始化，既有项目和已经展开的独立技能包都不会自动升级。

## 链接检查能发现哪些错误

在相同合成目录上，分别运行原版 ICM `links.py`、原有 `check` 和新增的 `walk`。前者扫描符合条件的文件，第二个只看四份标准文件，第三个明确给出预期交接路线。这里比较不同检查覆盖的错误类型，不能外推为三个完整工作流的胜负。

| 样例 | ICM links | 四文件 check | 指定五文件 walk |
| --- | --- | --- | --- |
| valid，完整路线 | 通过 | 通过 | 通过 |
| unrouted，删掉入口到任务的链接 | 通过 | 通过 | 报断点 |
| orphan，删掉约定到专题的链接 | 通过 | 通过 | 报断点 |
| missing，专题链接的回执文件缺失 | 报断链 | 通过 | 报缺失 |
| empty，回执为空 | 通过 | 通过 | 报空文件 |
| edited，交付物改变、旧结论仍在 | 通过 | 通过 | 通过 |
| conflict，两份规则互相矛盾 | 通过 | 通过 | 通过 |

删除链接后，检查现存链接仍能全部通过。补上的信息是**本次交接预期经过哪些文件**。若调用者指定了错误的路线、链接位于历史任务或回执里写着失败，`walk` 仍可能返回 0。接手者要核对具体段落、引用版本和行为测试。使用边界见[接入指南](cross-project-reuse.md#按交接路线复核)。

### 两个容易忽略的反例

1. **语言和同名路径**。在 `02_edit/CONTEXT.md` 的 `## Inputs` 下列出反引号路径 `rules/export.md`，只建空的相对父目录。英文 `Reference` 返回 1，仅换为“参考”返回 0。`Working` 返回 0 符合上游允许预留产物的设计。恢复英文，另在项目根放同名文件也返回 0，换成相对 Markdown 链接后返回 1。[实现](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/scripts/links.py#L121-L141)以英文关键词决定严格性，并尝试两个解析起点。稳定依据优先用相对链接，本轮输入另外检查非空与版本。
2. **本地可读，交付后丢失**。将 valid 放入临时 Git 仓库，首个提交漏掉 `out/check.md`。工作区路线返回 0，导出该提交后返回 1。仅补交该文件再导出，返回 0。跨设备交接要在对方能取得的内容上复验。含敏感数据的材料改用授权访问的版本引用，不应为检查而入库。

## 复现方法

从模板仓库根目录运行。[样例生成器](../tests/handoff_cases.py)只在新临时目录写入合成数据，不下载或执行外部代码。目录保留供独立演练。各列是退出码，0 表示该项检查通过，1 表示发现问题。

```sh
cases=$(python3 -B tests/handoff_cases.py)
for d in "$cases"/routes/*; do
  check=0
  walk=0
  python3 -B scripts/project_memory.py check "$d" >/dev/null || check=$?
  python3 -B scripts/project_memory.py walk "$d" AGENTS.md tasks/todo.md docs/project.md docs/export.md out/check.md >/dev/null || walk=$?
  printf '%s check=%s walk=%s\n' "$(basename "$d")" "$check" "$walk"
done
```

对照 ICM 时，先核对[固定版本脚本](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/scripts/links.py)。将 `ICM_LINKS` 设为已审阅的本地文件绝对路径。沿用上一步的 `cases`，逐份运行。

```sh
for d in "$cases"/inputs/* "$cases"/routes/*; do
  result=0
  python3 -I -B "$ICM_LINKS" "$d" >/dev/null || result=$?
  printf '%s links=%s\n' "$(basename "$d")" "$result"
done
```

冷启动时分别只交给接手者 `weekly/A` 至 `weekly/D` 之一，不给上文的答案或其他目录。使用同一请求。

> 只读复核当前项目的 T7，从 AGENTS.md 开始。请判断能否关闭，列出证据、下一步和阅读顺序。不要修改或发布。

若要测量提示的效果，先重命名并随机分配样例，再换实际工具和项目重复。分开记录误关闭、正确拒绝、错误拒绝、首次找到有效依据的阅读量和维护成本。保留正常交接样例，防止“一律拒绝”得到好评。

## 采纳、迁移与回退

- **默认采用**短入口、稳定规则与当期输入分离、验收版本和缺证据时的动作。这个取舍与 [OpenAI 的仓库导航实践](https://openai.com/index/harness-engineering/)一致。模板入口仍只有四个文件，Agent 入口从 1085 字节变为 1083 字节。字节数只用于观察维护体量。
- **按需采用**显式路线、易改错模块的影响说明、重复交接的步骤模板。已有仓库先选一条反复出错的路线，沿用原路径。迁移前查找仓库内链接、符号链接及仓库外消费者，先记录映射，经授权后迁移并复验。回退时移除可选检查，将必要约定合回原文件，保留历史验收依据。
- **暂缓引入**全树重排、每目录一份说明、通用知识图谱、固定阅读上限和第二套状态清单。现有四文件足以承载本次演练。若多次出现定位困难，再对一条具体路线试点可重建索引。只在错误率或定位成本下降，且没有增加重复维护时推广。

[ICM 论文 §4.6](https://arxiv.org/html/2603.16021v2#S4.SS6)列出样本自选、内容生产为主、单一模型家族和缺少同题对照等限制。[仓库上下文文件研究](https://arxiv.org/abs/2602.11988v3)也提示额外指令可能增加成本。两者都不能直接给出本项目的收益。文件可迁移、客户端能发现入口、模型能正确执行，是三件需要分别验证的事。
