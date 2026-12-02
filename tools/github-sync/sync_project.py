"""Create the GitHub Project (v2), its fields and iterations, add every issue and write field values in batches."""
import json
from pathlib import Path

import gh

STATUS_OPTIONS = [("Todo", "GRAY"), ("In Progress", "YELLOW"), ("In Review", "BLUE"), ("Blocked", "RED"), ("Done", "GREEN")]
CONSTRAINTS = ["Không", "giờ lái xe tải 2024", "消費期限/賞味期限 và 日付逆転", "ngưỡng 3 dải nhiệt có version"]
KINDS = ["Epic", "Issue", "Sub-issue"]
BATCH = 20


def ensure_project(owner, title, description, readme, state_path, dry):
    p = Path(state_path)
    state = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    if state.get("number"):
        print("Project đã có: #%s" % state["number"])
        return state
    print("tạo Project:", title)
    if dry:
        return {"number": 0, "id": "DRY"}
    out = json.loads(gh.call(["project", "create", "--owner", owner, "--title", title, "--format", "json"]))
    state = {"number": out["number"], "id": out["id"], "url": out["url"]}
    p.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")  # keep it before the edit so a re-run reuses it
    gh.call(["project", "edit", str(state["number"]), "--owner", owner, "--visibility", "PUBLIC", "--description", description, "--readme", readme])
    p.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    return state


def field_list(owner, number):
    out = json.loads(gh.call(["project", "field-list", str(number), "--owner", owner, "--format", "json", "--limit", "60"]))
    return {f["name"]: f for f in out["fields"]}


def ensure_fields(owner, state, epics, people, sprints, dry):
    """Create custom fields that do not exist yet. Returns {name: field-dict} (ids and options included)."""
    if dry:
        print("trường: Status, Loại, Epic, SWP (đã rà soát mẫu), Giờ ước lượng, Người phụ trách (giả định), Ràng buộc đặc thù, Iteration")
        return {}
    n = str(state["number"])
    have = field_list(owner, n)

    def make(name, dtype, options=None):
        if name in have:
            return
        args = ["project", "field-create", n, "--owner", owner, "--name", name, "--data-type", dtype]
        if options:
            args += ["--single-select-options", ",".join(options)]
        gh.call(args)

    make("Loại", "SINGLE_SELECT", KINDS)
    make("Epic", "SINGLE_SELECT", ["%s %s" % (e["id"], e["title"][:40].replace(",", " ")) for e in epics])
    make("SWP (đã rà soát mẫu)", "NUMBER")
    make("Giờ ước lượng", "NUMBER")
    make("Người phụ trách (giả định)", "SINGLE_SELECT", people)
    make("Ràng buộc đặc thù", "SINGLE_SELECT", CONSTRAINTS)
    have = field_list(owner, n)
    _set_status_options(state, have["Status"]["id"])
    if "Iteration" not in have:
        _create_iteration_field(state, sprints)
    return field_list(owner, n)


def _set_status_options(state, field_id):
    opts = ",".join('{name:"%s",color:%s,description:""}' % (name, color) for name, color in STATUS_OPTIONS)
    gh.graphql('mutation($f:ID!){updateProjectV2Field(input:{fieldId:$f,singleSelectOptions:[%s]}){clientMutationId}}' % opts, f=field_id)


def _create_iteration_field(state, sprints):
    its = ",".join('{title:"%s",startDate:"%s",duration:14}' % (s["name"], s["start"]) for s in sprints)
    q = ('mutation($p:ID!){createProjectV2Field(input:{projectId:$p,dataType:ITERATION,name:"Iteration",'
         'iterationConfiguration:{startDate:"%s",duration:14,iterations:[%s]}}){clientMutationId}}' % (sprints[0]["start"], its))
    gh.graphql(q, p=state["id"])


def _opt(field, label):
    for o in field.get("options", []):
        if o["name"] == label or o["name"].startswith(label):
            return o["id"]
    raise KeyError("%s: không có lựa chọn %s" % (field["name"], label))


def _iteration_ids(state, field_id):
    q = 'query($p:ID!){node(id:$p){... on ProjectV2{field(name:"Iteration"){... on ProjectV2IterationField{configuration{iterations{id title}}}}}}}'
    data = gh.graphql(q, p=state["id"])
    return {i["title"]: i["id"] for i in data["data"]["node"]["field"]["configuration"]["iterations"]}


def _existing_items(state):
    """{issue node id: project item id} for everything already in the project (paginated)."""
    found, cursor = {}, None
    while True:
        after = ', after:"%s"' % cursor if cursor else ""
        q = ('query($p:ID!){node(id:$p){... on ProjectV2{items(first:100%s){pageInfo{hasNextPage endCursor} '
             'nodes{id content{... on Issue{id}}}}}}}' % after)
        page = gh.graphql(q, p=state["id"])["data"]["node"]["items"]
        for n in page["nodes"]:
            if n.get("content"):
                found[n["content"]["id"]] = n["id"]
        if not page["pageInfo"]["hasNextPage"]:
            return found
        cursor = page["pageInfo"]["endCursor"]


def add_items(state, mp, dry):
    """Add each issue to the project once; reuses items that are already there, remembers item ids in the map."""
    def refresh():
        have = _existing_items(state)
        for v in mp.values():
            if not v.get("item_id") and v.get("node_id") in have:
                v["item_id"] = have[v["node_id"]]
        return [k for k, v in mp.items() if not v.get("item_id")]

    if dry:
        print("thêm %d mục vào Project" % sum(1 for v in mp.values() if not v.get("item_id")))
        return
    pending = refresh()
    print("thêm %d mục vào Project" % len(pending))
    for _ in range(12):  # a batch can partly succeed: re-read what really exists, then add only the rest
        if not pending:
            return
        chunk = pending[:BATCH]
        body = " ".join('a%d:addProjectV2ItemById(input:{projectId:"%s",contentId:"%s"}){item{id}}' % (j, state["id"], mp[k]["node_id"]) for j, k in enumerate(chunk))
        try:
            data = gh.graphql("mutation{%s}" % body)["data"]
            for j, k in enumerate(chunk):
                mp[k]["item_id"] = data["a%d" % j]["item"]["id"]
        except gh.GhError as err:
            if "already exists" not in str(err):
                raise
        pending = refresh()
    if pending:
        raise gh.GhError("còn %d mục chưa vào Project sau nhiều lần thử" % len(pending))


def _value(kind, v):
    return "{%s:%s}" % (kind, json.dumps(v, ensure_ascii=False))


def write_values(state, fields, rows, dry):
    """rows: list of (item_id, {field name: ('number'|'text'|'singleSelectOptionId'|'iterationId', value)})."""
    ops = []
    for item_id, vals in rows:
        for name, (kind, v) in vals.items():
            ops.append((item_id, fields[name]["id"], _value(kind, v)))
    print("ghi %d giá trị trường" % len(ops))
    if dry:
        return
    for i in range(0, len(ops), BATCH):
        body = " ".join('m%d:updateProjectV2ItemFieldValue(input:{projectId:"%s",itemId:"%s",fieldId:"%s",value:%s}){clientMutationId}' % (j, state["id"], it, f, val)
                        for j, (it, f, val) in enumerate(ops[i:i + BATCH]))
        gh.graphql("mutation{%s}" % body)


def build_rows(docs, mp, plan, fields, state):
    """Field values per item. Epics and parent issues carry rolled-up SWP/hours (filter by Loại to avoid double counting)."""
    iters = _iteration_ids(state, fields["Iteration"]["id"])
    s1 = plan["sprint1"]["status"]
    rows = []

    def sprint_name(item_ids):
        return "Sprint %d" % min(plan["items"][i]["sprint"] for i in item_ids)

    for doc in docs:
        e = doc["epic"]
        leaf_ids = [l["id"] for iss in doc["issues"] for l in (iss.get("subs") or [iss])]
        epic_opt = _opt(fields["Epic"], e["id"])
        rows.append((mp[e["id"]]["item_id"], {
            "Loại": ("singleSelectOptionId", _opt(fields["Loại"], "Epic")), "Epic": ("singleSelectOptionId", epic_opt),
            "SWP (đã rà soát mẫu)": ("number", sum(plan_leaf(doc, i)["swp"] for i in leaf_ids)),
            "Giờ ước lượng": ("number", sum(plan_leaf(doc, i)["hours"] for i in leaf_ids)),
            "Iteration": ("iterationId", iters[sprint_name(leaf_ids)]), "Status": ("singleSelectOptionId", _opt(fields["Status"], "Todo"))}))
        for iss in doc["issues"]:
            groups = [(iss, "Issue", [l["id"] for l in (iss.get("subs") or [iss])])]
            groups += [(s, "Sub-issue", [s["id"]]) for s in iss.get("subs", [])]
            for item, kind, ids in groups:
                who = plan["items"][ids[0]]["assignee"] if kind == "Sub-issue" or not iss.get("subs") else plan["items"][ids[0]]["assignee"]
                status = _item_status(ids, s1)
                con = item.get("constraint") or iss.get("constraint") or "Không"
                rows.append((mp[item["id"]]["item_id"], {
                    "Loại": ("singleSelectOptionId", _opt(fields["Loại"], kind)), "Epic": ("singleSelectOptionId", epic_opt),
                    "SWP (đã rà soát mẫu)": ("number", item["swp"]), "Giờ ước lượng": ("number", item["hours"]),
                    "Người phụ trách (giả định)": ("singleSelectOptionId", _opt(fields["Người phụ trách (giả định)"], who)),
                    "Ràng buộc đặc thù": ("singleSelectOptionId", _opt(fields["Ràng buộc đặc thù"], con)),
                    "Iteration": ("iterationId", iters[sprint_name(ids)]), "Status": ("singleSelectOptionId", _opt(fields["Status"], status))}))
    return rows


def plan_leaf(doc, leaf_id):
    for iss in doc["issues"]:
        for l in (iss.get("subs") or [iss]):
            if l["id"] == leaf_id:
                return l
    raise KeyError(leaf_id)


def _item_status(ids, s1):
    """Sprint 1 leaves carry the simulated status; a parent is Done only when all its leaves are, otherwise the 'worst' one."""
    states = [s1.get(i, "Todo") for i in ids]
    if all(s == "Done" for s in states):
        return "Done"
    for s in ("Blocked", "In Progress"):
        if s in states:
            return s
    return "In Progress" if "Done" in states else "Todo"
