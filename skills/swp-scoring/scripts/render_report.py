"""Render the self-contained HTML report for the SWP scoring run. Standard library only."""
import html
from collections import defaultdict

from swp_model import HOURS_PER_SWP, SWP_BY_PRODUCT, leaves, review_sample

CSS = """
:root{--bg:#fff;--fg:#1b1f24;--mut:#59636e;--line:#d0d7de;--card:#f6f8fa;--err:#cf222e;--warn:#9a6700;--ok:#1a7f37;--acc:#0969da}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0d1117;--fg:#e6edf3;--mut:#8b949e;--line:#30363d;--card:#161b22;--err:#ff7b72;--warn:#d29922;--ok:#3fb950;--acc:#58a6ff}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,"Segoe UI",sans-serif}
main{max-width:1100px;margin:0 auto;padding:16px}
h1{font-size:1.5rem;margin:.2rem 0}h2{font-size:1.15rem;margin:1.6rem 0 .5rem;border-bottom:1px solid var(--line);padding-bottom:.2rem}
.cards{display:flex;flex-wrap:wrap;gap:10px}.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 14px;min-width:130px}
.card b{display:block;font-size:1.4rem}.mut{color:var(--mut);font-size:.85rem}
table{border-collapse:collapse;width:100%;font-size:.88rem}th,td{border:1px solid var(--line);padding:4px 7px;text-align:left;vertical-align:top}
th{background:var(--card)}td.n{text-align:right;font-variant-numeric:tabular-nums}
.wrap{overflow-x:auto}.err{color:var(--err);font-weight:600}.warn{color:var(--warn);font-weight:600}.ok{color:var(--ok)}
.heat td{text-align:center;min-width:42px}.tag{background:var(--card);border:1px solid var(--line);border-radius:4px;padding:0 5px;font-size:.78rem}
"""


def esc(x):
    return html.escape(str(x))


def _table(headers, rows, num_cols=()):
    head = "".join("<th>%s</th>" % esc(h) for h in headers)
    body = ""
    for row in rows:
        cells = "".join('<td class="%s">%s</td>' % ("n" if i in num_cols else "", c) for i, c in enumerate(row))
        body += "<tr>%s</tr>" % cells
    return '<div class="wrap"><table><tr>%s</tr>%s</table></div>' % (head, body)


def render(docs, problems, title, generated):
    rows = list(leaves(docs))
    total_swp = sum(l["swp"] for _, _, l in rows)
    n_issue = sum(len(d["issues"]) for d in docs)
    n_sub = sum(len(i.get("subs", [])) for d in docs for i in d["issues"])
    errs = [p for p in problems if p[1] == "ERROR"]
    warns = [p for p in problems if p[1] == "WARN"]

    by_epic = defaultdict(lambda: [0, 0, 0])
    for epic, _, leaf in rows:
        a = by_epic[epic["id"]]
        a[0] += 1
        a[1] += leaf["swp"]
        a[2] += leaf["hours"]
    epic_rows = []
    for d in docs:
        e = d["epic"]
        a = by_epic[e["id"]]
        c = "có" if e.get("constraint") else ""
        epic_rows.append([esc(e["id"]), esc(e["title"]), a[0], a[1], a[2], esc(c)])

    grid = defaultdict(int)
    for _, _, leaf in rows:
        grid[(leaf["scope"], leaf["complexity"])] += 1
    heat = ""
    for c in range(5, 0, -1):
        cells = "".join("<td>%s</td>" % (grid[(s, c)] or "·") for s in range(1, 6))
        heat += "<tr><th>C=%d</th>%s</tr>" % (c, cells)
    heat_html = '<div class="wrap"><table class="heat"><tr><th></th>%s</tr>%s</table></div>' % (
        "".join("<th>S=%d</th>" % s for s in range(1, 6)), heat)

    matrix_rows = [[esc(p), esc(w)] for p, w in sorted(SWP_BY_PRODUCT.items())]

    sample = []
    for epic, parent, leaf in review_sample(docs):
        mark = esc(leaf.get("constraint") or "")
        sample.append([esc(leaf["id"]), esc(leaf["title"]), leaf["scope"], leaf["complexity"], leaf["swp"], leaf["hours"], mark])

    prob_rows = [[esc(i), '<span class="%s">%s</span>' % ("err" if s == "ERROR" else "warn", s), esc(m)] for i, s, m in problems]
    prob_html = _table(["Issue", "Mức", "Vấn đề"], prob_rows) if prob_rows else '<p class="ok">Không có cảnh báo.</p>'

    leaf_rows = []
    for epic, parent, leaf in rows:
        leaf_rows.append([esc(leaf["id"]), esc(leaf["title"]), esc(leaf.get("role", "")), leaf["scope"], leaf["complexity"],
                          leaf["swp"], leaf["hours"], esc(leaf.get("why_scope", "")) + " / " + esc(leaf.get("why_complexity", ""))])

    return """<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Báo cáo chấm SWP</title><style>%s</style></head><body><main>
<h1>Báo cáo chấm SWP — %s</h1><p class="mut">Tạo bởi skill swp-scoring (tự viết) lúc %s. SWP = Scope × Complexity → Fibonacci; 1 SWP = %d giờ.</p>
<div class="cards"><div class="card"><b>%d</b>epic</div><div class="card"><b>%d</b>issue</div><div class="card"><b>%d</b>sub-issue</div>
<div class="card"><b>%d</b>SWP (tính trên lá)</div><div class="card"><b>%d</b>giờ</div><div class="card"><b class="%s">%d</b>lỗi</div><div class="card"><b>%d</b>cảnh báo</div></div>
<h2>Tổng theo epic</h2>%s
<h2>Phân bố Scope × Complexity (số mục lá)</h2>%s
<h2>Bảng quy đổi Scope × Complexity → SWP</h2>%s
<h2>Mục skill chọn để người làm kiểm</h2><p class="mut">Gồm mọi mục có ràng buộc đặc thù, các mục lớn nhất và mục nằm sát ranh giới giữa hai mức SWP.</p>%s
<h2>Cảnh báo và lỗi kiểm tra</h2>%s
<h2>Toàn bộ mục lá</h2>%s
</main></body></html>""" % (
        CSS, esc(title), esc(generated), HOURS_PER_SWP, len(docs), n_issue, n_sub, total_swp, total_swp * HOURS_PER_SWP,
        "err" if errs else "ok", len(errs), len(warns),
        _table(["Epic", "Tên", "Mục lá", "SWP", "Giờ", "Ràng buộc đặc thù"], epic_rows, (2, 3, 4)),
        heat_html,
        _table(["Scope × Complexity", "SWP"], matrix_rows, (0, 1)),
        _table(["Mã", "Tên", "S", "C", "SWP", "Giờ", "Ràng buộc"], sample, (2, 3, 4, 5)),
        prob_html,
        _table(["Mã", "Tên", "Vai trò", "S", "C", "SWP", "Giờ", "Lý do (Scope / Complexity)"], leaf_rows, (3, 4, 5, 6)),
    )
