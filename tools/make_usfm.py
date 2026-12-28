"""Write one USFM file per book from bibles/<code>/<code>.json.

usage: python3 tools/make_usfm.py [code ...]   (no code = every language)
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDS = ("GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM "
       "EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP "
       "COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV").split()


def number(i):
    # USFM file numbers: 01-39 for the Old Testament, 41-67 for the New
    return i + 1 if i < 39 else i + 2


def book_usfm(book_id, name, chapters, language, joined):
    out = [f"\\id {book_id} {language}, AI-made draft, not checked by a native speaker", "\\usfm 3.0", f"\\h {name}", f"\\mt1 {name}"]
    for c, verses in enumerate(chapters, 1):
        out += [f"\\c {c}", "\\p"]
        for v, text in enumerate(verses, 1):
            if (name, c, v) in joined:
                continue  # printed together with the verse before it
            end = v
            while (name, c, end + 1) in joined:
                end += 1
            label = str(v) if end == v else f"{v}-{end}"
            out.append(f"\\v {label} {text}")
    return "\n".join(out) + "\n"


def main(codes):
    base = os.path.join(ROOT, "bibles")
    for code in codes or sorted(os.listdir(base)):
        with open(os.path.join(base, code, code + ".json"), encoding="utf-8") as f:
            data = json.load(f)
        joined = {(b, c, v) for b, c, v, _ in data["joined"]}
        folder = os.path.join(base, code, "usfm")
        os.makedirs(folder, exist_ok=True)
        for i, (name, chapters) in enumerate(data["books"].items()):
            path = os.path.join(folder, f"{number(i):02d}-{IDS[i]}.usfm")
            with open(path, "w", encoding="utf-8") as f:
                f.write(book_usfm(IDS[i], name, chapters, data["language"], joined))
        print(code, len(data["books"]), "books")


if __name__ == "__main__":
    main(sys.argv[1:])
