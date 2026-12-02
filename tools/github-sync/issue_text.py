"""Build GitHub issue titles, bodies and labels from scored backlog items. Pure functions, no network."""

ROLE_LABEL = {"BE": "role:BE", "FE": "role:FE", "DB": "role:DB", "QA": "role:QA", "DevOps": "role:DevOps", "BA": "role:BA"}
LABELS = {
    "epic": ("0969da", "Epic"),
    "issue": ("1a7f37", "Issue"),
    "sub-issue": ("8250df", "Sub-issue"),
    "ràng buộc đặc thù": ("cf222e", "Chịu ràng buộc đặc thù của đề"),
    "role:BE": ("bfdadc", "Vai trò giả định: backend"),
    "role:FE": ("bfdadc", "Vai trò giả định: frontend"),
    "role:DB": ("bfdadc", "Vai trò giả định: cơ sở dữ liệu"),
    "role:QA": ("bfdadc", "Vai trò giả định: kiểm thử"),
    "role:DevOps": ("bfdadc", "Vai trò giả định: hạ tầng"),
    "role:BA": ("bfdadc", "Vai trò giả định: phân tích nghiệp vụ"),
}


def epic_label(epic_id):
    return "epic:" + epic_id


def title_of(item_id, title):
    return "[%s] %s" % (item_id, title)


def labels_for(kind, item, epic_id):
    out = [kind, epic_label(epic_id)]
    if item.get("role") in ROLE_LABEL:
        out.append(ROLE_LABEL[item["role"]])
    if item.get("constraint"):
        out.append("ràng buộc đặc thù")
    return out


def epic_body(epic, rollup):
    lines = ["**Epic %s**" % epic["id"], "", epic.get("goal", ""), ""]
    lines += ["| Chỉ số | Giá trị |", "|---|---|"]
    lines += ["| Mục lá (issue không có sub-issue, và sub-issue) | %d |" % rollup["leaves"],
              "| Tổng SWP | %d |" % rollup["swp"], "| Tổng giờ ước lượng | %d |" % rollup["hours"]]
    if epic.get("constraint"):
        lines += ["", "**Ràng buộc đặc thù:** " + epic["constraint"]]
    if epic.get("specs"):
        lines += ["", "### Spec LAB-4"] + ["- " + s for s in epic["specs"]]
    lines += ["", "_Backlog được break từ bộ thiết kế LAB-4. Ước lượng SWP do skill `swp-scoring` chấm; giờ = SWP × 6._"]
    return "\n".join(lines)


def item_body(item, epic, kind, parent=None, depends=None):
    head = "**Epic:** %s — %s" % (epic["id"], epic["title"])
    if parent:
        head += "  \n**Thuộc issue:** %s" % parent
    meta = "**SWP:** %d · **Giờ ước lượng:** %d · Scope %d × Complexity %d · **Vai trò (giả định):** %s" % (
        item["swp"], item["hours"], item.get("scope", 0), item.get("complexity", 0), item.get("role", "")) \
        if "scope" in item else "**SWP (tổng sub-issue):** %d · **Giờ ước lượng:** %d" % (item["swp"], item["hours"])
    lines = [head, "", meta]
    if item.get("constraint"):
        lines += ["", "**Ràng buộc đặc thù:** " + item["constraint"]]
    if item.get("summary"):
        lines += ["", "### Mô tả", item["summary"]]
    if item.get("acceptance"):
        lines += ["", "### Tiêu chí chấp nhận"] + ["- [ ] " + a for a in item["acceptance"]]
    if item.get("specs"):
        lines += ["", "### Spec LAB-4"] + ["- " + s for s in item["specs"]]
    if item.get("why_scope"):
        lines += ["", "### Lý do chấm điểm", "- Scope %d: %s" % (item["scope"], item["why_scope"]),
                  "- Complexity %d: %s" % (item["complexity"], item.get("why_complexity", ""))]
    if depends:
        lines += ["", "### Phụ thuộc"] + ["- " + d for d in depends]
    return "\n".join(lines)
