# 项目长期文档记忆

把项目约定、重要取舍和验收证据放在代码仓库中。接手者只靠当前版本的文件，就能查到要实现什么、为什么这样定、做到了哪一步，以及怎样复验。

[新项目模板](starter/) · [已有项目接入](docs/cross-project-reuse.md) · [交接演练](docs/handoff.md) · [维护本仓库](docs/project.md)

## 选择使用方式

| 场景 | 建议 |
| --- | --- |
| 新项目或只有 README 的仓库 | 预览后生成缺少的模板，补上一条真实规则和对应测试。 |
| 已有代码、规范或任务系统 | 先查每项信息由哪个文件负责。见[存量接入](docs/cross-project-reuse.md#已有项目)和 [Matt Pocock 技能兼容说明](docs/matt-pocock-review.md)。 |
| 已采用 AGE | 保留原有上下文、权限和审查流程，按[职责对照](docs/cross-project-reuse.md#已有-age-项目)查漏。 |
| 继续一项工作 | [检查交接路线](#检查交接路线)，核对当前代码及上次被测版本。无需重复初始化。 |
| 多次执行同一流程 | 将长期规则和每轮产物分开。确实需要独立交接时再选用[步骤模板](optional/stage.md)。 |

### 用 Skill 操作

安装 [w-project-memory](docs/cross-project-reuse.md#安装技能) 后，按目标选择一条请求。

> 用 `$w-project-memory` 初始化当前项目，保留已有 README。先搭骨架，列出缺少依据的内容。

> 用 `$w-project-memory` 只读复核当前任务。列出有效规则、已验证范围、未通过的条件和下一步。

### 用命令行操作

在本仓库根目录运行，使用 Python 3.9+ 标准库，目标平台为 macOS 和 Linux。将 `TARGET` 设为**已经存在**的项目目录。第一步只预览。

```sh
TARGET="../my-new-project"
python3 scripts/project_memory.py init "$TARGET"
```

仅在目标和 `CREATE` 清单符合预期时，复制输出中 `--apply` 后面的完整摘要并执行以下两行。遇到 `REVIEW` 时转到[接入指南](docs/cross-project-reuse.md)，保留现有结构。

```sh
PREVIEW_DIGEST="替换为预览输出的摘要"
python3 scripts/project_memory.py init "$TARGET" --apply "$PREVIEW_DIGEST"
```

填写下面四份文件。没有依据的内容写明待核实的问题和所缺证据。

| 文件 | 首次填写 | 何时更新 |
| --- | --- | --- |
| [README.md](starter/README.md) | 运行条件、最小验证命令及预期现象 | 依赖或操作方式改变 |
| [AGENTS.md](starter/AGENTS.md) | 阅读入口、权限与禁改区域 | 路径、授权或协作约定改变 |
| [docs/project.md](starter/docs/project.md) | 项目目标、规则、模块边界及其依据 | 需求或设计被确认、撤回或取代 |
| [tasks/todo.md](starter/tasks/todo.md) | 当前目标、验收条件、证据和下一步 | 工作有进展、遇阻、交接或结束 |

```sh
python3 scripts/project_memory.py check "$TARGET"
```

刚生成的文件含占位符，返回 1 属于预期。填好后重新检查，并运行目标项目自己的测试。即使结构检查返回 0，仍要用行为验证判断任务能否关闭。

## 检查交接路线

删除一个链接后，指向的文档可能还在，接手者却找不到了。用 `walk` 检查入口是否依次链接到任务和项目约定。以下示例直接检查本仓库。

```sh
python3 scripts/project_memory.py walk .
python3 scripts/project_memory.py walk . AGENTS.md docs/project.md docs/handoff.md
```

第一条沿默认的 `AGENTS.md → tasks/todo.md → docs/project.md` 检查。第二条明确指定另一条路线。看到行号后，按文中所指的版本复核输入、规则和产物。即使末页写着失败，链接也可以全部有效。详见[检查边界](docs/cross-project-reuse.md#按交接路线复核)与[对抗性审查](docs/icm-review.md)。

## 怎样判断一条记录值得保留

例如，公开导出只能包含已发布记录。把规则和生效条件写进项目约定，测试覆盖草稿与未知状态。发生回归时，在原任务记下失败输入、实测结果和版本。若选择显式允许列表的理由影响长期设计，再写一份[决策记录](optional/decision.md)。

- 多个功能独立迭代时，可将规则移入[专题规格](optional/spec.md)，原位置只留链接。
- 已有工单或计划时，沿用其状态。临时交接只引用长期依据，避免维护平行进度。
- 需要防止同类错误时，优先补测试。必须依靠人判断的经验再写进项目教训。

[选型依据](docs/review.md)说明适用范围和取舍。[交接演练](docs/handoff.md)展示如何识别过期证据。

## 开发与验证

修改模板、脚本或分发包前，请阅读[仓库维护入口](AGENTS.md)。从本仓库根目录运行回归测试，测试只使用临时项目。

```sh
python3 -B -m unittest discover -s tests -v
```

本仓库采用 [Apache-2.0](LICENSE) 许可。
