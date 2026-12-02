"""Generate README.md from the backlog data, PREMISE.md and the Spec table of task-breakdown.md.

    python tools/build_readme.py [--repo-url URL] [--project-url URL] [--public-check "text"]

If backlog/github-map.json exists, epic ids become links "#n — title"; otherwise plain "E01 — title".
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills/swp-scoring/scripts"))
from swp_model import leaves  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
STUDENT_CODE = "B123518"
CONSTRAINT_NOTES = [  # (file keyword, note)
    ("SCR-07-02", "giờ lái xe tải 2024"), ("SCR-07-03", "giờ lái xe tải 2024"), ("driver", "giờ lái xe tải 2024"),
    ("SCR-04-01", "消費期限/賞味期限 và 日付逆転"), ("SCR-08-0", "ngưỡng 3 dải nhiệt có version"), ("ADR-003", "ngưỡng 3 dải nhiệt có version; giờ lái xe tải 2024"),
    ("business-rules", "cả ba ràng buộc đặc thù: giờ lái xe tải 2024, 消費期限/賞味期限 và 日付逆転, ngưỡng 3 dải nhiệt"),
]
STRUCTURE = [
    ("README.md", "Tài liệu này"), ("PREMISE.md", "Chỗ backlog khác bản LAB-4: spec sửa/thêm, giả định bổ sung, hướng đã chốt"),
    ("task-breakdown.md", "Nguyên tắc chia task, spec → issue, hạng mục chịu ràng buộc đặc thù, chỗ hở của spec"),
    ("estimate.md", "Kiểm các issue skill chọn, cách quy ra giờ, tổng theo epic, so với estimate LAB-1"),
    ("progress-report.md", "Báo cáo tiến độ mẫu (giả lập) cho Sprint 1: trạng thái, burndown, rủi ro trễ"),
    ("AI-report.md", "Cách dùng AI: skill, prompt, cách review, vấn đề phát hiện, tự đánh giá"),
    ("swp-report/", "Báo cáo HTML của skill chấm SWP (`swp-report.html`)"),
    ("skills/", "Skill `swp-scoring` (tự viết): thang Scope × Complexity, script chấm, test"),
    ("backlog/", "Dữ liệu backlog: `E01.json`…`E10.json`, kết quả chấm `scored.json`, kế hoạch sprint `sprint-plan.json`, ánh xạ GitHub"),
    ("progress/", "Hình burndown của Sprint 1 (`burndown-sprint-1.svg`)"),
    ("tools/", "Lập kế hoạch sprint, vẽ burndown, tạo README, đồng bộ lên GitHub (`github-sync/`)"),
]


def epic_ref(epic, mp):
    item = mp.get(epic["id"])
    return "[#%d — %s](%s)" % (item["number"], epic["title"], item["url"]) if item else "%s — %s" % (epic["id"], epic["title"])


def spec_rows(epics_by_id, mp):
    text = (ROOT / "task-breakdown.md").read_text(encoding="utf-8")
    block = text[text.index("### 2.1"): text.index("### 2.2")]
    rows = []
    for line in block.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 3 or cells[0] in ("Spec", "---"):
            continue
        spec, epic_cell = cells[0], cells[1]
        ids = re.findall(r"E\d\d", epic_cell)
        epics = "; ".join(epic_ref(epics_by_id[i], mp) for i in ids) if ids else "— (chưa thành issue; xem task-breakdown.md mục 2.1)"
        note = next((n for k, n in CONSTRAINT_NOTES if k in spec), "")
        rows.append("| %s | %s | %s |" % (spec, epics, note))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-url", default="(điền sau khi tạo repo)")
    ap.add_argument("--project-url", default="(điền sau khi tạo Project)")
    ap.add_argument("--report-url", default="(điền sau khi bật GitHub Pages)")
    ap.add_argument("--public-check", default="Chưa kiểm tra truy cập công khai.")
    args = ap.parse_args()

    docs = json.loads((ROOT / "backlog/scored.json").read_text(encoding="utf-8"))
    plan = json.loads((ROOT / "backlog/sprint-plan.json").read_text(encoding="utf-8"))
    map_path = ROOT / "backlog/github-map.json"
    mp = json.loads(map_path.read_text(encoding="utf-8")) if map_path.exists() else {}
    epics_by_id = {d["epic"]["id"]: d["epic"] for d in docs}
    rows = list(leaves(docs))
    n_issue = sum(len(d["issues"]) for d in docs)
    n_sub = sum(len(i.get("subs", [])) for d in docs for i in d["issues"])
    premise = (ROOT / "PREMISE.md").read_text(encoding="utf-8")
    s_n, a_n, h_n = (len(re.findall(r"^\| %s-\d+ " % p, premise, re.M)) for p in "SAH")
    s1, sp1 = plan["sprints"][0], plan["sprint1"]

    out = [
        "# Backlog Product B — hệ thống quản lý chuỗi kho lạnh thực phẩm (LAB-5)", "",
        "**Dự án:** backlog và kế hoạch sprint của hệ thống quản lý chuỗi kho lạnh thực phẩm · **Mã học viên:** %s · **Đề:** Product B (chuỗi kho lạnh thực phẩm)" % STUDENT_CODE, "",
        "## Tổng quan", "",
        "- **Nguồn:** backlog được break từ bộ thiết kế LAB-4 nộp ngày 01/12/2026.",
        "- **PREMISE.md có thay đổi so với LAB-4:** có, gồm %d chỗ sửa/thêm spec, %d giả định bổ sung và %d hướng đã chốt (xem [PREMISE.md](PREMISE.md))." % (s_n, a_n, h_n),
        "- **Quy mô:** %d epic, %d issue, %d sub-issue (%d mục lá), %d SWP, %d giờ ước lượng (1 SWP = 6 giờ)." % (
            len(docs), n_issue, n_sub, len(rows), sum(l["swp"] for _, _, l in rows), sum(l["hours"] for _, _, l in rows)),
        "- **Sprint giả lập đã chạy:** Sprint 1 (%s đến %s), báo cáo ở cuối ngày thứ %d. Kế hoạch có %d sprint; đội, tốc độ và trạng thái là giả định, không phải tiến độ thật." % (
            s1["start"], s1["end"], sp1["snapshot_day"], len(plan["sprints"])),
        "- **Skill chấm SWP:** do người làm tự viết (`skills/swp-scoring`), không phải skill chuẩn của khóa học.", "",
        "## Link", "",
        "| Mục | Đường dẫn |", "|---|---|",
        "| Repo | %s |" % args.repo_url, "| GitHub Project | %s |" % args.project_url,
        "| Báo cáo HTML của skill chấm SWP (trang web) | %s |" % args.report_url,
        "| Báo cáo HTML trong repo (mã nguồn) | [swp-report/swp-report.html](swp-report/swp-report.html) |", "",
        "**Kiểm tra truy cập công khai:** %s" % args.public_check, "",
        "## Cấu trúc repo", "", "| File/thư mục | Nội dung |", "|---|---|",
    ]
    out += ["| `%s` | %s |" % (n, d) for n, d in STRUCTURE]
    out += ["", "## Spec → epic", "",
            "Bảng này nối từng file spec của LAB-4 với epic trên Project. Chi tiết issue và phần spec chưa thành issue nằm ở [task-breakdown.md](task-breakdown.md) mục 2.", "",
            "| Spec (file LAB-4) | Epic trên Project | Ghi chú (ràng buộc đặc thù) |", "|---|---|---|"]
    out += spec_rows(epics_by_id, mp)
    out += ["", "Các dòng thay đổi so với LAB-4 nằm ở [PREMISE.md](PREMISE.md) (nhãn `S-`, `A-`, `H-`).", ""]
    (ROOT / "README.md").write_text("\n".join(out), encoding="utf-8")
    print("README.md: %d dòng, %d hàng spec" % (len(out), len(spec_rows(epics_by_id, mp))))


if __name__ == "__main__":
    main()
