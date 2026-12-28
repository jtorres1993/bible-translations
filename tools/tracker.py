"""Write the tracker of what is missing: the part of README.md between the tracker marks, tracker.csv, BIBLES.md and
the progress bars in bars/.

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


def bar(kind, n, total):
    """a progress bar as a picture, because a README on GitHub cannot draw one; the number stands under it"""
    return f'<img src="bars/{kind}-{n}.svg" width="150" height="12" alt="{n} of {total}"><br>{n} of {total}'


def svg(colour, n, total):
    fill = f'<rect width="{max(12, round(150 * n / total))}" height="12" rx="6" fill="{colour}"/>' if n else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="150" height="12" viewBox="0 0 150 12">'
            f'<rect width="150" height="12" rx="6" fill="#8b949e" fill-opacity=".28"/>{fill}</svg>\n')


def bars():
    """every bar there can be: Old Testament, New Testament, and the two for AI drafts"""
    out = {f"bars/old-{n}.svg": svg("#3b7dd8", n, 39) for n in range(40)}
    out.update({f"bars/new-{n}.svg": svg("#2f8f83", n, 27) for n in range(28)})
    out["bars/draft-39.svg"] = out["bars/draft-27.svg"] = svg("#d4a72c", 1, 1)
    return out


def table(langs):
    out = ["| Language | Old Testament | New Testament | Missing |", "|:--|:--|:--|:--|"]
    for x in langs:
        o, n = (sum(i in x["have"] for i in ids) for ids in (OLD, NEW))
        draft = x["kinds"] == {"AI-made"}
        missing = "; ".join(filter(None, (part(OLD, x["have"], "Old Testament"), part(NEW, x["have"], "New Testament"))))
        gone = 66 - len(x["have"])
        note = (f"<details><summary>{gone} book{'s' * (gone > 1)}</summary>{missing}</details>" if gone
                else "✏️ AI draft" if draft else "✅")
        mark = " 🔒" if x["kinds"] == {"Unchanged"} else ""
        out.append(f"| **{x['name']}**{mark} | {bar('draft' if draft else 'old', o, 39)} | {bar('draft' if draft else 'new', n, 27)} | {note} |")
    return "\n".join(out)


def tracker(rows):
    langs = languages(rows)
    whole = [x for x in langs if len(x["have"]) == 66]
    drafts = [x for x in whole if x["kinds"] == {"AI-made"}]
    rest = [x for x in langs if x not in whole]
    testament = [x for x in rest if set(NEW) <= x["have"]]
    books = sum(66 - len(x["have"]) for x in rest)
    return f"""{START}
**{len(langs)} languages** · {len(whole) - len(drafts)} with a whole published Bible · {len(drafts)} with a whole Bible only as an AI draft · {len(testament)} more with the whole New Testament · **{books:,} books still missing**

✅ whole Bible &nbsp; ✏️ AI draft, yellow bars, needs a native speaker &nbsp; 🔒 may be shared but not changed &nbsp; Click a number under "Missing" to see which books.

{table(langs)}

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

Their licence, CC BY-ND, lets anyone share them but not share a changed version. They are here exactly as the [Free Use Bible API](https://bible.helloao.org) gives them, in its format, with their own verse numbers, headings and notes. Two of them, Tausug and Central Sama, come from [CrossWire](https://crosswire.org) instead, with each verse exactly as in its module.

{lines('Unchanged')}
"""


def files():
    rows = catalog()
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        readme = f.read()
    a, b = readme.index(START), readme.index(END) + len(END)
    return {"README.md": readme[:a] + tracker(rows) + readme[b:], "tracker.csv": grid(rows), "BIBLES.md": bibles(rows), **bars()}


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
    os.makedirs(os.path.join(ROOT, "bars"), exist_ok=True)
    for name, text in files().items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="") as f:
            f.write(text)
    print("wrote README.md, tracker.csv, BIBLES.md and bars/")
