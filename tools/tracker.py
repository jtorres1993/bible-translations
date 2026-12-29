"""Write the tracker of what is missing: the parts of README.md between the tracker marks and the sources marks,
tracker.csv, BIBLES.md and the progress bars in bars/.

Everything comes from catalog.csv, and the number of speakers from speakers.csv. A book counts as present when at least one Bible in the language has it.

usage: python3 tools/tracker.py          write the files
       python3 tools/tracker.py check    say whether they are up to date
"""
import csv
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!-- TRACKER START: written by tools/tracker.py -->", "<!-- TRACKER END -->"
S_START, S_END = "<!-- SOURCES START: written by tools/tracker.py -->", "<!-- SOURCES END -->"
# the collections named in the `source` column of catalog.csv
SOURCES = {
    "Free Use Bible API": ("https://bible.helloao.org", "By AO Lab ([source code](https://github.com/HelloAOLab/bible-api)). Its own sources are listed below."),
    "Door43": ("https://git.door43.org", "Where unfoldingWord, Wycliffe Associates, Yayasan BahtraKu, Door43 World Missions Community and others publish their translations"),
    "CrossWire": ("https://crosswire.org", "The CrossWire Bible Society's SWORD modules, taken from an [open mirror](https://github.com/andresmessina-SDG/scriptura-sword-mirror)"),
    "fetch(bible)": ("https://github.com/gracious-tech/fetch_collection", "By Gracious Tech, with the publishers' own files, many of them from [open.bible](https://open.bible)"),
    "eBible corpus": ("https://github.com/BibleNLP/ebible", "By BibleNLP, made from the Bibles on [eBible.org](https://ebible.org)"),
    "Holy Bible XML": ("https://github.com/Beblia/Holy-Bible-XML-Format", "By Beblia"),
    "Bible Databases": ("https://github.com/scrollmapper/bible_databases", "By scrollmapper"),
    "GitHub project": ("", ""),
}
HOSTS = {"ebible.org": "eBible.org", "app.library.bible": "Digital Bible Library", "www.wordproject.org": "Word Project",
         "ibtrussia.org": "Institute for Bible Translation, Russia", "berean.bible": "Berean Bible", "bible.helloao.org": "AO Lab"}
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


def speakers():
    """{code: (number or None, source)}; a language without a line, or with an empty one, is shown without a number"""
    with open(os.path.join(ROOT, "speakers.csv"), encoding="utf-8", newline="") as f:
        return {r["code"]: (int(r["speakers"]) if r["speakers"] else None, r["source"]) for r in csv.DictReader(f)}


def people(x):
    """1300000 as '1.3 million'"""
    n = x["speakers"]
    if n is None:
        return "none today" if x["speakers_source"] == "none today" else ""
    for size, word in ((10**9, " billion"), (10**6, " million")):
        if n >= size:
            return f"{n / size:.1f}".removesuffix(".0") + word
    return f"{n:,}"


def languages(rows):
    """[{code, name, speakers, have, ai, kinds}], by name"""
    found, count = {}, speakers()
    for r in rows:
        x = found.setdefault(r["code"], {"code": r["code"], "name": r["language"], "have": set(), "ai": set(), "reviewed": 0, "verses": 0, "kinds": set()})
        books = set(IDS) - set(r["missing_books"].split())
        x["have"] |= books
        if r["type"] == "AI-made":
            x["ai"] |= books
            x["reviewed"], x["verses"] = int(r["reviewed"]), int(r["verses"])
        else:
            x["published"] = x.get("published", set()) | books
        x["kinds"].add(r["type"])
    for x in found.values():
        x["speakers"], x["speakers_source"] = count.get(x["code"], (None, ""))
        x["ai"] -= x.get("published", set())  # the books this language has only as an AI draft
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


def mixed(testament, x, ids):
    """the bar for a Testament that is partly published and partly an AI draft: two colours"""
    total, have, ai = len(ids), sum(i in x["have"] for i in ids), sum(i in x["ai"] for i in ids)
    if not ai:
        return bar(testament, have, total)
    if ai == have:
        return bar("draft-" + testament, have, total)
    return bar(f"mix-{testament}-{have - ai}", have, total)


def two(colour, published, n, total):
    """published books in the Testament's colour, then those that are only an AI draft in yellow"""
    a, b = round(150 * published / total), round(150 * n / total)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="150" height="12" viewBox="0 0 150 12">'
            '<clipPath id="c"><rect width="150" height="12" rx="6"/></clipPath><g clip-path="url(#c)">'
            f'<rect width="150" height="12" fill="#8b949e" fill-opacity=".28"/><rect width="{b}" height="12" fill="#d4a72c"/>'
            f'<rect width="{a}" height="12" fill="{colour}"/></g></svg>\n')


def svg(colour, n, total):
    fill = f'<rect width="{max(12, round(150 * n / total))}" height="12" rx="6" fill="{colour}"/>' if n else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="150" height="12" viewBox="0 0 150 12">'
            f'<rect width="150" height="12" rx="6" fill="#8b949e" fill-opacity=".28"/>{fill}</svg>\n')


def bars(langs):
    """every bar there can be: Old Testament, New Testament, and the two for AI drafts; and the mixed ones in use"""
    out = {f"bars/old-{n}.svg": svg("#3b7dd8", n, 39) for n in range(40)}
    out.update({f"bars/new-{n}.svg": svg("#2f8f83", n, 27) for n in range(28)})
    out.update({f"bars/draft-old-{n}.svg": svg("#d4a72c", n, 39) for n in range(40)})
    out.update({f"bars/draft-new-{n}.svg": svg("#d4a72c", n, 27) for n in range(28)})
    for x in langs:
        for name, ids, colour in (("old", OLD, "#3b7dd8"), ("new", NEW, "#2f8f83")):
            n, ai = sum(i in x["have"] for i in ids), sum(i in x["ai"] for i in ids)
            if 0 < ai < n:
                out[f"bars/mix-{name}-{n - ai}-{n}.svg"] = two(colour, n - ai, n, len(ids))
    return out


def table(langs):
    out = ["| Language | Speakers | Old Testament | New Testament | Missing |", "|:--|--:|:--|:--|:--|"]
    for x in langs:
        draft = x["kinds"] == {"AI-made"}
        missing = "; ".join(filter(None, (part(OLD, x["have"], "Old Testament"), part(NEW, x["have"], "New Testament"))))
        gone = 66 - len(x["have"])
        note = (f"<details><summary>{gone} book{'s' * (gone > 1)}</summary>{missing}</details>" if gone
                else "" if x["ai"] else "✅")
        if x["ai"]:
            books = "" if draft else f", {len(x['ai'])} book{'s' * (len(x['ai']) > 1)}"
            seen = f"{x['reviewed']:,} of {x['verses']:,} verses reviewed" if x["reviewed"] else "not reviewed yet"
            note += f"✏️ AI draft{books}, {seen}"
        mark = " 🔒" if x["kinds"] == {"Unchanged"} else ""
        out.append(f"| **{x['name']}**{mark} | {people(x)} | {mixed('old', x, OLD)} | {mixed('new', x, NEW)} | {note} |")
    return "\n".join(out)


def wanted(langs, most=25):
    """the most spoken languages that still lack books"""
    out = ["| | Language | Speakers | Books missing |", "|--:|:--|--:|:--|"]
    rest = sorted((x for x in langs if len(x["have"]) < 66 and x["speakers"]), key=lambda x: (-x["speakers"], x["name"]))
    for i, x in enumerate(rest[:most], 1):
        o, n = (sum(b not in x["have"] for b in ids) for ids in (OLD, NEW))
        out.append(f"| {i} | {x['name']} | {people(x)} | " + ", ".join(filter(None, (f"{o} of the Old Testament" if o else "", f"{n} of the New Testament" if n else ""))) + " |")
    return "\n".join(out)


def tracker(rows):
    langs = languages(rows)
    whole = [x for x in langs if len(x["have"]) == 66]
    drafts = [x for x in whole if x["ai"]]
    rest = [x for x in langs if x not in whole]
    testament = [x for x in rest if set(NEW) <= x["have"]]
    books = sum(66 - len(x["have"]) for x in rest)
    return f"""{START}
**{len(langs)} languages** · {len(whole) - len(drafts)} with a whole published Bible · {len(drafts)} with a whole Bible only thanks to an AI draft · {len(testament)} more with the whole New Testament · **{books:,} books still missing**

✅ whole Bible &nbsp; ✏️ AI draft, the yellow part of a bar, needs a speaker to review it &nbsp; 🔒 may be shared but not changed &nbsp; Click a number under "Missing" to see which books.

### Most spoken languages with books missing

{wanted(langs)}

### Every language

{table(langs)}

**Speakers** are rounded estimates and some are years old. They come from [Unicode CLDR](https://github.com/unicode-org/cldr-json), which counts everyone who uses the language, and from the [ASJP Database](https://asjp.clld.org) (Wichmann, Holman and Brown, CC BY 4.0), which mostly counts first-language speakers. A few come from [Joshua Project](https://joshuaproject.net) and Wikipedia. [`speakers.csv`](speakers.csv) names the source of each number. An empty cell means we have none.

[`tracker.csv`](tracker.csv) has the same information book by book, one column for each of the 66 books: `1` for a published text, `ai` for an AI draft only, `0` for missing.
{END}"""


def grid(rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["code", "language", "speakers", "books", "old_testament", "new_testament", "only_ai_draft"] + NAMES)
    for x in languages(rows):
        w.writerow([x["code"], x["name"], "" if x["speakers"] is None else x["speakers"], len(x["have"]), sum(i in x["have"] for i in OLD), sum(i in x["have"] for i in NEW),
                    "yes" if x["kinds"] == {"AI-made"} else "no"] + ["ai" if i in x["ai"] else int(i in x["have"]) for i in IDS])
    return out.getvalue()


def host(link):
    name = link.split("/")[2]
    return HOSTS.get(name, name.removeprefix("www."))


def source(r):
    """where one Bible came from, as links; one from the Free Use Bible API links to its page at the first publisher"""
    if r["source"] == "Free Use Bible API":
        return f"[{host(r['source_link'])}]({r['source_link']}), through the Free Use Bible API"
    if r["source"] == "GitHub project":
        return f"[{r['source_link'].split('github.com/')[1]}]({r['source_link']})"
    if r["source"] == "Door43":
        return f"[Door43]({r['source_link']})"
    return " and ".join(f"[{s}]({SOURCES[s][0]})" for s in r["source"].split("; "))


def sources(rows):
    """the collections with how many Bibles each gave; one put together from two copies counts in both"""
    rows = [r for r in rows if r["type"] != "AI-made"]
    out = [S_START, "| Collection | Bibles | About it |", "|:--|--:|:--|"]
    count = {s: sum(s in r["source"].split("; ") for r in rows) for s in SOURCES}
    for s in sorted(SOURCES, key=lambda s: -count[s]):
        link, about = SOURCES[s]
        if link:
            out.append(f"| **[{s}]({link})** | {count[s]} | {about} |")
        else:
            links = sorted({r["source_link"] for r in rows if r["source"] == s}, key=str.lower)
            out.append(f"| **Single projects on GitHub** | {count[s]} | " + ", ".join(f"[{u.split('github.com/')[1]}]({u})" for u in links) + " |")
    first = {}
    for r in rows:
        if r["source"] == "Free Use Bible API":
            first[host(r["source_link"])] = first.get(host(r["source_link"]), 0) + 1
    out += ["", "The Free Use Bible API gathers its Bibles from other publishers too. The ones here came to it from "
            + ", ".join(f"{h} ({n})" for h, n in sorted(first.items(), key=lambda x: (-x[1], x[0]))) + ".", S_END]
    return "\n".join(out)


def bibles(rows):
    def lines(kind):
        out = ["| Language | Code | Bible | Year | Books | Licence | Where it came from |", "|---|---|---|---|---|---|---|"]
        for r in rows:
            if r["type"] == kind:
                name = r["name"].replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
                out.append(f"| {r['language']} | `{r['code']}` | [{name}]({r['file']}) | {r['year']} | {r['books']} | {r['license']} | {source(r)} |")
        return "\n".join(out)
    count = {k: sum(r["type"] == k for r in rows) for k in ("Existing", "Unchanged")}
    return f"""# Existing Bibles

These were published by others and were not made by this project. Each keeps its own licence, so check it before you reuse one. The last column says where each one was taken from. The full credit is in [`catalog.csv`](catalog.csv). This list is written by `tools/tracker.py`.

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
    readme = readme[:a] + tracker(rows) + readme[b:]
    a, b = readme.index(S_START), readme.index(S_END) + len(S_END)
    return {"README.md": readme[:a] + sources(rows) + readme[b:], "tracker.csv": grid(rows), "BIBLES.md": bibles(rows), **bars(languages(rows))}


def write():
    os.makedirs(os.path.join(ROOT, "bars"), exist_ok=True)
    for name, text in files().items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="") as f:
            f.write(text)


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
    write()
    print("wrote README.md, tracker.csv, BIBLES.md and bars/")
