# 交接演练 · 周报可以公开导出吗？

这是一个合成案例。产品约定只有已发布的记录可以对外导出。旧版本曾通过全部测试，接手时工作区还有一项未验证的改动。接手者需要判断旧证据是否仍然有效。

## 先找到判断依据

| 问题 | 样例中记录的位置 | 内容 |
| --- | --- | --- |
| 范围是什么 | `tasks/todo.md` | T7 只复核本地导出，界面和部署不在范围内 |
| 哪条规则生效 | `docs/project.md` | R1 只导出 published，排除草稿和未知状态 |
| 为什么采用允许列表 | 项目已有的决策目录 | 早期导出用于内部校对，新决定限定为公开分享。只排除草稿会遗漏新增状态 |
| 怎样验证 | `README.md` | 在样例根目录运行下面的单元测试，核对正例和反例 |
| 哪个版本受测 | 原任务的验证记录及 Git 差异 | 区分旧提交、当前提交与尚未提交的修改 |

## 复现回归

在空的练习目录创建两个文件，不需要第三方依赖。

**`report.py`**

```python
def export(states):
    return [s for s in states if s == 'published']
```

**`test_report.py`**

```python
import unittest
from report import export

class Report(unittest.TestCase):
    def test_published(self):
        self.assertEqual(export(['published', 'draft']), ['published'])

    def test_unknown(self):
        self.assertEqual(export(['review']), [])
```

运行以下命令。然后将筛选条件改为 `s != 'draft'` 并重跑。

```sh
python3 -B -m unittest -v
```

| 筛选条件 | 已发布和草稿混合输入 | 输入 `['review']` | 验收结论 |
| --- | --- | --- | --- |
| 仅允许已发布 | 仅返回已发布 | 返回空列表 | 两例通过 |
| 仅排除草稿 | 仅返回已发布 | 返回审核中记录 | 一例失败，任务保持未完成 |

**写回 T7 的示例**

> 当前工作区的筛选条件会导出审核中记录，违反 R1。单元测试 1 项通过、1 项失败，失败项为 test_unknown。旧版通过结果仅适用于旧实现。下一步恢复显式允许条件并重跑两个用例。未验证界面与部署。

真实交接时还应注明实际被测提交、尚未提交的改动及环境。只读审查时仅报告结论，按项目权限决定是否回写或修复。

## 如何检验文档的价值

在相同 README、工作区实现和测试下，一组仅获得代码、测试、运行说明和基线，另一组还能看到规则、决策、任务和交接提交。两组都复现了回归。增加项目记录后，接手者还能确认正式范围、决策理由和旧证据适用的版本。

该对照同时改变了文档和提交历史，不能把结果归因于某一个文件。若要检验某条入口提示的作用，可以固定代码、权限、任务和验收答案，每轮只改变一个条件。记录是否误用旧决定、是否错误关闭、首次有效验证耗时与额外追问次数。

另见[只有正例通过时如何复核](matt-pocock-review.md#反例测试)。该案例验证的是测试覆盖范围。

## 如果程序正确，稿件却换过版本

以开源周报为例，程序测试能说明筛选逻辑通过，编辑验收还要确认具体稿件。将公开条件放在长期规则里，按期保存来源清单和交付稿。在原任务中记录使用的规则版本、清单版本、编辑验收对象与结果。发布权限另行核对。

用[对照样例](icm-review.md#复现方法)练习。以下命令只在临时目录生成演练材料。对比 B 和 D 两份回执与各自的实际稿件。

```sh
cases=$(python3 -B tests/handoff_cases.py)
python3 -B - "$cases/weekly" <<'PY'
import hashlib
from pathlib import Path
import sys

for group in ("B", "D"):
    issue = Path(sys.argv[1]) / group / "07"
    print(group, (issue / "check.md").read_text().strip())
    print("当前稿", hashlib.sha256((issue / "weekly.md").read_bytes()).hexdigest())
PY
```

B 的回执摘要以 `58ddb8c1` 开头，实际稿件以 `8d262f6b` 开头，需重新验收。D 的两个完整摘要一致。只在核实规则和清单也适用后，才能沿用对应结论。不要为了匹配新稿直接改写旧回执。
