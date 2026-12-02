"""CLI: python swp_score.py <backlog-folder> <output-html> [--title TITLE] [--json scored.json]

Reads backlog/E??.json, scores every leaf (Scope x Complexity -> SWP -> hours), prints problems,
writes the HTML report. Exit code 1 when there are ERROR-level problems.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_report import render  # noqa: E402
from swp_model import leaves, load_backlog, score  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("backlog")
    ap.add_argument("output")
    ap.add_argument("--title", default="Backlog")
    ap.add_argument("--json", dest="json_out")
    ap.add_argument("--fixed-time", help="timestamp to print (reproducible runs)")
    args = ap.parse_args()

    docs = load_backlog(args.backlog)
    if not docs:
        print("Không tìm thấy %s/E??.json" % args.backlog)
        return 2
    docs, problems = score(docs)
    stamp = args.fixed_time or datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(render(docs, problems, args.title, stamp), encoding="utf-8")
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(docs, ensure_ascii=False, indent=2), encoding="utf-8")

    rows = list(leaves(docs))
    print("epic=%d lá=%d SWP=%d giờ=%d" % (len(docs), len(rows), sum(l["swp"] for _, _, l in rows), sum(l["hours"] for _, _, l in rows)))
    for iid, level, msg in problems:
        print("%-5s %-8s %s" % (level, iid, msg))
    return 1 if any(p[1] == "ERROR" for p in problems) else 0


if __name__ == "__main__":
    sys.exit(main())
