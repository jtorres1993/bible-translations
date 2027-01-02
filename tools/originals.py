"""Write originals/: the Hebrew and Aramaic Old Testament and the Greek New Testament for reading, one page for each book,
with the English Berean Standard Bible under each verse. The texts come from existing/; marks.SOURCES names them.

usage: python3 tools/originals.py
"""
import os

import marks
import tracker

NOTE = {
    "Hebrew": "Westminster Leningrad Codex, public domain. In Daniel 2:4 to 7:28, Ezra 4:8 to 6:18 and 7:12 to 7:26, and Jeremiah 10:11 the language is Aramaic.",
    "Greek": "The SBL Greek New Testament, edited by Michael W. Holmes, © 2010 Society of Biblical Literature and Logos Bible Software, CC BY 4.0. Changed here: put into King James verse numbering, and the signs for the edition's notes left out. Verses it does not have come from the Textus Receptus and are marked. Double square brackets ⟦ ⟧ mark text that the editor does not count as part of the original.",
}


def main():
    folder = os.path.join(marks.ROOT, "originals")
    os.makedirs(folder, exist_ok=True)
    english = marks.load("existing/en/BSB.json")["books"]
    index = []
    for n, book in enumerate(english, 1):
        language = "Hebrew" if tracker.IDS[n - 1] in tracker.OLD else "Greek"
        name = f"{n:02}-{book.lower().replace(' ', '-')}.md"
        out = [f"# {book}: {language} and English", "", NOTE[language] + " English: Berean Standard Bible, public domain.", ""]
        for c, verses in enumerate(english[book], 1):
            out += [f"## {book} {c}", ""]
            for v, text in enumerate(verses, 1):
                out += [f"**{c}:{v}** {marks.original(book, c, v)}<br>", text or "(not in the English)", ""]
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write("\n".join(out))
        index.append(f"- [{book}]({name})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(["# The original texts", "", "The texts that new drafts are translated from, with English under each verse. An AI that can run commands gets the same with `python3 tools/marks.py source \"Ruth 1\"`. For one that only chats, copy a chapter from here. [AI-GUIDE.md](../AI-GUIDE.md) explains how to use them.", "",
                             "These pages are written by `tools/originals.py` from [`HEBWLC.json`](../existing/he/HEBWLC.json), [`GRCSBL.json`](../existing/grc/GRCSBL.json) and, for the few verses those lack, [`HBOSR.json`](../existing/he/HBOSR.json) and [`GRCGTR.json`](../existing/grc/GRCGTR.json).", "",
                             "## Old Testament: Hebrew and Aramaic", "", *index[:39], "", "## New Testament: Greek", "", *index[39:], ""]))


if __name__ == "__main__":
    main()
