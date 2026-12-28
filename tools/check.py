"""Check the Bibles.

AI-made: 66 books and 31,102 verses, none empty, and the USFM files agree.
Existing: marked as existing, with a licence and a credit, whole chapters, and listed in catalog.csv with the right books and counts.
Unchanged: readable, a no-changes licence, and the books catalog.csv says.
The tracker in README.md, tracker.csv and BIBLES.md agree with catalog.csv.

usage: python3 tools/check.py
"""
import csv
import json
import os
import re
import sys

import tracker

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return json.load(f)


def count(data):
    joined = {(b, c, v) for b, c, v, _ in data["joined"]}
    total = sum(len(verses) for chapters in data["books"].values() for verses in chapters)
    empty = [(b, c, v) for b, chapters in data["books"].items() for c, verses in enumerate(chapters, 1)
             for v, text in enumerate(verses, 1) if not (text or "").strip() and (b, c, v) not in joined]
    return total, len(joined), len(empty)


def main():
    bad = 0
    with open(os.path.join(ROOT, "catalog.csv"), encoding="utf-8", newline="") as f:
        listed = {row["file"]: row for row in csv.DictReader(f)}
    shape = None
    seen = set()
    for code in sorted(os.listdir(os.path.join(ROOT, "ai-made"))):
        path = f"ai-made/{code}/{code}.json"
        data = load(path)
        seen.add(path)
        total, joined, empty = count(data)
        mine = {b: [len(c) for c in chapters] for b, chapters in data["books"].items()}
        shape = shape or mine
        folder = os.path.join(ROOT, "ai-made", code, "usfm")
        lines = 0
        for name in os.listdir(folder):
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                lines += len(re.findall(r"^\\v \d+(?:-\d+)? \S", f.read(), re.M))
        ok = (mine == shape and len(mine) == 66 and total == 31102 and not empty and lines == total - joined
              and data["type"] == "ai-made" and listed.get(path, {}).get("type") == "AI-made")
        bad += not ok
        print("ai-made ", code, "ok" if ok else "PROBLEM", total, "verses", joined, "joined to the verse before")
    for code in sorted(os.listdir(os.path.join(ROOT, "existing"))):
        for name in sorted(os.listdir(os.path.join(ROOT, "existing", code))):
            if not name.endswith(".json"):
                continue
            path = f"existing/{code}/{name}"
            data = load(path)
            seen.add(path)
            total, joined, empty = count(data)
            row = listed.get(path, {})
            have = {tracker.NAME[b] for b in tracker.IDS if b not in row.get("missing_books", "").split()}
            # a Bible in King James numbering has every chapter and verse place, filled or null
            shaped = data["numbering"] != "King James" or all([len(c) for c in v] == shape[b] for b, v in data["books"].items())
            ok = (set(data["books"]) == have and have and shaped and data["type"] == "existing" and data["license"] and data["credit"]
                  and row.get("type") == "Existing" and row.get("license") == data["license"]
                  and row.get("missing_verses") == str(len(data.get("missing_verses", [])))
                  and row.get("verses") == str(total - joined - empty) and "ND" not in data["license"])
            bad += not ok
            print("existing", code, name[:-5], "ok" if ok else "PROBLEM", total - joined - empty, "verses with text")
    for code in sorted(os.listdir(os.path.join(ROOT, "unchanged"))):
        for name in sorted(os.listdir(os.path.join(ROOT, "unchanged", code))):
            path = f"unchanged/{code}/{name}"
            data = load(path)
            seen.add(path)
            row = listed.get(path, {})
            have = {b for b in tracker.IDS if b not in row.get("missing_books", "").split()}
            ok = (row.get("type") == "Unchanged" and "ND" in row.get("license", "") and row.get("credit")
                  and data["translation"]["license"]["derivatives"] == "not-allowed" and have <= {b["id"] for b in data["books"]})
            bad += not ok
            print("unchanged", code, name[:-5], "ok" if ok else "PROBLEM", len(have), "books")
    for name in tracker.stale():
        bad += 1
        print("PROBLEM out of date, run tools/tracker.py:", name)
    for path in sorted(set(listed) - seen):
        bad += 1
        print("PROBLEM listed in catalog.csv but missing:", path)
    sys.exit(bad > 0)


if __name__ == "__main__":
    main()
