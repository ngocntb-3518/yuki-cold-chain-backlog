"""Create the repo, labels and the epic -> issue -> sub-issue tree on GitHub.

Design for safe re-runs:
- In an empty repository the n-th created issue gets number n, so every issue number is computed up front from the
  creation order. Bodies are written once with final "#n" references (no second editing pass).
- Before creating, existing issues are read back; anything already there (same number and "[id]" title prefix) is reused,
  so a run interrupted after a successful POST never duplicates an issue.
- The sub-issue link is tracked per item and retried on the next run.
"""
import json
import re
from pathlib import Path

import gh
import issue_text as it

CREATE_THROTTLE = 8.0  # keeps issue creation below GitHub's ~500 content requests per hour
LINK_THROTTLE = 2.0


def load_map(path):
    p = Path(path)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def save_map(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def ensure_repo(owner, repo, description, dry):
    full = "%s/%s" % (owner, repo)
    try:
        gh.call(["repo", "view", full, "--json", "name"])
        print("repo đã có:", full)
        return
    except gh.GhError:
        pass
    print("tạo repo public:", full)
    if not dry:
        gh.call(["repo", "create", full, "--public", "--description", description])


def ensure_labels(owner, repo, epics, dry):
    wanted = dict(it.LABELS)
    for e in epics:
        wanted[it.epic_label(e["id"])] = ("ededed", "%s: %s" % (e["id"], e["title"]))
    print("nhãn:", len(wanted))
    if dry:
        return
    for name, (color, desc) in wanted.items():
        try:
            gh.rest("POST", "/repos/%s/%s/labels" % (owner, repo), {"name": name, "color": color, "description": desc[:100]}, throttle=0.5)
        except gh.GhError as err:
            if "already_exists" not in str(err) and "422" not in str(err):
                raise


def creation_plan(docs):
    """Ordered list of (item_id, kind, item, epic, parent_id) in creation order; numbers are index + 1."""
    plan = []
    for doc in docs:
        epic = doc["epic"]
        plan.append((epic["id"], "epic", epic, epic, None))
        for issue in doc["issues"]:
            plan.append((issue["id"], "issue", issue, epic, epic["id"]))
            for sub in issue.get("subs", []):
                plan.append((sub["id"], "sub-issue", sub, epic, issue["id"]))
    return plan


def _rollup(doc):
    leaf = [l for i in doc["issues"] for l in (i.get("subs") or [i])]
    return {"leaves": len(leaf), "swp": sum(l["swp"] for l in leaf), "hours": sum(l["hours"] for l in leaf)}


def _existing(owner, repo):
    """{number: title} of every issue already in the repo (open and closed)."""
    out = gh.call(["api", "--paginate", "/repos/%s/%s/issues?state=all&per_page=100" % (owner, repo)])
    chunks = out.replace("][", "]\n[").splitlines()
    found = {}
    for chunk in chunks:
        for row in json.loads(chunk):
            if "pull_request" not in row:
                found[row["number"]] = row["title"]
    return found


ID_IN_TEXT = re.compile(r"\bE\d\d-\d\d[a-z]?\b")


def linkify(body, numbers, own_id):
    """Append (#n) after item codes mentioned in prose; lines that already carry a #n reference are left alone."""
    def repl(m):
        code = m.group(0)
        return "%s (#%d)" % (code, numbers[code]) if code in numbers and code != own_id else code
    lines = []
    for line in body.splitlines():
        skip = line.startswith("- #") or line.startswith("**Epic") or "Thuộc issue" in line
        lines.append(line if skip else ID_IN_TEXT.sub(repl, line))
    return chr(10).join(lines)


def build_text(docs, numbers, plan_row):
    """Title, body and labels for one plan row, using the precomputed issue numbers."""
    item_id, kind, item, epic, parent = plan_row
    doc = next(d for d in docs if d["epic"]["id"] == epic["id"])
    if kind == "epic":
        return it.title_of(item_id, epic["title"]), it.epic_body(epic, _rollup(doc)), ["epic", it.epic_label(epic["id"])]
    deps = ["#%d — %s" % (numbers[d], d) for d in item.get("depends_on", []) if d in numbers]
    parent_ref = "#%d" % numbers[parent] if kind == "sub-issue" else None
    body = linkify(it.item_body(item, epic, kind, parent=parent_ref, depends=deps), numbers, item_id)
    return it.title_of(item_id, item["title"]), body, it.labels_for(kind, item, epic["id"])


def create_tree(docs, owner, repo, map_path, dry):
    plan = creation_plan(docs)
    numbers = {row[0]: i + 1 for i, row in enumerate(plan)}
    mp = load_map(map_path)
    existing = {} if dry else _existing(owner, repo)
    if existing and set(existing) - set(numbers.values()):
        raise gh.GhError("repo có issue ngoài kế hoạch; dùng repo trống để số issue khớp")
    created = 0
    for item_id, kind, item, epic, parent in plan:
        number = numbers[item_id]
        title, body, labels = build_text(docs, numbers, (item_id, kind, item, epic, parent))
        entry = mp.get(item_id)
        if entry is None and number in existing:
            if not existing[number].startswith("[%s]" % item_id):
                raise gh.GhError("issue #%d không phải %s (%s)" % (number, item_id, existing[number][:60]))
            entry = mp[item_id] = {"number": number, "id": None, "node_id": None, "url": None, "linked": parent is None}
        if entry is None:
            if dry:
                created += 1
                continue
            if existing and number != max(existing) + 1:
                raise gh.GhError("thứ tự số issue bị lệch ở %s (kỳ vọng #%d)" % (item_id, number))
            res = gh.rest("POST", "/repos/%s/%s/issues" % (owner, repo), {"title": title, "body": body, "labels": labels}, throttle=CREATE_THROTTLE)
            if res["number"] != number:
                raise gh.GhError("%s nhận số #%d thay vì #%d; dừng để tránh sai liên kết" % (item_id, res["number"], number))
            existing[number] = title
            entry = mp[item_id] = {"number": number, "id": res["id"], "node_id": res["node_id"], "url": res["html_url"], "linked": parent is None}
            save_map(map_path, mp)
            created += 1
        if entry.get("id") is None and not dry:  # reused issue: fetch ids once
            res = gh.rest("GET", "/repos/%s/%s/issues/%d" % (owner, repo, number))
            entry.update({"id": res["id"], "node_id": res["node_id"], "url": res["html_url"]})
            save_map(map_path, mp)
    for item_id, kind, item, epic, parent in plan:  # links after every issue exists
        entry = mp.get(item_id)
        if parent and entry and not entry.get("linked") and not dry:
            gh.rest("POST", "/repos/%s/%s/issues/%d/sub_issues" % (owner, repo, mp[parent]["number"]), {"sub_issue_id": entry["id"]}, throttle=LINK_THROTTLE)
            entry["linked"] = True
            entry["parent"] = parent
            save_map(map_path, mp)
    print("kế hoạch %d mục; tạo mới trong lần chạy này: %d" % (len(plan), created))
    return mp
