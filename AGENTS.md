# Instructions for AI assistants

People use Claude and other AI assistants to add translations here. If you are one, follow this guide. It holds the rules and the short version of the steps. **Read [AI-GUIDE.md](AI-GUIDE.md) before you draft anything:** it explains each step, the language test, how to check your work and what to do about conflicts. For people, [CONTRIBUTING.md](CONTRIBUTING.md) says the same in fewer words.

## What you may change

- **`ai-made/<code>/`**: yes. Drafts written or converted by AI, one language in each folder.
- **`existing/` and `unchanged/`**: no. These are other people's published Bibles.
- **`README.md` between its marks, `BIBLES.md`, `tracker.csv`, `bars/`, `ai-made/<code>/usfm/`**: not by hand. The tools write them.

If a language already has a published New Testament in `existing/`, don't translate those books again. Draft the books it lacks in `ai-made/<code>/`. The tracker then shows both.

## Get only what you need

The whole repo is over 2 GB. This gets the tools, the Hebrew and Greek texts, the English Bibles and one language:

```
git clone --filter=blob:none --sparse https://github.com/jtorres1993/bible-translations
cd bible-translations
git sparse-checkout set tools bars existing/he existing/grc existing/en ai-made/<code>
```

## Steps

1. Look in [`tracker.csv`](tracker.csv) for the language: `1` is a published text, `ai` is an AI draft only, `0` is missing. The `speakers` column shows which languages are used most.
2. New language: `python3 tools/marks.py new CODE "Language" --from "which text it is based on"`. If the language is in `tracker.csv`, use the code from there, and otherwise its ISO 639-3 code. Add a line for it to `speakers.csv` if you can name a source for the number.
3. See what is left: `python3 tools/marks.py todo CODE`.
4. Read the passage in Hebrew or Greek, with English under each verse: `python3 tools/marks.py source "Ruth 1"`.
5. Translate one chapter from the Hebrew or Greek into a file such as `ruth-1.json`, kept outside the repo: `{"Ruth 1:1": "…", "Ruth 1:2": "…"}`. Use the English book names and King James verse numbers.
6. Add it: `python3 tools/marks.py put CODE ruth-1.json --made-by ai --model "your model's name"`.
7. Read it again beside the original and correct it: `python3 tools/marks.py show CODE "Ruth 1" --beside source`. Then do the same with `--beside existing/en/BSB.json`.
8. Run `python3 tools/check.py CODE`, then open a pull request for that language alone. If it conflicts with `main`, [don't merge the lists by hand](AI-GUIDE.md#when-something-goes-wrong).

## Rules

- **Mark your work as yours.** Everything you write is `--made-by ai` with your model's name. If a person corrects your text, that is `--made-by ai+human --by NAME --how corrected`.
- **Never use `review`.** It means that a person who speaks the language has read the verse. Your own checking does not count, however careful. Run it only when that person tells you to, names the verses, and gives you the name to record.
- **Don't replace a person's work.** The tool stops you when a verse was written or reviewed by a person. Only a person decides to use `--replace`.
- **Translate from the original.** The source is the Hebrew and Aramaic Old Testament and the Greek New Testament, which `tools/marks.py source` prints. English and other open Bibles are there to check your understanding, not to be translated. [How to do it](AI-GUIDE.md#step-5-translate-one-chapter-at-a-time).
- **Work from open texts only.** Never copy from a copyrighted Bible, from memory either. If you convert an open text, name it and its licence in `--from`.
- **Stop when you are not able.** If you can't write the language or read the original reliably, say so to the person instead of filling verses with a related language. An empty verse is better than a wrong one that looks finished.
- **Leave nothing out and add nothing.** Translate the whole verse, with no notes or headings in the text.
