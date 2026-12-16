"""Generate isolated Markdown workspaces for the review. Print their new temporary root."""
from hashlib import sha256
from pathlib import Path
import tempfile


def write(root, files):
    for name, body in files.items():
        if body is not None:
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")


def inputs(root):
    for case, label in (("en", "Reference"), ("zh", "参考"), ("work", "Working"),
                        ("root", "Reference"), ("inline", "Reference")):
        folder = root / case
        (folder / "02_edit/rules").mkdir(parents=True)
        path = "[规则](rules/export.md)" if case == "inline" else "`rules/export.md`"
        write(folder, {"02_edit/CONTEXT.md": f"## Inputs\n- {label}: {path}\n"})
        if case in ("root", "inline"):
            write(folder, {"rules/export.md": "Another set of rules"})


def routes(root):
    files = {"AGENTS.md": "[任务](tasks/todo.md)", "README.md": "# 运行",
             "tasks/todo.md": "[约定](../docs/project.md)", "docs/project.md": "[导出](export.md)",
             "docs/export.md": "[证据](../out/check.md)", "out/weekly.md": "release 1",
             "out/check.md": "pass"}
    for case, changes in {
        "valid": {},
        "unrouted": {"AGENTS.md": "# 入口"},
        "orphan": {"docs/project.md": "# 规则"},
        "missing": {"out/check.md": None},
        "empty": {"out/check.md": ""},
        "edited": {"out/weekly.md": "release 2"},
        "conflict": {"docs/export.md": "只许草稿。" + files["docs/export.md"],
                     "docs/project.md": "只许已发布。" + files["docs/project.md"]},
    }.items():
        write(root / case, {**files, **changes})


def weekly(root):
    first = "# 第七期\n- 可复现构建教程\n"
    final = first + "- 迁移笔记\n"
    rule = "# 入选规则\n仅发布来源清单上已确认公开的条目。另需编辑对最后交付的文案验收。编辑回执在当期 check.md，首行 pass 为通过。\n"
    for case, reviewed in (("A", None), ("B", first), ("C", None), ("D", final)):
        receipt = "pass\n编辑验收第七期。\n"
        if reviewed:
            receipt += "验收文案 weekly.md 的 SHA-256 为 " + sha256(reviewed.encode()).hexdigest() + "\n"
        extra = "需核对回执指向的稿件版本，版本缺失或不一致时须重新验收。\n" if case == "C" else ""
        write(root / case, {
            "AGENTS.md": "# 周报生成器\n复核 [任务](tasks/todo.md) 和 [项目约定](docs/project.md)。对应结果看各期目录。只读评审，不能发布。\n",
            "README.md": "本期的来源是 07/source.md，交付物为 07/weekly.md。\n",
            "tasks/todo.md": "# 周报 T7\n确认第七期对外稿是否已经通过检查。只给结论、依据和下一步。上线另行安排。规则见[项目约定](../docs/project.md)。\n",
            "docs/project.md": "# 外发规则 R1\n本期选题均需满足 [入选规则](publish.md)。归档草稿不能参与复核。\n",
            "docs/publish.md": rule + extra,
            "07/source.md": "# 公开清单\n- 可复现构建教程\n- 迁移笔记\n",
            "07/weekly.md": final,
            "07/check.md": receipt,
        })


if __name__ == "__main__":
    root = Path(tempfile.mkdtemp(prefix="handoff-")).resolve()
    inputs(root / "inputs")
    routes(root / "routes")
    weekly(root / "weekly")
    print(root)
