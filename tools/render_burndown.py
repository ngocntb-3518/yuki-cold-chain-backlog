"""Vẽ biểu đồ burndown của Sprint 1 thành SVG từ backlog/sprint-plan.json.

Dữ liệu trong sprint-plan.json là kịch bản giả lập (đội, tốc độ, trạng thái đều giả định).
Chỉ dùng thư viện chuẩn. Chạy từ bất kỳ thư mục nào:

    python tools/render_burndown.py [--plan backlog/sprint-plan.json] [--out progress/burndown-sprint-1.svg]

Đường lý tưởng kéo tới hết sprint (ngày làm việc cuối); đường thực tế chỉ tới ngày báo cáo (snapshot_day).
"""
import argparse
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
W, H = 760, 440
LEFT, RIGHT, TOP, BOTTOM = 78, 30, 70, 78
PLOT_W, PLOT_H = W - LEFT - RIGHT, H - TOP - BOTTOM

STYLE = """
  .bg { fill: #ffffff; }
  .title { fill: #111827; font: 600 17px sans-serif; }
  .sub { fill: #374151; font: 13px sans-serif; }
  .axis { stroke: #374151; stroke-width: 1.5; }
  .grid { stroke: #d1d5db; stroke-width: 1; }
  .tick { fill: #374151; font: 12px sans-serif; }
  .label { fill: #111827; font: 13px sans-serif; }
  .ideal { stroke: #4b5563; stroke-width: 2.5; stroke-dasharray: 7 5; fill: none; }
  .actual { stroke: #b45309; stroke-width: 3; fill: none; }
  .dot-ideal { fill: #4b5563; }
  .dot-actual { fill: #b45309; }
  .note { fill: #111827; font: 12px sans-serif; }
  .cut { stroke: #6b7280; stroke-width: 1; stroke-dasharray: 2 4; }
  @media (prefers-color-scheme: dark) {
    .bg { fill: #0d1117; }
    .title, .label, .note { fill: #f0f6fc; }
    .sub, .tick { fill: #c9d1d9; }
    .axis { stroke: #c9d1d9; }
    .grid { stroke: #30363d; }
    .ideal { stroke: #b6bdc6; }
    .actual { stroke: #fbbf24; }
    .dot-ideal { fill: #b6bdc6; }
    .dot-actual { fill: #fbbf24; }
    .cut { stroke: #8b949e; }
  }
"""


def nice_max(value):
    """Làm tròn trần trục Y lên bội số 100."""
    return int(-(-value // 100) * 100)


def build_svg(plan):
    s1 = plan["sprint1"]
    total = s1["committed_hours"]
    snap = s1["snapshot_day"]
    sprint = plan["sprints"][0]
    days = len(s1["day_productivity"])  # số ngày làm việc của sprint
    burn = {row["day"]: row for row in s1["burndown"]}
    y_max = nice_max(total)

    def x(day):
        return LEFT + PLOT_W * day / days

    def y(hours):
        return TOP + PLOT_H * (1 - hours / y_max)

    out = []
    add = out.append
    add('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" '
        'aria-labelledby="t d">' % (W, H, W, H))
    add("<title id=\"t\">Burndown %s (giả lập)</title>" % escape(sprint["name"]))
    ideal_end = round(total * (1 - snap / days), 1)
    add('<desc id="d">Giờ còn lại theo ngày của %s, %s đến %s. Lý tưởng từ %d giờ về 0; thực tế còn %d giờ cuối ngày %d '
        '(lý tưởng %s giờ). Dữ liệu giả lập.</desc>' % (
            escape(sprint["name"]), sprint["start"], sprint["end"], total, burn[snap]["actual"], snap, ideal_end))
    add("<style>%s</style>" % STYLE)
    add('<rect class="bg" x="0" y="0" width="%d" height="%d"/>' % (W, H))
    add('<text class="title" x="%d" y="28">Burndown %s - giờ còn lại (dữ liệu giả lập)</text>' % (LEFT, escape(sprint["name"])))
    add('<text class="sub" x="%d" y="50">%s đến %s, cam kết %d giờ, báo cáo cuối ngày %d</text>' % (
        LEFT, sprint["start"], sprint["end"], total, snap))

    for step in range(0, y_max + 1, 100):
        add('<line class="grid" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (LEFT, y(step), W - RIGHT, y(step)))
        add('<text class="tick" x="%d" y="%.1f" text-anchor="end">%d</text>' % (LEFT - 8, y(step) + 4, step))
    for day in range(days + 1):
        add('<text class="tick" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x(day), TOP + PLOT_H + 20, day))
    add('<line class="axis" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (LEFT, TOP, LEFT, TOP + PLOT_H))
    add('<line class="axis" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (LEFT, TOP + PLOT_H, W - RIGHT, TOP + PLOT_H))
    add('<text class="label" x="%.1f" y="%d" text-anchor="middle">Ngày làm việc của sprint (0 = trước ngày 1)</text>' % (
        LEFT + PLOT_W / 2, H - 28))
    add('<text class="label" transform="translate(20 %.1f) rotate(-90)" text-anchor="middle">Giờ còn lại (giờ)</text>' % (
        TOP + PLOT_H / 2))

    # Đường báo cáo (snapshot).
    add('<line class="cut" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (x(snap), TOP, x(snap), TOP + PLOT_H))
    add('<text class="note" x="%.1f" y="%d" text-anchor="middle">báo cáo</text>' % (x(snap), TOP - 6))

    ideal_pts = [(d, total * (1 - d / days)) for d in range(days + 1)]
    for d, row in burn.items():  # ưu tiên số trong file nếu có
        ideal_pts[d] = (d, row["ideal"])
    add('<polyline class="ideal" points="%s"/>' % " ".join("%.1f,%.1f" % (x(d), y(v)) for d, v in ideal_pts))
    actual_pts = [(d, burn[d]["actual"]) for d in sorted(burn)]
    add('<polyline class="actual" points="%s"/>' % " ".join("%.1f,%.1f" % (x(d), y(v)) for d, v in actual_pts))
    for d, v in ideal_pts[: snap + 1]:
        add('<circle class="dot-ideal" cx="%.1f" cy="%.1f" r="3.5"/>' % (x(d), y(v)))
    for d, v in actual_pts:
        add('<circle class="dot-actual" cx="%.1f" cy="%.1f" r="4"/>' % (x(d), y(v)))

    last_d, last_v = actual_pts[-1]
    add('<text class="note" x="%.1f" y="%.1f" text-anchor="end">Thực tế: %d giờ</text>' % (x(last_d) - 10, y(last_v) - 12, last_v))
    ideal_last = dict(ideal_pts)[last_d]
    add('<text class="note" x="%.1f" y="%.1f" text-anchor="end">Lý tưởng: %s giờ</text>' % (
        x(last_d) - 10, y(ideal_last) + 22, ("%.1f" % ideal_last).rstrip("0").rstrip(".")))

    # Chú thích đường.
    lx, ly = W - RIGHT - 210, TOP + 14
    add('<line class="ideal" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (lx, ly, lx + 36, ly))
    add('<text class="label" x="%d" y="%d">Lý tưởng</text>' % (lx + 44, ly + 4))
    add('<line class="actual" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (lx, ly + 22, lx + 36, ly + 22))
    add('<text class="label" x="%d" y="%d">Thực tế (giả lập)</text>' % (lx + 44, ly + 26))
    add("</svg>")
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--plan", default=str(ROOT / "backlog" / "sprint-plan.json"))
    parser.add_argument("--out", default=str(ROOT / "progress" / "burndown-sprint-1.svg"))
    args = parser.parse_args()
    with open(args.plan, encoding="utf-8") as fh:
        plan = json.load(fh)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(plan), encoding="utf-8")
    print("đã ghi", out)


if __name__ == "__main__":
    main()
