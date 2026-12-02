"""SWP scoring model: Scope x Complexity -> SWP (Fibonacci) -> hours. Standard library only."""
import glob
import json
import os
import re

# Product of Scope (1-5) and Complexity (1-5) -> SWP. Fibonacci buckets, deterministic.
SWP_BY_PRODUCT = {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 8: 5, 9: 5, 10: 8, 12: 8, 15: 13, 16: 13, 20: 21, 25: 21}
HOURS_PER_SWP = 6  # one dev, working hours, includes unit tests and self-review; excludes meetings, cross review, QA
MAX_ISSUE_SWP = 8
MAX_SUB_SWP = 5
SPLIT_HINT_SWP = 5  # an issue at or above this size should be split into sub-issues
ID_RE = re.compile(r"^E\d{2}-\d{2}[a-z]?$")
ROLES = {"BE", "FE", "DB", "QA", "DevOps", "BA"}


def swp_of(scope, complexity):
    return SWP_BY_PRODUCT[scope * complexity]


def hours_of(swp):
    return swp * HOURS_PER_SWP


def load_backlog(folder):
    """Return list of epic documents sorted by epic id."""
    docs = []
    for path in sorted(glob.glob(os.path.join(folder, "E[0-9][0-9].json"))):
        with open(path, encoding="utf-8") as fh:
            doc = json.load(fh)
        doc["_file"] = os.path.basename(path)
        docs.append(doc)
    return docs


def _score_leaf(item, level, problems):
    """Add swp/hours to a leaf item and record validation problems."""
    iid = item.get("id", "?")
    if not ID_RE.match(iid):
        problems.append((iid, "ERROR", "mã không đúng dạng Exx-nn hoặc Exx-nna"))
    s, c = item.get("scope"), item.get("complexity")
    if not (isinstance(s, int) and isinstance(c, int) and 1 <= s <= 5 and 1 <= c <= 5):
        problems.append((iid, "ERROR", "scope/complexity phải là số nguyên 1-5"))
        item["swp"], item["hours"] = 0, 0
        return
    item["swp"] = swp_of(s, c)
    item["hours"] = hours_of(item["swp"])
    limit = MAX_SUB_SWP if level == "sub" else MAX_ISSUE_SWP
    if item["swp"] > limit:
        problems.append((iid, "ERROR", "SWP %d vượt trần %d của %s, phải tách nhỏ" % (item["swp"], limit, level)))
    if len(item.get("acceptance", [])) < 2:
        problems.append((iid, "WARN", "chưa đủ 2 tiêu chí chấp nhận"))
    if not item.get("why_scope") or not item.get("why_complexity"):
        problems.append((iid, "WARN", "thiếu lý do chấm Scope/Complexity"))


def score(docs):
    """Score every leaf, roll sub-issues up to their parent, validate. Returns (docs, problems)."""
    problems, seen = [], set()
    for doc in docs:
        for issue in doc["issues"]:
            for item in [issue] + issue.get("subs", []):
                if item["id"] in seen:
                    problems.append((item["id"], "ERROR", "mã bị trùng"))
                seen.add(item["id"])
            if issue.get("subs"):
                for sub in issue["subs"]:
                    _score_leaf(sub, "sub", problems)
                issue["swp"] = sum(s["swp"] for s in issue["subs"])
                issue["hours"] = sum(s["hours"] for s in issue["subs"])
                issue["rollup"] = True
                if issue["swp"] > MAX_ISSUE_SWP:  # the cap also holds for the total of an issue with sub-issues
                    problems.append((issue["id"], "ERROR", "tổng sub-issue %d SWP vượt trần %d của issue, phải tách issue" % (issue["swp"], MAX_ISSUE_SWP)))
            else:
                _score_leaf(issue, "issue", problems)
                if issue.get("swp", 0) >= SPLIT_HINT_SWP:
                    problems.append((issue["id"], "WARN", "SWP %d, nên tách sub-issue" % issue["swp"]))
    for doc in docs:
        for issue in doc["issues"]:
            for dep in issue.get("depends_on", []):
                if dep not in seen:
                    problems.append((issue["id"], "ERROR", "depends_on %s không tồn tại" % dep))
    problems.extend(_cycle_problems(docs))
    return docs, problems


def _cycle_problems(docs):
    """Report dependency cycles between issues (a sub-issue dependency counts as its parent issue)."""
    parent = {}
    graph = {}
    for doc in docs:
        for issue in doc["issues"]:
            parent[issue["id"]] = issue["id"]
            for sub in issue.get("subs", []):
                parent[sub["id"]] = issue["id"]
            graph[issue["id"]] = issue.get("depends_on", [])
    out, state = [], {}

    def visit(node, path):
        state[node] = 1
        for dep in graph.get(node, []):
            nxt = parent.get(dep)
            if nxt is None or nxt == node:
                continue
            if state.get(nxt) == 1:
                out.append((node, "ERROR", "vòng phụ thuộc: " + " -> ".join(path[path.index(nxt):] + [nxt]) if nxt in path else "vòng phụ thuộc với " + nxt))
            elif nxt not in state:
                visit(nxt, path + [nxt])
        state[node] = 2

    for node in graph:
        if node not in state:
            visit(node, [node])
    return out


def leaves(docs):
    """Yield (epic, parent_or_None, leaf) for every scored leaf (issue without subs, or sub-issue)."""
    for doc in docs:
        for issue in doc["issues"]:
            if issue.get("subs"):
                for sub in issue["subs"]:
                    yield doc["epic"], issue, sub
            else:
                yield doc["epic"], None, issue


def review_sample(docs, limit=14):
    """Deterministic sample for human review: constrained items, biggest, then bucket-edge cases."""
    rows = [(e, p, l) for e, p, l in leaves(docs)]
    chosen, ids = [], set()

    def take(selected):
        for e, p, l in selected:
            if l["id"] not in ids and len(chosen) < limit:
                ids.add(l["id"])
                chosen.append((e, p, l))

    take(sorted([r for r in rows if r[2].get("constraint")], key=lambda r: -r[2]["swp"])[:6])
    take(sorted(rows, key=lambda r: (-r[2]["swp"], r[2]["id"]))[:5])
    edge = [r for r in rows if r[2]["scope"] * r[2]["complexity"] in (4, 6, 9, 12, 16)]
    take(sorted(edge, key=lambda r: (-r[2]["complexity"], r[2]["id"])))
    return chosen
