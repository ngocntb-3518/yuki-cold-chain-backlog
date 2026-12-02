"""Plan iterations (2-week sprints) for the scored backlog and simulate Sprint 1 for the sample progress report.

Reads backlog/scored.json, writes backlog/sprint-plan.json. Everything here is an assumption-driven simulation:
team size, capacity and the Sprint 1 progress are made up for the exercise and are labelled that way in the report.
"""
import datetime
import json
import sys
from collections import defaultdict
from pathlib import Path

TEAM = {"BE": ["Dev BE-1", "Dev BE-2", "Dev BE-3"], "FE": ["Dev FE-1"], "DB": ["Dev DB-1", "Dev DB-2"], "QA": ["QA-1"], "DevOps": ["DevOps-1"], "BA": ["BA-1"]}
HOURS_PER_PERSON_SPRINT = 60  # 10 working days x 6 focused hours, same convention as 1 SWP = 6 h
SPRINT_DAYS = 10
FIRST_START = datetime.date(2026, 12, 7)  # a Monday
SNAPSHOT_DAY = 8  # the sample report is written at the end of day 8 of Sprint 1
# Share of the ideal daily burn the team actually achieved on day 1..10 (assumption: slow start, one lost afternoon)
DAY_PRODUCTIVITY = [0.5, 0.9, 1.0, 0.9, 0.8, 0.7, 1.0, 0.85, 0.9, 0.9]


def sprint_dates(n):
    start = FIRST_START + datetime.timedelta(days=14 * (n - 1))
    return start, start + datetime.timedelta(days=11)  # Monday .. Friday of the next week


def ordered_leaves(docs):
    """Leaves in epic order, with the issue-level dependency list attached."""
    out = []
    for doc in docs:
        for issue in doc["issues"]:
            deps = issue.get("depends_on", [])
            for leaf in (issue["subs"] if issue.get("subs") else [issue]):
                out.append({"id": leaf["id"], "issue": issue["id"], "epic": doc["epic"]["id"], "role": leaf.get("role", issue.get("role", "BE")),
                            "hours": leaf["hours"], "swp": leaf["swp"], "title": leaf["title"], "deps": deps,
                            "constraint": leaf.get("constraint") or issue.get("constraint")})
    return out


def place(leaves):
    """Greedy placement in dependency order: earliest sprint after all dependencies with room in the role's capacity.

    A dependency may name an issue (all its leaves) or a single sub-issue. Developers may start in the same sprint as the
    dependency (handoff inside the sprint); QA work starts in a later sprint.
    """
    used = defaultdict(float)  # (sprint, role) -> hours
    person = defaultdict(float)  # (sprint, person) -> hours
    sprint_of_leaf, sprint_of_issue = {}, {}
    leaves_of_issue = defaultdict(list)
    for lf in leaves:
        leaves_of_issue[lf["issue"]].append(lf["id"])

    def dep_sprint(dep):
        """Sprint of the dependency, or None when it is not placed yet."""
        if dep in sprint_of_leaf:
            return sprint_of_leaf[dep]
        ids = leaves_of_issue.get(dep)
        if ids and all(i in sprint_of_leaf for i in ids):
            return max(sprint_of_leaf[i] for i in ids)
        return None

    pending = list(leaves)
    while pending:
        progressed = False
        for lf in list(pending):
            sprints = [dep_sprint(d) for d in lf["deps"]]
            if any(s is None for s in sprints):
                continue
            lag = 1 if lf["role"] == "QA" else 0  # QA starts in a later sprint than the feature; developers may follow within the sprint
            start = max([s + lag for s in sprints] or [1])
            cap = len(TEAM[lf["role"]]) * HOURS_PER_PERSON_SPRINT
            s = start
            while used[(s, lf["role"])] + lf["hours"] > cap:
                s += 1
            used[(s, lf["role"])] += lf["hours"]
            who = min(TEAM[lf["role"]], key=lambda p: person[(s, p)])
            person[(s, who)] += lf["hours"]
            lf["sprint"], lf["assignee"], lf["seq"] = s, who, len(sprint_of_leaf)
            sprint_of_leaf[lf["id"]] = s
            sprint_of_issue[lf["issue"]] = max(sprint_of_issue.get(lf["issue"], 0), s)
            pending.remove(lf)
            progressed = True
        if not progressed:
            raise SystemExit("Phụ thuộc vòng hoặc trỏ tới mã không tồn tại: " + ", ".join(sorted({d for lf in pending for d in lf["deps"]})[:10]))
    return leaves


def simulate_sprint1(leaves):
    """Status of Sprint 1 leaves at SNAPSHOT_DAY, plus ideal vs actual burndown (hours)."""
    s1 = sorted((lf for lf in leaves if lf["sprint"] == 1), key=lambda lf: lf["seq"])  # work order = placement order
    total = sum(lf["hours"] for lf in s1)
    daily = total / SPRINT_DAYS
    blocked = next((lf for lf in s1 if lf["role"] == "BA" and "Khách hàng" in lf["title"]), None)  # waiting for the customer
    cum, done_day, burn = 0.0, {}, []
    for d in range(1, SPRINT_DAYS + 1):
        cum += daily * DAY_PRODUCTIVITY[d - 1]
        burn.append(cum)
    running, order = 0.0, [lf for lf in s1 if lf is not blocked]
    for lf in order:
        running += lf["hours"]
        for d in range(1, SPRINT_DAYS + 1):
            if burn[d - 1] + 1e-9 >= running:
                done_day[lf["id"]] = d
                break
    status = {}
    in_progress_budget = 2
    for lf in s1:
        day = done_day.get(lf["id"])
        if lf is blocked:
            status[lf["id"]] = "Blocked"
        elif day and day <= SNAPSHOT_DAY:
            status[lf["id"]] = "Done"
        elif in_progress_budget > 0:
            status[lf["id"]] = "In Progress"
            in_progress_budget -= 1
        else:
            status[lf["id"]] = "Todo"
    chart = []
    for d in range(0, SNAPSHOT_DAY + 1):
        finished = sum(lf["hours"] for lf in s1 if done_day.get(lf["id"], 99) <= d)
        chart.append({"day": d, "ideal": round(total * (1 - d / SPRINT_DAYS), 1), "actual": round(total - finished, 1)})
    return {"committed_hours": total, "committed_swp": sum(lf["swp"] for lf in s1), "snapshot_day": SNAPSHOT_DAY, "status": status,
            "blocked": blocked["id"] if blocked else None, "burndown": chart, "day_productivity": DAY_PRODUCTIVITY}


def main(scored_path, out_path):
    docs = json.loads(Path(scored_path).read_text(encoding="utf-8"))
    leaves = place(ordered_leaves(docs))
    n_sprints = max(lf["sprint"] for lf in leaves)
    sprints = []
    for n in range(1, n_sprints + 1):
        mine = [lf for lf in leaves if lf["sprint"] == n]
        start, end = sprint_dates(n)
        sprints.append({"name": "Sprint %d" % n, "start": start.isoformat(), "end": end.isoformat(),
                        "hours": sum(m["hours"] for m in mine), "swp": sum(m["swp"] for m in mine), "leaves": len(mine)})
    plan = {"team": TEAM, "hours_per_person_sprint": HOURS_PER_PERSON_SPRINT, "sprints": sprints, "sprint1": simulate_sprint1(leaves),
            "items": {lf["id"]: {"sprint": lf["sprint"], "assignee": lf["assignee"]} for lf in leaves}}
    Path(out_path).write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    print("sprint=%d" % n_sprints)
    for sp in sprints:
        print(sp["name"], sp["start"], sp["end"], "leaves", sp["leaves"], "SWP", sp["swp"], "h", sp["hours"])
    s1 = plan["sprint1"]
    counts = defaultdict(int)
    for v in s1["status"].values():
        counts[v] += 1
    print("Sprint 1 snapshot:", dict(counts), "blocked:", s1["blocked"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
