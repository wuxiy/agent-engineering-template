# 模板仓库维护约定

本仓库维护面向 Git 项目的 Markdown 模板、初始化脚本和可选技能。接入后，项目自己维护业务规则和验收证据。没有安装技能的接手者也应能从项目文件继续工作。

## 按现象定位

先分清三份内容。根目录的 [AGENTS.md](../AGENTS.md) 供维护者使用。[starter/](../starter/) 是新文件的来源。实际项目在初始化时获得副本，后续可能独立修改。先用[临时项目演练](../README.md#先在临时项目试跑)复核当前源码，再按[接入指南](cross-project-reuse.md#按交接路线复核)核对用户拿到的文件和版本。

命令入口是 [project_memory.py](../scripts/project_memory.py) 的 `main`。下表从现象指向负责的函数和[现有用例](../tests/test_project_memory.py)。用例名可直接在测试文件中查找。

| 现象 | 去哪里查 | 应保持的相邻行为 |
| --- | --- | --- |
| 只有 README，预览要创建哪些文件 | `initialize → plan → inspect` 识别原件和已有结构。模板源由 `STARTER` 与 `FILES` 决定 | 预览不落盘。遇到已有体系保留原入口，见 `test_custom_and_age` |
| 预览后无法应用，或担心已有文件被覆盖 | `plan` 计算摘要，`create` 写入前复核并逐项独占创建。检查摘要绑定的目录、文件与模板 | 现场变化时拒绝旧摘要。并发冲突保留已存在文件，见 `test_changed_readme_and_new_entry` 和 `test_concurrent_conflict` |
| 文件齐全，仍提示缺少任务链接 | `check` 看标准文件和已有引用。`walk` 沿 `HANDOFF` 或自选路径，经 `prose`、`points_to` 核对正文中的下一跳 | 指向另一个存在的文件仍可能通过结构检查。示例或注释里的链接不能充当导航，见 `test_walk_ignores_hidden_and_example_links` |
| 源码正常，独立包却无法启动 | 脚本相对自身找 `starter/`。核对[开发链接和展开后的包](#分发检查) | 在源码目录外也能预览和应用，见 `test_detached_skill`。该测试不验证已安装版本 |

定位导航错误时按报错的**起点文件**查来源。第一跳看 [starter/AGENTS.md](../starter/AGENTS.md)，第二跳看 [starter/tasks/todo.md](../starter/tasks/todo.md)。若是目标文件缺失，另查创建清单和实际副本。不要通过放宽检查来掩盖生成物的错误。

## 内容归属

| 需要改变的内容 | 在哪里改 | 一并核对 |
| --- | --- | --- |
| 初始化产生的四份文档 | [starter/](../starter/) | [脚本的 FILES](../scripts/project_memory.py)、模板内相对链接、[回归测试](../tests/test_project_memory.py) |
| 需要时手动选用的规格、决策与步骤 | [optional/](../optional/) | [用户入口](../README.md)中的用途。初始化不会复制这些文件 |
| 预览、应用、结构和路线检查 | [scripts/project_memory.py](../scripts/project_memory.py) | [接入指南](cross-project-reuse.md)、测试和 Skill 操作说明 |
| 从用户入口复验仓库与生成物 | [工作流测试](../tests/test_workflows.py) | 通过命令行验证，对照[开发与验证](../README.md#开发与验证)。[测试包入口](../tests/__init__.py)让根目录默认发现这些用例 |
| 触发范围、执行步骤和展示名称 | [SKILL.md](../skills/w-project-memory/SKILL.md)、[openai.yaml](../skills/w-project-memory/agents/openai.yaml) | 技能名、脚本路径、独立包和技能库注册 |
| 技术取舍与特定工作流 | [选型依据](review.md)、[ICM 与 AGE 对照](icm-review.md)、[Matt 技能兼容](matt-pocock-review.md) | 保留可核对的引用和适用条件。操作方法放回接入指南 |
| 阶段任务与已验证范围 | [任务与复盘](../tasks/todo.md) | 持续有效的约定移入对应主文档，通用纠错经验见[项目教训](../tasks/lessons.md) |

## 行为约束

- 预览和检查只读。写入前重新核对目标和模板，逐项独占创建。遇到冲突停止并说明现场，不覆盖已有内容。
- 已有项目保留原文档的职责和权限。只把稳定结论写回项目，推测、提议和未验证项要明确标识。
- `check` 只看四份标准文件，`walk` 只核对指定路线，二者都不执行项目内容。测试通过只说明该版本在测试范围内的表现。发布状态以目标环境的证据为准。
- 对外文档保留可复现的条件、步骤和结论。使用合成数据，去除个人环境标识、私有链接、敏感日志和凭据。

## 分发检查

本仓库的 [技能开发目录](../skills/w-project-memory/)通过相对符号链接复用脚本、模板和许可。[wuxiy/skills 的独立包](https://github.com/wuxiy/skills/tree/main/skills/w-project-memory)保存展开后的普通文件。独立包能在只有自身目录的环境中运行，不依赖开发仓库的相对路径。

先运行[回归测试](../README.md#开发与验证)。需要比较两个仓库时，在模板仓库根目录设置 `SKILLS_REPO` 指向技能库绝对路径，然后运行以下只读对比。临时副本用于展开符号链接。

```sh
stage=$(mktemp -d)
cp -RL skills/w-project-memory "$stage/"
diff -ru "$SKILLS_REPO/skills/w-project-memory" "$stage/w-project-memory"
find "$SKILLS_REPO/skills/w-project-memory" -type l -print
```

内容一致时 `diff` 返回 0，独立包中没有符号链接时 `find` 无输出。存在差异时先检查本地修改和两端版本。只同步审核过的变更，保留独立许可，再到技能库验证注册和脱离源码目录后的运行结果。

## 验收与交接

涉及初始化时至少复验空目录、已有 README、已有文档、预览后现场改变和重复运行。文档变更要从仓库入口走到目标文件，并核对示例能否执行。涉及验收判断时可用[交接演练](handoff.md)补测反例。对外发布前复查实际差异及未跟踪文件。

交接时在[原任务](../tasks/todo.md)记录被测版本与本地差异、环境、输入、命令、实际命中及结果。失败时保留脱敏后的首个差异、受影响的对象和最短复验动作。仅检查过临时样本就只报告样本结果。拿不到报障现场时列明缺少的版本、文件和输出，不推断实际原因。
