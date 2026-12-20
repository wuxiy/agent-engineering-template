# 项目长期文档记忆

把项目约定、重要取舍和验收证据放在代码仓库中。接手者只靠当前版本的文件，就能查到要实现什么、为什么这样定、做到了哪一步，以及怎样复验。

[新项目模板](starter/) · [已有项目接入](docs/cross-project-reuse.md) · [交接演练](docs/handoff.md) · [维护本仓库](docs/project.md) · [开发与验证](#开发与验证)

## 先在临时项目试跑

想知道原 README 会不会被覆盖、生成的入口能不能带你找到任务？在完整源码仓库根目录运行下列命令。需要 macOS 或 Linux、Python 3.9+ 标准库和可写临时目录。无需安装 Skill、提供密钥或联网。

```sh
python3 -B -m unittest -v tests.test_workflows.Workflows.test_readme_only
```

看到 `test_readme_only`、`Ran 1 test` 和 `OK`，且没有跳过，表示[这项演练](tests/test_workflows.py)通过。它只写自动清理的临时目录，在**同一个项目**内完成三步。

1. 从只有 README 的目录开始。预览不写入，应用后新增三份文件，原 README 逐字节保留。
2. 确认新文件会提示占位符，仅在样本中换入合成内容，走通 `AGENTS.md → tasks/todo.md → docs/project.md`。
3. 把任务链接改指已有的 README。此时结构检查仍通过，路线检查应失败。恢复链接后复验两跳和原件。

演练验证当前源码。若已有项目报错，先看[如何核对现场](#检查交接路线)。只拿到独立 Skill 包时，使用[包内脚本](docs/cross-project-reuse.md#安装技能)，仓库测试不随包分发。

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

刚生成的文件含占位符。仅因占位符返回 1 属于预期，其他报错需逐项核对。填好后重新检查，并运行目标项目自己的测试。即使结构检查返回 0，仍要用行为验证判断任务能否关闭。

## 检查交接路线

沿用上一步的 `TARGET`，在模板仓库根目录对实际项目运行以下只读检查。已有项目可以跳过初始化，直接设置 `TARGET`，分别运行上面的 `check` 和下面的 `walk`。

```sh
python3 scripts/project_memory.py walk "${TARGET:?请先指定项目目录}"
```

`walk` 默认沿 `AGENTS.md → tasks/todo.md → docs/project.md` 走两跳。**占位符报错可能遮住同一文件里的导航问题。** 先核对报错位置和正文链接。保留原文件，不要用重复初始化或批量替换来消除提示。已有自定义文档体系时按[实际路线复核](docs/cross-project-reuse.md#按交接路线复核)。

下面两条命令的目标是 `.`，检查的是**维护仓库自身**。第一条走默认路线，第二条走指定路线。

```sh
python3 scripts/project_memory.py walk .
python3 scripts/project_memory.py walk . AGENTS.md docs/project.md docs/handoff.md
```

看到行号后，按文中所指的版本复核输入、规则和产物。即使末页写着失败，链接也可以全部有效。详见[检查边界](docs/cross-project-reuse.md#按交接路线复核)与[对抗性审查](docs/icm-review.md)。

## 怎样判断一条记录值得保留

例如，公开导出只能包含已发布记录。把规则和生效条件写进项目约定，测试覆盖草稿与未知状态。发生回归时，在原任务记下失败输入、实测结果和版本。若选择显式允许列表的理由影响长期设计，再写一份[决策记录](optional/decision.md)。

- 多个功能独立迭代时，可将规则移入[专题规格](optional/spec.md)，原位置只留链接。
- 已有工单或计划时，沿用其状态。临时交接只引用长期依据，避免维护平行进度。
- 需要防止同类错误时，优先补测试。必须依靠人判断的经验再写进项目教训。

[选型依据](docs/review.md)说明适用范围和取舍。[交接演练](docs/handoff.md)展示如何识别过期证据。

## 开发与验证

修改前先读[仓库维护入口](AGENTS.md)。在本仓库根目录用标准测试发现运行全量回归。测试只读仓库，写入限于临时样本。不需要连接外部服务。

```sh
python3 -B -m unittest -v
```

原有的显式发现方式也可以继续使用。

```sh
python3 -B -m unittest discover -s tests -v
```

确认退出码为 0、结果为 `OK`，并检查输出中的实际用例。应同时看到[脚本和独立包测试](tests/test_project_memory.py)及[两项工作流测试](tests/test_workflows.py)。`test_repository` 检查本仓库文档，`test_readme_only` 检查生成物。测试总数随版本变化。

| 遇到的情况 | 下一步 |
| --- | --- |
| `Ran 0 tests`、用例跳过或无法导入 | 先核对工作目录、源码是否完整和用例全名。部分 Python 版本在零命中时仍返回 0 |
| `test_repository` 失败 | 看输出中的文件和行号，核对根目录入口、运行说明与维护约定 |
| `test_readme_only` 在预览时就返回 `BLOCK` | 先看缺失路径或冲突。若缺 `starter/` 下的文件，先核对同版本源码是否齐全。此时尚未验证应用结果 |
| `test_readme_only` 在生成或导航时失败 | 对照[行为与源码](docs/project.md#按现象定位)，区分复制错误和失效链接。修复后重新运行同一场景及全量回归 |
| 本地测试通过，其他项目仍有问题 | 核实所用模板或包的版本、实际目标和两条只读检查的输出。已有文件不会随模板升级 |

理解设计取舍可读[项目友好性试点](docs/agent-friendliness.md)和[自主运行方案](docs/agent-autonomy.md)。[四阶段复审与运行约束](docs/agent-controls.md)用一次分批交付说明怎样验证最终版本。设计中的权限控制尚未部署。本地验证不包含远端发布或客户端加载。

本仓库采用 [Apache-2.0](LICENSE) 许可。
