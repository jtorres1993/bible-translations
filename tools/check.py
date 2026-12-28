"""Check that every Bible has 66 books and 31,102 verses with none empty, and that the USFM files agree.

usage: python3 tools/check.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    base = os.path.join(ROOT, "bibles")
    bad = 0
    shape = None
    for code in sorted(os.listdir(base)):
        with open(os.path.join(base, code, code + ".json"), encoding="utf-8") as f:
            data = json.load(f)
        joined = {(b, c, v) for b, c, v, _ in data["joined"]}
        mine = {b: [len(c) for c in chapters] for b, chapters in data["books"].items()}
        shape = shape or mine
        total = sum(map(sum, mine.values()))
        empty = [(b, c, v) for b, chapters in data["books"].items() for c, verses in enumerate(chapters, 1)
                 for v, text in enumerate(verses, 1) if not (text or "").strip() and (b, c, v) not in joined]
        folder = os.path.join(base, code, "usfm")
        lines = 0
        for name in os.listdir(folder):
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                lines += len(re.findall(r"^\\v \d+(?:-\d+)? \S", f.read(), re.M))
        ok = mine == shape and len(mine) == 66 and total == 31102 and not empty and lines == total - len(joined)
        bad += not ok
        print(code, "ok" if ok else "PROBLEM", len(mine), "books", total, "verses", len(joined), "joined to the verse before")
    sys.exit(bad > 0)


if __name__ == "__main__":
    main()
