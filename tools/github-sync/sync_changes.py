"""Push only what changed since the last commit: new items, renamed or re-parented items, edited issue texts, Project values.

Compares backlog/scored.json and backlog/sprint-plan.json with their versions in git HEAD. New items get the next free
issue number (appended after the existing ones). Dry run by default; --apply writes.

    python sync_changes.py --owner <user> --repo <repo> [--rename NEWID=OLDID ...] [--apply]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gh  # noqa: E402
import sync_issues as si  # noqa: E402
import sync_project as sp  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent


def head_json(path):
    out = subprocess.run(["git", "-C", str(ROOT), "show", "HEAD:" + path], capture_output=True, text=True, encoding="utf-8")
    if out.returncode:
        raise SystemExit("không đọc được %s ở HEAD: %s" % (path, out.stderr.strip()))
    return json.loads(out.stdout)


def number_all(rows, mp):
    """Existing items keep their number; new items take the next free ones in plan order."""
    nxt = max(v["number"] for v in mp.values()) + 1
    numbers = {}
    for row in rows:
        if row[0] in mp:
            numbers[row[0]] = mp[row[0]]["number"]
        else:
            numbers[row[0]] = nxt
            nxt += 1
    return numbers


def create_new(rows, docs, numbers, mp, owner, repo, map_path, dry):
    for row in rows:
        item_id, kind, item, epic, parent = row
        if item_id in mp:
            continue
        title, body, labels = si.build_text(docs, numbers, row)
        print("mục mới: %s -> #%d (%s)" % (item_id, numbers[item_id], kind))
        if dry:
            continue
        res = gh.rest("POST", "/repos/%s/%s/issues" % (owner, repo), {"title": title, "body": body, "labels": labels}, throttle=si.CREATE_THROTTLE)
        if res["number"] != numbers[item_id]:
            raise gh.GhError("%s nhận số #%d thay vì #%d" % (item_id, res["number"], numbers[item_id]))
        gh.rest("POST", "/repos/%s/%s/issues/%d/sub_issues" % (owner, repo, numbers[parent]), {"sub_issue_id": res["id"]}, throttle=si.LINK_THROTTLE)
        mp[item_id] = {"number": res["number"], "id": res["id"], "node_id": res["node_id"], "url": res["html_url"], "linked": True, "parent": parent}
        si.save_map(map_path, mp)


def edit_existing(rows_new, docs_new, numbers_new, docs_old, numbers_old, mp, old_of, owner, repo, dry):
    """Edit text, labels and parent link of items whose content, kind or parent changed."""
    old_by_id = {r[0]: r for r in si.creation_plan(docs_old)}
    changed = 0
    for row in rows_new:
        item_id = row[0]
        old_row = old_by_id.get(old_of.get(item_id, item_id))
        if old_row is None or item_id not in mp:
            continue
        new_title, new_body, new_labels = si.build_text(docs_new, numbers_new, row)
        old_title, old_body, old_labels = si.build_text(docs_old, numbers_old, old_row)
        moved = (row[1], row[4]) != (old_row[1], old_row[4])
        if (new_title, new_body, new_labels) == (old_title, old_body, old_labels) and not moved:
            continue
        changed += 1
        no = mp[item_id]["number"]
        print("sửa: %s (#%d)%s" % (item_id, no, " [đổi loại/cha: %s/%s -> %s/%s]" % (old_row[1], old_row[4], row[1], row[4]) if moved else ""))
        if dry:
            continue
        gh.rest("PATCH", "/repos/%s/%s/issues/%d" % (owner, repo, no), {"title": new_title, "body": new_body, "labels": new_labels}, throttle=si.LINK_THROTTLE)
        if moved and row[4] != old_row[4]:
            gh.rest("POST", "/repos/%s/%s/issues/%d/sub_issues" % (owner, repo, numbers_new[row[4]]),
                    {"sub_issue_id": mp[item_id]["id"], "replace_parent": True}, throttle=si.LINK_THROTTLE)
            mp[item_id]["parent"] = row[4]
    print("issue sửa: %d" % changed)


def project_rows(docs, plan, mp, fields, state):
    present = {row[0] for row in si.creation_plan(docs)}
    return {r[0]: r[1] for r in sp.build_rows(docs, {k: v for k, v in mp.items() if k in present}, plan, fields, state)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--rename", action="append", default=[], help="NEWID=OLDID for an item whose code changed")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    dry = not args.apply
    map_path, state_path = ROOT / "backlog/github-map.json", ROOT / "backlog/github-project.json"
    mp_old = si.load_map(map_path)  # keyed by the codes used in HEAD
    old_of = dict(pair.split("=", 1) for pair in args.rename)  # new code -> old code
    mp = {k: v for k, v in mp_old.items() if k not in old_of.values()}
    for new, old in old_of.items():
        mp[new] = mp_old[old]
    docs_new = json.loads((ROOT / "backlog/scored.json").read_text(encoding="utf-8"))
    plan_new = json.loads((ROOT / "backlog/sprint-plan.json").read_text(encoding="utf-8"))
    docs_old, plan_old = head_json("backlog/scored.json"), head_json("backlog/sprint-plan.json")
    state = json.loads(state_path.read_text(encoding="utf-8"))
    print("CHẠY THỬ (không ghi gì)" if dry else "ÁP DỤNG THẬT")

    rows_new = si.creation_plan(docs_new)
    numbers_new = number_all(rows_new, mp)
    numbers_old = {k: v["number"] for k, v in mp_old.items()}
    create_new(rows_new, docs_new, numbers_new, mp, args.owner, args.repo, map_path, dry)
    edit_existing(rows_new, docs_new, numbers_new, docs_old, numbers_old, mp, old_of, args.owner, args.repo, dry)
    if dry:
        print("(giá trị Project được so sánh khi chạy thật)")
        return
    si.save_map(map_path, mp)

    fields = sp.field_list(args.owner, state["number"])
    sp.add_items(state, mp, dry)
    si.save_map(map_path, mp)
    new_rows = project_rows(docs_new, plan_new, mp, fields, state)
    old_rows = project_rows(docs_old, plan_old, mp_old, fields, state)  # keyed by project item id, same ids as new
    rows = [(item, vals) for item, vals in new_rows.items() if old_rows.get(item) != vals]
    print("mục Project đổi giá trị: %d" % len(rows))
    sp.write_values(state, fields, rows, dry)


if __name__ == "__main__":
    main()
