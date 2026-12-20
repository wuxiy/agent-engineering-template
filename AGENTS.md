# 维护 agent-engineering-template

先读[项目教训](tasks/lessons.md)和[当前任务](tasks/todo.md)。核对分支、提交、暂存与未暂存差异及新文件，保留已有工作。源码快照缺 Git 信息时注明版本依据。

本文件只约束维护仓库。新项目复制 [starter/AGENTS.md](starter/AGENTS.md)。模板和示例里的待办、命令与路径只适用于各自的目标项目。

| 要做什么 | 从哪里开始 | 如何判断 |
| --- | --- | --- |
| 排查初始化、原件保留或导航 | [同一临时项目的演练](README.md#先在临时项目试跑) → [按现象定位](docs/project.md#按现象定位) | 核对生成物。报障现场另做[只读复核](docs/cross-project-reuse.md#按交接路线复核)，保留原件 |
| 修改命令或用户操作 | [维护约定](docs/project.md) → [脚本](scripts/project_memory.py)和[测试](tests/test_project_memory.py) | 同步核对 [README](README.md) 与[接入指南](docs/cross-project-reuse.md) |
| 改模板或 Skill | [内容归属](docs/project.md#内容归属) | 在临时目录演练初始化，按[分发检查](docs/project.md#分发检查)核对独立包 |

交回前跑[回归测试](README.md#开发与验证)，核对受影响的链接和示例。把被测版本、实际结果、未验证项及下一步写回原任务。提交、推送和跨仓库写入按授权范围执行。
