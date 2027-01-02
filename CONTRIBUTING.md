# How to add or correct translations

You can help in two ways: check what AI has drafted, or draft what is missing. You need Python 3 and nothing else.

## Check a draft

Only do this for a language you speak well.

1. Read a chapter: `python3 tools/marks.py show CODE "John 3" --beside existing/en/BSB.json`. With `--beside source` you see the Hebrew or Greek instead of the English.
2. Put your corrections in a file such as `fixes.json`: `{"John 3:16": "the right text"}`
3. Add them: `python3 tools/marks.py put CODE fixes.json --made-by ai+human --by YOURNAME --how corrected`
4. When every verse is right, say so: `python3 tools/marks.py review CODE "John 3" --reviewer YOURNAME`
5. Run `python3 tools/check.py CODE` and open a pull request.

Your name is public, so use your GitHub name or any name you like. If this is too technical, open an issue with the verse and what it should say.

It is best when the reviewer is not the person who made the correction, but it isn't required.

## Draft missing books with Claude or another AI

**[AI-GUIDE.md](AI-GUIDE.md) takes you through it step by step**, with text to paste into your AI, also if it can only chat. In short: open the repo in Claude Code, or another AI tool that can run commands, and ask for what you want, for example:

> Translate the book of Obadiah from the Hebrew into Tajik and open a pull request.

New drafts are made from the original Hebrew, Aramaic and Greek, which you can read in [originals](originals/README.md).

The rules for it are in [AGENTS.md](AGENTS.md), which most such tools read by themselves. If yours doesn't, tell it to read that file first. Your part is to choose a language it can really write, and to find a speaker to review it.

## What the marks mean

Every verse has an answer to two questions: who made it, and has a speaker checked it? To avoid repeating the same answer 31,102 times in a file, each file has a `marks` field with one answer for the whole file, and then only the parts that differ:

```json
"marks": {
"all": {"made_by": "ai", "model": "Claude", "how": "converted", "reviewed": "no"},
"Genesis": {"how": "written"},
"John 3:16": {"made_by": "ai+human", "by": "ana", "how": "corrected", "reviewed": "yes", "reviewer": "ana", "date": "2027-01-15", "check": "1f0c9a7be2d4"}
}
```

The closest mark wins, field by field: the verse, then its chapter, then its book, then `all`. A program can read them with `of()` in [`tools/marks.py`](tools/marks.py).

| Field | Values |
|---|---|
| `made_by` | `ai`, `ai+human` (AI wrote it and a person edited it), `human`, or `unknown` |
| `reviewed` | `no`; `yes`, a person who speaks the language has read this verse; or `publisher`, a published Bible whose checking was up to its publisher and which nobody has reviewed here |
| `model`, `by`, `reviewer`, `date` | Which AI wrote it, who wrote or edited it, who reviewed it, and when |
| `how` | `written` from the meaning, `converted` from a related language with word lists and rules, or `corrected` |
| `check` | A short code made from the exact words that were reviewed. If the words change later, the code no longer fits, and `check.py` reports it |

For the published Bibles, `human` means that we know of no use of AI. We have not asked every publisher. The files in `unchanged/` may not be edited, so their marks are only in the `made_by` and `reviewed` columns of [`catalog.csv`](catalog.csv).
