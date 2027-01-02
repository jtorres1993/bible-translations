"""Who made each verse, and whether a person who speaks the language has checked it.

Every file in ai-made/ and existing/ has a `marks` field. "all" is the answer for the whole file. A mark for a book
("John"), a chapter ("John 3") or a verse ("John 3:16") changes it for that part, field by field:

  "marks": {
  "all": {"made_by": "ai", "model": "Claude", "how": "converted", "reviewed": "no"},
  "Genesis": {"how": "written"},
  "John 3:16": {"made_by": "ai+human", "by": "ana", "reviewed": "yes", "reviewer": "ana", "date": "2027-01-15", "check": "1f0c9a7be2d4"}
  }

usage:
  python3 tools/marks.py source "John 3"                                      read the Hebrew or Greek, with an English Bible under it
  python3 tools/marks.py show CODE "John 3" [--beside existing/en/BSB.json]   read verses with their marks; --beside source for the original
  python3 tools/marks.py todo CODE                                            what is missing and what is not reviewed
  python3 tools/marks.py new CODE "Language" --from "which text it is based on"          start an AI-made draft
  python3 tools/marks.py put CODE verses.json --made-by ai --model "Claude" [--how written]   add or change verses
  python3 tools/marks.py put CODE verses.json --made-by human --by NAME
  python3 tools/marks.py review CODE "John 3" --reviewer NAME                 a speaker has read these and they are right
  python3 tools/marks.py refresh CODE                                         write the USFM, catalog.csv and the tracker again, for example after a merge

verses.json is {"John 3:16": "text", ...}. CODE is a folder in ai-made/. Only a person who speaks the language may use
`review`. AI must not, even when it has checked its own work.
"""
import argparse
import csv
import datetime
import hashlib
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MADE = {"ai": "AI", "ai+human": "AI, then edited by a person", "human": "a person", "unknown": "not known"}
REVIEWED = {"no": "not reviewed", "yes": "reviewed by a speaker", "publisher": "left to its publisher, not reviewed here"}
# the texts to translate from: the first one that has the verse
SOURCES = (("Hebrew", "existing/he/HEBWLC.json"), ("Hebrew, Solid Rock text", "existing/he/HBOSR.json"),
           ("Greek", "existing/grc/GRCSBL.json"), ("Greek, Textus Receptus", "existing/grc/GRCGTR.json"))
ENOUGH = 0.9  # a book counts as present from nine tenths of its verses


def fingerprint(text):
    """a short code for the exact words a reviewer saw: when the words change, the review no longer holds"""
    return hashlib.sha256(unicodedata.normalize("NFC", text).encode("utf-8")).hexdigest()[:12]


def of(data, book, chapter, verse):
    """the marks of one verse: the file's, then the book's, the chapter's and the verse's own on top"""
    marks, out = data["marks"], {}
    for key in ("all", book, f"{book} {chapter}", f"{book} {chapter}:{verse}"):
        out.update(marks.get(key, {}))
    return out


def problems(data):
    """what is wrong with a file's marks, as sentences"""
    bad = []
    if not {"made_by", "reviewed"} <= set(data.get("marks", {}).get("all", {})):
        return ["no mark for the whole file"]
    for key, mark in data["marks"].items():
        spot = None if key == "all" else re.fullmatch(r"(.+?)(?: (\d+)(?::(\d+))?)?", key)
        if spot:
            book, c, v = spot[1], int(spot[2] or 0), int(spot[3] or 0)
            chapters = data["books"].get(book)
            if chapters is None or c > len(chapters) or (v and v > len(chapters[c - 1])):
                bad.append(f"{key}: no such place in this file")
                continue
        if mark.get("made_by", "ai") not in MADE or mark.get("reviewed", "no") not in REVIEWED:
            bad.append(f"{key}: unknown value")
        if mark.get("made_by") in ("human", "ai+human") and key != "all" and not mark.get("by"):
            bad.append(f"{key}: says a person made it, but not who")
        if mark.get("reviewed") == "yes":
            if not (spot and v):
                bad.append(f"{key}: a review is recorded verse by verse")
            elif not (mark.get("reviewer") and mark.get("date")):
                bad.append(f"{key}: reviewed, but not by whom or when")
            elif mark.get("check") != fingerprint(chapters[c - 1][v - 1] or ""):
                bad.append(f"{key}: the text has changed since it was reviewed")
    return bad


def reviewed(data):
    """how many verses a speaker has reviewed"""
    return sum(m.get("reviewed") == "yes" for m in data["marks"].values())


def dump(data, path):
    """one verse on each line, and one mark on each line"""
    keep = {k: ("\0MARKS" if k == "marks" else v) for k, v in data.items()}
    text = json.dumps(keep, ensure_ascii=False, indent=0)
    lines = ",\n".join(json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) for k, v in data["marks"].items())
    text = text.replace('"\\u0000MARKS"', "{\n" + lines + "\n}", 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def load(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return json.load(f)


def shape():
    """the King James chapters and verses, {book: [verses in each chapter]}"""
    return {b: [len(c) for c in chapters] for b, chapters in load("existing/en/KJV.json")["books"].items()}


def present(data, book):
    joined = {(b, c, v) for b, c, v, _ in data["joined"]}
    chapters = data["books"].get(book, [])
    places = [(c, v) for c, verses in enumerate(chapters, 1) for v in range(1, len(verses) + 1)]
    return bool(places) and sum(bool(chapters[c - 1][v - 1]) or (book, c, v) in joined for c, v in places) >= ENOUGH * len(places)


def row(data, old):
    """the line of catalog.csv for an AI-made draft"""
    import tracker
    have = [i for i in tracker.IDS if present(data, tracker.NAME[i])]
    verses = sum(bool(t) for chapters in data["books"].values() for c in chapters for t in c)
    line = {"type": "AI-made", "code": data["code"], "language": data["language"], "name": data["language"] + " draft",
            "year": str(datetime.date.today().year), "license": data["license"], "missing_verses": "0", "source": "This project", "source_link": ""}
    line.update(old or {})
    line.update({"credit": data["source"], "verses": str(verses), "books": str(len(have)), "missing_books": " ".join(i for i in tracker.IDS if i not in have),
                 "file": f"ai-made/{data['code']}/{data['code']}.json", "made_by": data["marks"]["all"]["made_by"], "reviewed": str(reviewed(data))})
    return line


def save(data):
    """write a draft and everything that is made from it"""
    import make_usfm
    import tracker
    code = data["code"]
    folder = os.path.join(ROOT, "ai-made", code)
    os.makedirs(folder, exist_ok=True)
    dump(data, os.path.join(folder, code + ".json"))
    make_usfm.main([code])
    rows = tracker.catalog()
    fields = list(rows[0])
    old = next((r for r in rows if r["type"] == "AI-made" and r["code"] == code), None)
    rows = [r for r in rows if r is not old] + [row(data, old)]
    order = ["AI-made", "Existing", "Unchanged"]
    rows.sort(key=lambda r: (order.index(r["type"]), r["language"].lower(), r["file"]))
    with open(os.path.join(ROOT, "catalog.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    tracker.write()


def verse_key(key):
    m = re.fullmatch(r"(.+) (\d+):(\d+)", key)
    if not m:
        sys.exit(f"not a verse: {key!r}. Write it like 'John 3:16', with the English name of the book")
    return m[1], int(m[2]), int(m[3])


def select(data, ref):
    """the verses of "John", "John 3", "John 3:16" or "John 3:16-18" """
    m = re.fullmatch(r"(.+?)(?: (\d+)(?::(\d+)(?:-(\d+))?)?)?", ref)
    book, c, a, b = m[1], int(m[2] or 0), int(m[3] or 0), int(m[4] or m[3] or 0)
    chapters = data["books"].get(book)
    if chapters is None or c > len(chapters):
        sys.exit(f"{ref} is not in this file")
    return [(book, n, v) for n in ([c] if c else range(1, len(chapters) + 1)) for v in range(1, len(chapters[n - 1]) + 1)
            if not a or a <= v <= b]


def original(book, c, v, files={}):
    """the verse in Hebrew, Aramaic or Greek, with the name of the text when it is not the main one"""
    for name, path in SOURCES:
        if path not in files:
            files[path] = load(path)
        data = files[path]
        if book in data["books"]:
            text = data["books"][book][c - 1][v - 1]
            into = next((j[3] for j in data["joined"] if j[:3] == [book, c, v]), None)
            if text:
                text = re.sub(r"[⸀⸁⸂⸃⸄⸅⸆⸉⸊⸋⸌{}0-9]", "", text).strip()  # the signs that point to an edition's notes
                return text if "," not in name else f"[{name}] {text}"
            if into:
                return f"(in verse {into})"
    return "(no text)"


def source(args):
    english = load("existing/en/BSB.json")
    if args.ref.split(":")[0].rstrip("0123456789 ") not in english["books"] and args.ref not in english["books"]:
        sys.exit(f"{args.ref} is not in the Bible. Write it like 'Ruth 1', with the English name of the book")
    for book, c, v in select(english, args.ref):
        print(f"{book} {c}:{v} {original(book, c, v)}")
        if not args.only:
            print("     " + (english["books"][book][c - 1][v - 1] or "(not in the English)"))


def show(args):
    data = load(args.code if args.code.endswith(".json") else f"ai-made/{args.code}/{args.code}.json")
    beside = load(args.beside)["books"] if args.beside and args.beside != "source" else None
    for book, c, v in select(data, args.ref):
        mark = of(data, book, c, v)
        print(f"{book} {c}:{v} [{MADE[mark['made_by']]}; {REVIEWED[mark['reviewed']]}] {data['books'][book][c - 1][v - 1] or '(no text)'}")
        if args.beside == "source":
            print("     " + original(book, c, v))
        elif beside:
            try:
                print("    ", beside[book][c - 1][v - 1])
            except (KeyError, IndexError):
                print("     (not in the other Bible)")


def todo(args):
    data = load(f"ai-made/{args.code}/{args.code}.json")
    joined = {(b, c, v) for b, c, v, _ in data["joined"]}
    print(f"{'Book':18}{'verses':>8}{'no text':>9}{'to review':>11}")
    for book, counts in shape().items():
        chapters = data["books"].get(book)
        if not chapters:
            print(f"{book:18}{sum(counts):8}{sum(counts):9}{0:11}")
            continue
        spots = [(c, v, t) for c, verses in enumerate(chapters, 1) for v, t in enumerate(verses, 1) if (book, c, v) not in joined]
        print(f"{book:18}{len(spots):8}{sum(not t for _, _, t in spots):9}{sum(bool(t) and of(data, book, c, v)['reviewed'] == 'no' for c, v, t in spots):11}")


def new(args):
    if not re.fullmatch(r"[a-z]{2,3}(-[a-z0-9]+)*", args.code):
        sys.exit("the code must be the language's ISO 639-3 code, such as 'kmr'")
    if os.path.exists(os.path.join(ROOT, "ai-made", args.code)):
        sys.exit(f"ai-made/{args.code} already exists")
    save({"code": args.code, "language": args.language, "type": "ai-made", "status": "AI-made draft, not checked by a native speaker",
          "license": "CC BY-SA 4.0", "source": getattr(args, "from"), "numbering": "King James",
          "marks": {"all": {"made_by": "ai", "reviewed": "no"}}, "joined": [], "books": {}})


def put(args):
    if args.made_by == "ai" and not args.model:
        sys.exit("say which AI wrote the verses with --model")
    if args.made_by != "ai" and not args.by:
        sys.exit("say who wrote the verses with --by")
    data = load(f"ai-made/{args.code}/{args.code}.json")
    with open(args.verses, encoding="utf-8") as f:
        verses = json.load(f)
    counts = shape()
    changed = 0
    for key, text in verses.items():
        book, c, v = verse_key(key)
        if book not in counts or not 1 <= c <= len(counts[book]) or not 1 <= v <= counts[book][c - 1]:
            sys.exit(f"{key} is not a verse in King James numbering")
        if not isinstance(text, str) or not text.strip():
            sys.exit(f"{key} has no text")
        text = unicodedata.normalize("NFC", " ".join(text.split()))
        if any(j[:3] == [book, c, v] for j in data["joined"]):
            sys.exit(f"{key} is joined to the verse before it. Take it out of `joined` first")
        if book not in data["books"]:
            data["books"][book] = [[None] * n for n in counts[book]]
        old = data["books"][book][c - 1][v - 1]
        if old == text:
            continue
        mark = of(data, book, c, v)
        if old and args.made_by == "ai" and not args.replace and (mark["reviewed"] == "yes" or mark["made_by"] in ("human", "ai+human")):
            sys.exit(f"{key} was written or reviewed by a person. AI should not replace it. A person can allow it with --replace")
        data["books"][book][c - 1][v - 1] = text
        new_mark = {"made_by": args.made_by, "reviewed": "no"}
        if args.model:
            new_mark["model"] = args.model
        if args.by:
            new_mark["by"] = args.by
        new_mark["how"] = args.how
        new_mark["date"] = datetime.date.today().isoformat()
        data["marks"][f"{book} {c}:{v}"] = new_mark
        changed += 1
    data["books"] = {b: data["books"][b] for b in counts if b in data["books"]}
    tidy(data)
    save(data)
    print(changed, "verses changed")


def review(args):
    data = load(f"ai-made/{args.code}/{args.code}.json")
    done = 0
    for book, c, v in select(data, args.ref):
        text = data["books"][book][c - 1][v - 1]
        if text:
            mark = data["marks"].setdefault(f"{book} {c}:{v}", {})
            mark.update({"reviewed": "yes", "reviewer": args.reviewer, "date": datetime.date.today().isoformat(), "check": fingerprint(text)})
            done += 1
    tidy(data)
    save(data)
    print(done, "verses marked as reviewed by", args.reviewer)


def refresh(args):
    save(load(f"ai-made/{args.code}/{args.code}.json"))
    print("wrote everything that is made from", args.code)


def tidy(data):
    """marks in the order of the Bible"""
    order = {b: i for i, b in enumerate(shape())}

    def place(key):
        if key == "all":
            return (-1, 0, 0)
        m = re.fullmatch(r"(.+?)(?: (\d+)(?::(\d+))?)?", key)
        return (order[m[1]], int(m[2] or 0), int(m[3] or 0))
    marks = dict(sorted(data["marks"].items(), key=lambda x: place(x[0])))
    # when every verse of a book has the same mark, one line for the book says it; the same for the whole file
    everything = []
    for book, chapters in data["books"].items():
        spots = [f"{book} {c}:{v}" for c, verses in enumerate(chapters, 1) for v, t in enumerate(verses, 1) if t]
        own = [marks.get(k) for k in spots]
        if spots and own[0] and own[0].get("reviewed") == "no" and all(m == own[0] for m in own):
            for k in [k for k in marks if k.startswith(book + " ")]:
                del marks[k]
            marks[book] = own[0]
        everything.append(marks.get(book))
    if everything and everything[0] and all(m == everything[0] for m in everything) and len(marks) == len(everything) + 1 and set(marks["all"]) <= set(everything[0]):
        marks = {"all": everything[0]}
    # a mark that repeats what the file already says adds nothing
    if len({k for k in marks if k != "all" and marks[k] != marks["all"]}) == 0:
        marks = {"all": marks["all"]}
    data["marks"] = dict(sorted(marks.items(), key=lambda x: place(x[0])))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="command", required=True)
    a = s.add_parser("show"); a.add_argument("code"); a.add_argument("ref"); a.add_argument("--beside")
    a = s.add_parser("source"); a.add_argument("ref"); a.add_argument("--only", action="store_true", help="without the English")
    a = s.add_parser("todo"); a.add_argument("code")
    a = s.add_parser("new"); a.add_argument("code"); a.add_argument("language"); a.add_argument("--from", required=True)
    a = s.add_parser("put"); a.add_argument("code"); a.add_argument("verses")
    a.add_argument("--made-by", choices=["ai", "ai+human", "human"], required=True); a.add_argument("--model"); a.add_argument("--by")
    a.add_argument("--how", choices=["written", "converted", "corrected"], default="written"); a.add_argument("--replace", action="store_true")
    a = s.add_parser("review"); a.add_argument("code"); a.add_argument("ref"); a.add_argument("--reviewer", required=True)
    a = s.add_parser("refresh"); a.add_argument("code")
    args = p.parse_args()
    {"source": source, "show": show, "todo": todo, "new": new, "put": put, "review": review, "refresh": refresh}[args.command](args)


if __name__ == "__main__":
    main()
