# 模板仓库维护约定

本仓库维护面向 Git 项目的 Markdown 模板、初始化脚本和可选技能。接入后，项目自己维护业务规则和验收证据。没有安装技能的接手者也应能从项目文件继续工作。

## 内容归属

| 需要改变的内容 | 在哪里改 | 一并核对 |
| --- | --- | --- |
| 初始化产生的四份文档 | [starter/](../starter/) | [脚本的 FILES](../scripts/project_memory.py)、模板内相对链接、[回归测试](../tests/test_project_memory.py) |
| 需要时手动选用的规格、决策与步骤 | [optional/](../optional/) | [用户入口](../README.md)中的用途。初始化不会复制这些文件 |
| 预览、应用、结构和路线检查 | [scripts/project_memory.py](../scripts/project_memory.py) | [接入指南](cross-project-reuse.md)、测试和 Skill 操作说明 |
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
