"""Write the tracker of what is missing: the part of README.md between the tracker marks, tracker.csv and BIBLES.md.

Everything comes from catalog.csv. A book counts as present when at least one Bible in the language has it.

usage: python3 tools/tracker.py          write the files
       python3 tools/tracker.py check    say whether they are up to date
"""
import csv
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!-- TRACKER START: written by tools/tracker.py -->", "<!-- TRACKER END -->"
IDS = ("GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM "
       "EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP "
       "COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV").split()
NAMES = ("Genesis,Exodus,Leviticus,Numbers,Deuteronomy,Joshua,Judges,Ruth,1 Samuel,2 Samuel,1 Kings,2 Kings,1 Chronicles,"
         "2 Chronicles,Ezra,Nehemiah,Esther,Job,Psalms,Proverbs,Ecclesiastes,Song of Solomon,Isaiah,Jeremiah,Lamentations,"
         "Ezekiel,Daniel,Hosea,Joel,Amos,Obadiah,Jonah,Micah,Nahum,Habakkuk,Zephaniah,Haggai,Zechariah,Malachi,Matthew,Mark,"
         "Luke,John,Acts,Romans,1 Corinthians,2 Corinthians,Galatians,Ephesians,Philippians,Colossians,1 Thessalonians,"
         "2 Thessalonians,1 Timothy,2 Timothy,Titus,Philemon,Hebrews,James,1 Peter,2 Peter,1 John,2 John,3 John,Jude,Revelation").split(",")
NAME = dict(zip(IDS, NAMES))
OLD, NEW = IDS[:39], IDS[39:]


def catalog():
    with open(os.path.join(ROOT, "catalog.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def languages(rows):
    """[{code, name, have, draft, locked}], by name"""
    found = {}
    for r in rows:
        x = found.setdefault(r["code"], {"code": r["code"], "name": r["language"], "have": set(), "kinds": set()})
        x["have"] |= set(IDS) - set(r["missing_books"].split())
        x["kinds"].add(r["type"])
    return sorted(found.values(), key=lambda x: (x["name"].lower(), x["code"]))


def part(ids, have, title):
    """what is missing from one Testament, in the fewest words"""
    gone = [i for i in ids if i not in have]
    kept = [i for i in ids if i in have]
    if not gone:
        return ""
    if not kept:
        return f"All of the {title}"
    if len(gone) <= len(kept):
        return ", ".join(NAME[i] for i in gone)
    return f"The {title} except " + ", ".join(NAME[i] for i in kept)


def table(langs):
    out = ["| Language | Code | Old Testament | New Testament | Missing |", "|---|---|---|---|---|"]
    for x in langs:
        o, n = (sum(i in x["have"] for i in ids) for ids in (OLD, NEW))
        missing = "; ".join(filter(None, (part(OLD, x["have"], "Old Testament"), part(NEW, x["have"], "New Testament"))))
        mark = " 🔒" if x["kinds"] == {"Unchanged"} else ""
        out.append(f"| {x['name']}{mark} | `{x['code']}` | {o} of 39 | {n} of 27 | {missing} |")
    return "\n".join(out)


def fold(title, body):
    return f"<details>\n<summary>{title}</summary>\n\n{body}\n\n</details>"


def tracker(rows):
    langs = languages(rows)
    whole = [x for x in langs if len(x["have"]) == 66]
    drafts = [x for x in whole if x["kinds"] == {"AI-made"}]
    done = [x for x in whole if x not in drafts]
    rest = [x for x in langs if x not in whole]
    testament = [x for x in rest if set(NEW) <= x["have"]]
    parts = [x for x in rest if x not in testament]
    books = sum(66 - len(x["have"]) for x in rest)
    return f"""{START}
| Where a language stands | Languages |
|---|---|
| ✅ Whole Bible, published | {len(done)} |
| ✏️ Whole Bible, but only as an AI draft that needs a native speaker | {len(drafts)} |
| 📖 New Testament complete, Old Testament missing or incomplete | {len(testament)} |
| 🧩 New Testament not complete | {len(parts)} |
| **All languages here** | **{len(langs)}** |

**{books:,} books are still missing** in the {len(rest)} languages without a whole Bible here. Open a list to see which.

{fold(f"📖 New Testament complete, Old Testament missing or incomplete: {len(testament)} languages", table(testament))}

{fold(f"🧩 New Testament not complete: {len(parts)} languages", table(parts))}

{fold(f"✏️ Only an AI draft: {len(drafts)} languages", ", ".join(f"{x['name']} (`{x['code']}`)" for x in drafts))}

{fold(f"✅ Whole Bible: {len(done)} languages", ", ".join(f"{x['name']} (`{x['code']}`)" for x in done))}

🔒 means that every Bible we have in that language has a licence that allows no changes, so it can be shared but not corrected or completed.

[`tracker.csv`](tracker.csv) has the same information book by book, one column for each of the 66 books, for sorting and filtering.
{END}"""


def grid(rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["code", "language", "books", "old_testament", "new_testament", "only_ai_draft"] + NAMES)
    for x in languages(rows):
        w.writerow([x["code"], x["name"], len(x["have"]), sum(i in x["have"] for i in OLD), sum(i in x["have"] for i in NEW),
                    "yes" if x["kinds"] == {"AI-made"} else "no"] + [int(i in x["have"]) for i in IDS])
    return out.getvalue()


def bibles(rows):
    def lines(kind):
        out = ["| Language | Code | Bible | Year | Books | Licence |", "|---|---|---|---|---|---|"]
        for r in rows:
            if r["type"] == kind:
                name = r["name"].replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
                out.append(f"| {r['language']} | `{r['code']}` | [{name}]({r['file']}) | {r['year']} | {r['books']} | {r['license']} |")
        return "\n".join(out)
    count = {k: sum(r["type"] == k for r in rows) for k in ("Existing", "Unchanged")}
    return f"""# Existing Bibles

These were published by others and were not made by this project. Each keeps its own licence, so check the last column before you reuse one. The full credit is in [`catalog.csv`](catalog.csv). This list is written by `tools/tracker.py`.

## In this repo's format ({count['Existing']})

{lines('Existing')}

## Unchanged copies ({count['Unchanged']})

Their licence, CC BY-ND 4.0, lets anyone share them but not share a changed version. They are here exactly as the [Free Use Bible API](https://bible.helloao.org) gives them, in its format, with their own verse numbers, headings and notes.

{lines('Unchanged')}
"""


def files():
    rows = catalog()
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        readme = f.read()
    a, b = readme.index(START), readme.index(END) + len(END)
    return {"README.md": readme[:a] + tracker(rows) + readme[b:], "tracker.csv": grid(rows), "BIBLES.md": bibles(rows)}


def stale():
    old = []
    for name, text in files().items():
        path = os.path.join(ROOT, name)
        if not os.path.exists(path) or open(path, encoding="utf-8", newline="").read() != text:
            old.append(name)
    return old


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        old = stale()
        print("out of date: " + ", ".join(old) if old else "up to date")
        sys.exit(bool(old))
    for name, text in files().items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="") as f:
            f.write(text)
        print("wrote", name)
