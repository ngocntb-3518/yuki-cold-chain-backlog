"""Turn item codes (E02-13, E08-03b, E08) in the documents into links to the GitHub issues.

    python tools/linkify_ids.py [--apply]

Uses backlog/github-map.json. Reference-style links keep tables readable: "[E02-13 (#34)][i34]" with the
definitions appended once at the end of each file. Code fences are skipped; a marker makes re-runs harmless.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["PREMISE.md", "task-breakdown.md", "estimate.md", "progress-report.md", "AI-report.md"]
MARK = "<!-- issue-links -->"
ITEM = re.compile(r"(`?)(?<![\w/.-])(E(?:0[1-9]|10)(?:-\d\d[a-z]?)?)(?![\w.-])(`?)")


def convert(text, mp):
    used, out, in_fence = {}, [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue

        def repl(m):
            code = m.group(2)
            item = mp.get(code)
            if not item:
                return m.group(0)
            used[code] = item
            return "[%s (#%d)][i%d]" % (code, item["number"], item["number"])

        out.append(ITEM.sub(repl, line))
    return "\n".join(out), used


LINK = re.compile(r"\[(E\d\d(?:-\d\d[a-z]?)?) \(#\d+\)\]\[i\d+\]")


def revert():
    """Back to plain item codes: drop the reference definitions and the marker (used before editing the texts)."""
    for name in FILES:
        path = ROOT / name
        text = path.read_text(encoding="utf-8")
        if MARK not in text:
            continue
        body = text[: text.index(MARK)].rstrip("\n")
        path.write_text(LINK.sub(r"\1", body) + "\n", encoding="utf-8")
        print(name, ": đã gỡ liên kết")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--revert", action="store_true")
    args = ap.parse_args()
    if args.revert:
        return revert()
    mp = json.loads((ROOT / "backlog/github-map.json").read_text(encoding="utf-8"))
    for name in FILES:
        path = ROOT / name
        text = path.read_text(encoding="utf-8")
        if MARK in text:
            print(name, ": đã có liên kết, bỏ qua")
            continue
        body, used = convert(text, mp)
        defs = ["", MARK, ""] + ["[i%d]: %s" % (v["number"], v["url"]) for v in sorted(used.values(), key=lambda v: v["number"])]
        print(name, ": %d mã được liên kết" % len(used))
        if args.apply:
            path.write_text(body.rstrip("\n") + "\n" + "\n".join(defs) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
