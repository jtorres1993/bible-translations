"""Write one USFM file per book.

usage: python3 tools/make_usfm.py [code ...]     AI-made Bibles, into ai-made/<code>/usfm (no code = all of them)
       python3 tools/make_usfm.py existing/<code>/<ID>.json     an existing Bible, into usfm-<ID> beside its file
"""
import json
import os
import sys

import marks
import tracker

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDS = ("GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM "
       "EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP "
       "COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV").split()


def number(i):
    # USFM file numbers: 01-39 for the Old Testament, 41-67 for the New
    return i + 1 if i < 39 else i + 2


def book_usfm(book_id, name, chapters, label, joined):
    out = [f"\\id {book_id} {label}", "\\usfm 3.0", f"\\h {name}", f"\\mt1 {name}"]
    for c, verses in enumerate(chapters, 1):
        out += [f"\\c {c}", "\\p"]
        for v, text in enumerate(verses, 1):
            if (name, c, v) in joined:
                continue  # printed together with the verse before it
            if not text:
                continue  # this edition has no such verse
            end = v
            while (name, c, end + 1) in joined:
                end += 1
            label = str(v) if end == v else f"{v}-{end}"
            out.append(f"\\v {label} {text}")
    return "\n".join(out) + "\n"


def convert(path, folder):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if data["type"] == "ai-made":
        done, total = marks.reviewed(data), sum(bool(t) for chapters in data["books"].values() for c in chapters for t in c)
        label = f"{data['language']}, AI-made draft, " + (f"{done} of {total} verses reviewed by a speaker" if done else "not checked by a native speaker")
    else:
        label = f"{data['language']}, {data['name']}, {data['license']}"
    joined = {(b, c, v) for b, c, v, _ in data["joined"]}
    os.makedirs(folder, exist_ok=True)
    for name, chapters in data["books"].items():
        i = tracker.NAMES.index(name)
        with open(os.path.join(folder, f"{number(i):02d}-{IDS[i]}.usfm"), "w", encoding="utf-8") as f:
            f.write(book_usfm(IDS[i], name, chapters, label, joined))
    print(data["code"], len(data["books"]), "books")


def main(args):
    base = os.path.join(ROOT, "ai-made")
    for arg in args or sorted(os.listdir(base)):
        if arg.endswith(".json"):
            convert(arg, os.path.join(os.path.dirname(arg), "usfm-" + os.path.basename(arg)[:-5]))
        else:
            convert(os.path.join(base, arg, arg + ".json"), os.path.join(base, arg, "usfm"))


if __name__ == "__main__":
    main(sys.argv[1:])
