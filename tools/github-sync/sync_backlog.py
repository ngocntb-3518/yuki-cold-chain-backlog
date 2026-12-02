"""Push the scored backlog to GitHub: repo -> labels -> issue tree -> dependency text -> Project fields and values.

Dry run by default (no network writes). Pass --apply to create things. Safe to re-run: progress is kept in
backlog/github-map.json and backlog/github-project.json.

    python sync_backlog.py --owner <user> --repo <repo> --project-title "<title>" [--apply] [--steps repo,issues,project]
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_issues as si  # noqa: E402
import sync_project as sp  # noqa: E402

DESCRIPTION = "Backlog Product B (kho lạnh): epic, issue, sub-issue, ước lượng SWP và báo cáo tiến độ mẫu. Trạng thái trên Project là giả lập."
README = ("Backlog break từ bộ thiết kế LAB-4 của Product B. Mỗi issue có SWP (Scope × Complexity) và giờ ước lượng; "
          "Iteration là kế hoạch sprint giả định; trạng thái của Sprint 1 là giả lập cho báo cáo tiến độ mẫu, không phải tiến độ thật.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--project-title", required=True)
    ap.add_argument("--root", default=".", help="repo root that holds backlog/")
    ap.add_argument("--steps", default="repo,issues,project")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    dry, steps, root = not args.apply, set(args.steps.split(",")), Path(args.root)
    docs = json.loads((root / "backlog/scored.json").read_text(encoding="utf-8"))
    plan = json.loads((root / "backlog/sprint-plan.json").read_text(encoding="utf-8"))
    map_path, state_path = root / "backlog/github-map.json", root / "backlog/github-project.json"
    epics = [d["epic"] for d in docs]
    print("CHẠY THỬ (không ghi gì)" if dry else "ÁP DỤNG THẬT")

    if "repo" in steps:
        si.ensure_repo(args.owner, args.repo, DESCRIPTION, dry)
        si.ensure_labels(args.owner, args.repo, epics, dry)
    mp = si.load_map(map_path)
    if "issues" in steps:
        mp = si.create_tree(docs, args.owner, args.repo, map_path, dry)
    if steps & {"project-setup", "project"}:  # project-setup = project + fields only; project = also items and values
        people = [p for group in plan["team"].values() for p in group]
        state = sp.ensure_project(args.owner, args.project_title, DESCRIPTION, README, state_path, dry)
        fields = sp.ensure_fields(args.owner, state, epics, people, plan["sprints"], dry)
    if "project" in steps:
        sp.add_items(state, mp, dry)
        if not dry:
            si.save_map(map_path, mp)
            rows = sp.build_rows(docs, mp, plan, fields, state)
            sp.write_values(state, fields, rows, dry)
    print("xong")


if __name__ == "__main__":
    main()
