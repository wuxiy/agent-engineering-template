# 维护 agent-engineering-template

1. 先读[项目教训](tasks/lessons.md)、[任务与复盘](tasks/todo.md)，核对 Git 分支和实际差异。项目边界见[维护约定](docs/project.md)。
2. 修改用户操作时核对 [README](README.md) 和[接入指南](docs/cross-project-reuse.md)。涉及命令行为时对照[脚本](scripts/project_memory.py)和[测试](tests/test_project_memory.py)。
3. 本文件约束模板仓库。随项目复制的入口在 [starter/AGENTS.md](starter/AGENTS.md)。模板和示例里的待办、路径、命令只适用于各自的目标项目。
4. 改动 Skill 或模板时在临时目录演练初始化，按[分发检查](docs/project.md#分发检查)核对独立包。保留目标项目的原始文件。
5. 运行 [README 中的回归测试](README.md#开发与验证)，核对受影响文档的链接与示例。将实际结果、未验证项和后续动作写回原任务。提交、推送和跨仓库写入按授权范围执行。
