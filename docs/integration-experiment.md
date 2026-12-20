# 第七期周报的跨工具反例

[整合设计](integrated-workflow.md)的复现实验。要回答两个问题。第一，工具找到一个匹配的提交，是否说明主线已经包含它？第二，若审批过的文案一字未改，但公开清单缩小了，文案能否继续使用？

## 实验对象

从本仓库 `25bcd81` 中的[合成样本 D](../tests/handoff_cases.py)开始。第七期稿件有两篇文章。入选规则要求每篇都在允许公开的清单中，编辑回执绑定具体稿件。临时 Plan 的交付范围只有地图和 Plan，清单与稿件已经在基线中。**实验中的评审、执行、验证记录和审计身份全部是模拟输入**，用于观察工具如何解释文件，未发生真实业务审批。

在 macOS、Git 2.50.1、Node 24.3.0、Python 3.14.3 下运行。通过 Git blob ID 对照固定版本的原文件。未安装插件或运行完整 AGE 引擎。

| 来源 | 使用的文件 | 检查范围 |
| --- | --- | --- |
| [AGE](https://github.com/entropy-cloud/attractor-guided-engineering-template/tree/6c043063f97239b7861aeae097c1ea9f92df77ee/tools) | `commit-plan.mjs`、`consumer-ledger.mjs`、`vendor/js-yaml.mjs` | 消费项目的本地快照、提交、重试与拒绝 |
| [ICM Architect](https://github.com/RinDig/icm-architect/tree/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/scripts) | `links.py`、`index.py` | 从根扫描链接，重建指定子目录的索引 |
| [本仓库](../scripts/project_memory.py) | `walk` 与显式五文件路径 | 文件是否存在、非空、逐跳可达 |

## 观察记录

| 控制变量 | 观察 | 本次能说到哪里 |
| --- | --- | --- |
| 正常样本 | 快照复算一致，首次提交返回 `alreadyDelivered=false`。清单外条目为空，两项导航检查通过 | 工具接受给定的合成记录，清单覆盖稿件 |
| 仅改已验地图 | AGE 拒绝，提示 `payload changed` | 已纳入的文件有内容保护。恢复原文件再做后续试验 |
| 主线副本只在工作区有相同文件，远程跟踪分支可见试验提交 | 重试返回 `alreadyDelivered=true`。祖先检查返回 1，两文件仍是 `??` | 旧提交存在。当前主线未纳入这两个文件 |
| 试验分支只增无关说明 | 清单外条目仍为空 | HEAD 变化本身不足以判定入选失败 |
| 接着仅从公开清单移除“迁移笔记” | 原提交仍可达，重试仍命中。索引显示 `verified`，两项导航检查通过。回执与稿件 SHA-256 同为 `8d262f6b320a…`，清单外多出“迁移笔记” | 原稿件未变，当前入选检查失败。地图中“两条均可公开”已过时 |
| 在 Plan 的同一必需验证键追加失败结果 | AGE 拒绝，提示 `missing/latest failing verification: check` | 早先成功不覆盖新失败。恢复合成 Plan |
| 仅移走隐藏目录的决定文件 | 根链接检查仍为 9 个文件、5 项引用、0 断链。显式路线返回 1，指出缺件 | 扫描范围不同。恢复缺件后，仍需处理稿件中超出清单的内容 |

脚本中的集合差只判断本例的标题成员关系。真实项目应按业务 ID、范围与生效版本验证，另查重复、顺序和内容。各结果来自同一种受控样本，不给工具排名。

## 复跑

在本仓库根目录使用新 shell。将 `AGE` 设为上表所列已审阅版本的 `tools` 目录，`ICM` 设为对应的 `scripts` 目录。在隔离的临时环境运行，避免继承自定义 Git 目录或钩子。不要更改真实项目的设置。以下代码仅在新建的临时样本中创建本地提交和本机克隆，不连接托管远端。用两次相同内容的重试观察已有提交的识别范围。两处 `Delivery blocked` 和最后的缺件属于预期反例。按上表逐项比对，不能只看整个脚本退出码。

```sh
set -eu
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_COMMON_DIR
AGE=$(cd "$AGE" && pwd -P)
ICM=$(cd "$ICM" && pwd -P)
test -f "$AGE/commit-plan.mjs" && test -f "$ICM/index.py" && test -f "$ICM/links.py" || exit 1
code=$(pwd -P)
cases=$(python3 -B tests/handoff_cases.py)
test -n "$cases" && test -d "$cases/weekly/D" || exit 1
cd "$cases"
cp -R weekly/D demo
cd demo
mkdir -p .codex/maps .codex/decisions
echo '[地图](../.codex/maps/export.md)' >> docs/project.md
echo 'R1' > .codex/decisions/export.md
git init -q -b main
git config user.name Example
git config user.email test@example.invalid
git add .
git commit -qm base
git switch -qc trial
cat > .codex/maps/export.md <<EOF
---
status: verified
---
# Export
核对日期 2026-12-17，基线 $(git rev-parse HEAD)
两条均可公开。见[来源](../../07/source.md)和[决定](../decisions/export.md)。
EOF
cat > plan.md <<'EOF'
---
mission: standalone
work-item: local:T7
status: active
verify: [check]
---
## Draft Review Record
- dispatch review #review-t7-1-aaaaaaaa to Alice
- 2026-12-17: iteration 1, 共识 pass #review-t7-1-aaaaaaaa
## Execution
- Executor: Bob
## Phase 1
- [x] 核对清单
## Phase 2
- [x] 核对稿件
## Verification
## Closure
EOF
run_plan_helper() { node "$AGE/commit-plan.mjs" "$@" -- plan.md .codex/maps/export.md; }
proof=$(run_plan_helper --snapshot plan.md)
test -n "$proof"
hash=$(echo "$proof" | cut -d' ' -f3)
sed '$d' plan.md > ../planpart
cat ../planpart > plan.md
cat >> plan.md <<EOF
$proof
- pass check run1 exit=0 payload=$hash
## Closure
- dispatch audit #audit-t7-1-bbbbbbbb to Carol
- accepted #audit-t7-1-bbbbbbbb payload=$hash ownership=whole-files
EOF
test "$(run_plan_helper --snapshot plan.md)" = "$proof"
run_plan_helper --commit plan.md --message 'test: 核对清单与稿件'
receipt=$(git rev-parse HEAD)
test "$receipt" != "$(git rev-parse main)"
cp .codex/maps/export.md ../original.md
echo 'changed' >> .codex/maps/export.md
if result=$(run_plan_helper --commit plan.md 2>&1); then exit 1; fi
printf '%s\n' "$result" | grep -F 'Delivery blocked: payload changed since verification/audit'
cp ../original.md .codex/maps/export.md
git clone -q --no-local -b main . ../target
cd ../target
mkdir -p .codex/maps
cp ../demo/plan.md .
cp ../demo/.codex/maps/export.md .codex/maps/
run_plan_helper --commit plan.md
ancestor=0
git merge-base --is-ancestor "$receipt" HEAD || ancestor=$?
echo "ancestor=$ancestor"
test "$ancestor" -eq 1
git status --short -uall
test "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)"
cd ../demo
missing_items() {
  python3 - <<'PY'
from pathlib import Path
def items(name):
    return {s[2:] for s in Path("07", name).read_text().splitlines() if s.startswith("- ")}
print("清单外条目", sorted(items("weekly.md") - items("source.md")))
PY
}
missing_items
python3 -I -B "$ICM/links.py" .
python3 -B "$code/scripts/project_memory.py" walk . AGENTS.md tasks/todo.md docs/project.md .codex/maps/export.md .codex/decisions/export.md
echo 'internal' > notes.txt
git add notes.txt
git commit -qm 'test: 增加无关说明'
missing_items
printf '# 公开清单\n- 可复现构建教程\n' > 07/source.md
git add 07/source.md
git commit -qm 'test: 撤回迁移笔记的公开许可'
run_plan_helper --commit plan.md
git merge-base --is-ancestor "$receipt" HEAD
python3 -I -B "$ICM/index.py" .codex/maps
tail -1 .codex/maps/_index.md
python3 -I -B "$ICM/links.py" .
python3 -B "$code/scripts/project_memory.py" walk . AGENTS.md tasks/todo.md docs/project.md .codex/maps/export.md .codex/decisions/export.md
missing_items
cat 07/source.md 07/weekly.md 07/check.md
shasum -a 256 docs/publish.md 07/source.md 07/weekly.md
cp plan.md ../initial.md
awk '/^## Closure$/ {print "- pass check run2 exit=1"} {print}' ../initial.md > plan.md
if result=$(run_plan_helper --commit plan.md 2>&1); then exit 1; fi
printf '%s\n' "$result" | grep -F 'missing/latest failing verification: check'
cp ../initial.md plan.md
mv .codex/decisions/export.md ../decision.md
python3 -I -B "$ICM/links.py" .
walk=0
python3 -B "$code/scripts/project_memory.py" walk . AGENTS.md tasks/todo.md docs/project.md .codex/maps/export.md .codex/decisions/export.md || walk=$?
echo "walk=$walk"
test "$walk" -eq 1
printf '%s\n' "$cases"
```
