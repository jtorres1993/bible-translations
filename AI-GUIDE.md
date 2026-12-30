# Add translations with your own AI

You can use Claude, ChatGPT, Codex, Gemini or any other AI to draft Bible books that no free Bible in a language has yet. This page takes you from choosing a language to sending the work in.

- **[For you](#for-you)** is for the person. It takes a few minutes to read.
- **[For your AI](#for-your-ai)** is the detailed procedure that the AI follows.
- **[When something goes wrong](#when-something-goes-wrong)** covers the common problems.

Everything sent in is published as an unreviewed AI draft until a person who speaks the language has checked it.

## For you

### 1. Choose a language and a book

The [tracker](README.md#tracker-what-is-missing) lists every language with the books it lacks, and starts with the most spoken ones. A good choice is:

- **a language your AI writes well.** Ask it first. AI is often weak in languages with little text online, and it will not always say so.
- **a language you or someone you know can read.** A reviewer is what turns a draft into a translation.
- **something nobody is working on.** Look through the [open pull requests](https://github.com/jtorres1993/bible-translations/pulls) and [issues](https://github.com/jtorres1993/bible-translations/issues). Then open an issue such as "Working on: Tajik, Ruth and Jonah", so that others choose something else.

Start with one short book, such as Ruth, Jonah or Obadiah. It shows quickly whether the quality is good enough to go on.

### 2. Give your AI the task

**If your AI can run commands** (Claude Code, Codex, Cursor, Gemini CLI and similar), you need Git, Python 3 and a GitHub account. Paste this, with your own language and book:

```
Read AI-GUIDE.md and AGENTS.md in https://github.com/jtorres1993/bible-translations and follow them.
Language: LANGUAGE
Book: BOOK
First tell me honestly how well you write this language, and do the language test in the guide.
Stop there and show me the result. If I agree, draft the whole book, check it as the guide says, and open a pull request.
```

**If your AI only chats**, ask for one chapter at a time and paste the English of that chapter from the [Berean Standard Bible](https://berean.bible), which is in the public domain:

```
Translate this Bible chapter from English into LANGUAGE, in natural modern language that people use today.
Translate the full meaning of every verse. Leave nothing out and add no notes or headings.
Don't copy an existing Bible translation, also not from memory.
If you can't write this language reliably, say so and stop.
Answer only with JSON, one entry for each verse: {"Ruth 1:1": "…", "Ruth 1:2": "…"}

(paste the English chapter here)
```

Save each answer as a file. Then follow steps 1, 3, 5, 7 and 8 below yourself, or open an issue, attach the files, and name the AI and its version. Someone else can then add them.

### 3. Look at the result before it is sent

Even if you don't read the language, you can ask the AI to translate a few of its verses back into English, preferably in a new chat that has not seen the original. Compare them with a Bible you know.

### 4. Find a reviewer

Ask a speaker to read a chapter. [CONTRIBUTING.md](CONTRIBUTING.md#check-a-draft) shows how their corrections and their review are recorded.

## For your AI

You are the AI that does the work. [AGENTS.md](AGENTS.md) holds the rules, and they come first. `CODE` below is the language's code in `ai-made/`, and `rw`, `Ruth` and `GPT-6` are only examples.

### Step 1. Get the repo

The whole repo is over 2 GB. This gets the tools, the English Bibles and one language, about 200 MB:

```
git clone --filter=blob:none --sparse https://github.com/jtorres1993/bible-translations
cd bible-translations
git sparse-checkout set tools bars existing/en existing/CODE unchanged/CODE ai-made/CODE
git switch -c CODE-ruth
```

If the person can't push to this repo, fork it on GitHub and clone the fork instead. Then add the original, which you need if there is a conflict later: `git remote add upstream https://github.com/jtorres1993/bible-translations`.

### Step 2. Find out what is missing

```
grep -i "kinyarwanda" tracker.csv speakers.csv
```

- **Code.** If the language is in `tracker.csv`, use the code from there, even if it has two letters. Otherwise use its ISO 639-3 code. A second code for the same language would split it in the tracker.
- **Books.** The first line of `tracker.csv` names the columns. `1` is a published text, `ai` is an AI draft only, `0` is missing. Draft only the books with `0`. To improve a book with `ai`, correct its verses and don't start again.
- **Other people's work.** Check the open pull requests for the same language.

If a draft already exists, `python3 tools/marks.py todo CODE` shows which books and verses are empty. If not, start one:

```
python3 tools/marks.py new CODE "Kinyarwanda" --from "Translated from the Berean Standard Bible (English, public domain)"
```

`--from` is shown publicly as the credit. Name every text you work from, with its licence.

**Which texts you may work from:** public domain, CC0, CC BY and CC BY-SA. Not texts that forbid changes (ND) or commercial use (NC), and not copyrighted Bibles. The `license` field of each file in `existing/` says which it is. Drafts are published under CC BY-SA 4.0.

### Step 3. Test yourself in the language

Do this before you draft a book. Fluent-looking text can still be wrong.

1. Translate about ten varied verses from the English: some story, some poetry, some teaching. John 3:14-18, Psalm 23:1-3 and Ruth 1:1-2 work well.
2. In a separate pass, without looking at the English, translate your verses back into English. Then compare. Note every changed, lost or added meaning.
3. If the language has published books in `existing/CODE/`, translate a few verses that it has, and only then read the published ones: `python3 tools/marks.py show existing/CODE/FILE.json "John 3:14-18"`. Look for wrong grammar, invented words, words of a neighbouring language and a wrong script or spelling.
4. Tell the person plainly what you found.

**Stop if** you mix in a related language, guess at word forms, or can't explain your own grammar. Say so. That is a useful result, and no draft is better than a misleading one.

### Step 4. Fix the names and key terms

Make a word list outside the repo before the first chapter and use it to the end. Most inconsistencies in long drafts come from skipping this.

- **Names** of people and places. If the language has a published New Testament or other books in `existing/CODE/` or `unchanged/CODE/`, use its spelling. Looking up names is fine. Copying its sentences is not.
- **Terms:** LORD (the divine name), Lord, God, LORD of Hosts, Spirit, covenant, law, sin, grace, righteousness, sacrifice and each kind of offering, altar, tabernacle, temple, priest, prophet, Sheol, Christ or Messiah.
- **Style:** spelling standard, script, level of formality, how God is addressed, quotation marks and quotes inside quotes.
- **Phrases that come back:** "declares the LORD", "This is what the LORD says", "the word of the LORD came to me".

Add to the list whenever you settle something new. If you work over several sessions, read it again at the start of each one.

### Step 5. Translate one chapter at a time

Read the English:

```
python3 tools/marks.py show existing/en/BSB.json "Ruth 1"
```

Write the chapter to a file **outside the repo**, such as `../work/ruth-1.json`:

```json
{
"Ruth 1:1": "…",
"Ruth 1:2": "…"
}
```

- Use English book names as in `tracker.csv` ("Song of Solomon", "1 Samuel", "Psalms") and King James chapter and verse numbers.
- Write each verse yourself, from its meaning. Don't build it by swapping words, and don't summarise.
- Every verse needs its own text. Don't move part of a verse to its neighbour, unless the grammar forces you to.
- Leave out headings, footnotes, verse numbers and remarks. Psalm titles such as "A Psalm of David" are part of verse 1 here, as in the English file, so translate them too.
- The Berean Standard Bible leaves out 16 New Testament verses, such as Matthew 17:21 and Acts 8:37. They show as "(no text)". Translate those from `existing/en/KJV.json` and name the King James Version in the credit.
- If you can't translate a verse, leave it out of the file and tell the person. An empty verse is shown as missing, and a guess is not.

Add the chapter:

```
python3 tools/marks.py put CODE ../work/ruth-1.json --made-by ai --model "GPT-6 (Codex)"
```

Give your real model name and version. Use `--how converted` if you turned a text in a related language into this one with word lists and rules, and leave it out if you wrote the verses. The tool stops at a wrong verse number or an empty verse and then adds nothing, so correct the file and run it again.

Commit after each chapter or book. If you are interrupted, `todo` shows where to go on.

### Step 6. Check your work

Read each chapter again beside the English, as if someone else had written it:

```
python3 tools/marks.py show CODE "Ruth 1" --beside existing/en/BSB.json
```

Go through this list for the whole book:

- [ ] Every sentence of the English is there: each name, number, "not" and question.
- [ ] Nothing was added or explained.
- [ ] It is clear who speaks, and who "he" and "they" are.
- [ ] Names and terms match your word list. Search for other spellings.
- [ ] Opening and closing quotation marks match. A speech may run over several verses.
- [ ] No English, no other language and no wrong script is left in the text.
- [ ] Verses that are much shorter or longer than usual beside the English are right.
- [ ] No two neighbouring verses have the same text by mistake.

A short script of your own finds the last five quickly. Then translate at least ten verses from different chapters back into English without looking, compare, and correct what is wrong everywhere it occurs, not only in those ten.

Correct verses with `put` again, in a file that holds only the changed verses.

**Your check is not a review.** Never use `python3 tools/marks.py review` for it.

### Step 7. Run the check

```
python3 tools/check.py CODE
```

It must say `ok` and must not print `PROBLEM`. It tests numbering, marks and lists. It can't tell whether the translation is good.

For a new language, add one row by hand at the end of the table under "AI-made drafts" in `README.md`: the language, its code, how it was made and an honest word on how it reads. For more books in a language that is there, update its row. Change nothing else in `README.md` by hand, also not the totals. The tools write the tracker, and the maintainer keeps the totals.

You may add the number of speakers to `speakers.csv` if you can name an open source for it.

### Step 8. Send it in

One pull request holds one language. A single book is enough, and small ones are easier to review.

```
git status
git add -A
git commit -m "Kinyarwanda: AI draft of Ruth"
git push -u origin CODE-ruth
```

`git status` should list only `ai-made/CODE/`, `README.md`, `catalog.csv`, `tracker.csv`, sometimes `BIBLES.md`, `bars/` and `speakers.csv`. If `existing/` or `unchanged/` is there, undo that.

Open the pull request against `main` and fill in the [template](.github/PULL_REQUEST_TEMPLATE.md): the books, the AI, the texts used, how you checked, and what you are unsure about. Name the weak places openly. They tell a reviewer where to start. Don't put private details of the person in it.

## When something goes wrong

**The pull request has conflicts.** Several files list all languages, so this happens whenever another draft was added first. Don't merge those lists by hand. Take them from `main` and let the tool write them again:

```
git fetch origin main
git merge origin/main
git checkout origin/main -- README.md catalog.csv tracker.csv BIBLES.md
python3 tools/marks.py refresh CODE
python3 tools/check.py CODE
```

In a fork, write `upstream` instead of `origin` in the first three commands. If `git merge` reports no conflict, still run the rest. Then put your row back into the README table, and finish with `git add -A`, `git commit` and `git push`. If `ai-made/CODE/` itself has a conflict, someone else changed the same language. Stop and ask the person which text to keep.

| Message | What to do |
|---|---|
| `… is not a verse in King James numbering` | Compare the numbers with `show existing/en/KJV.json "Ruth 1"`. Other Bibles number some Psalms and prophets differently. |
| `… has no text` | Remove the empty entry from the file. |
| `… was written or reviewed by a person` | Leave that verse as it is and tell the person. |
| `… is joined to the verse before it` | Its text already stands in the verse before. Leave it out of your file. |
| `ai-made/CODE already exists` | A draft is there. Go on with `todo` and `put`. |
| `PROBLEM out of date` | Run `python3 tools/marks.py refresh CODE`. |
| `PROBLEM` after a language | The reason stands at the end of the line. If none is given, run `refresh` too. |
| `No such file or directory: … existing/en/KJV.json` | The folder is not in your partial copy. Run `git sparse-checkout add existing/en`. |

Anything else: open an [issue](https://github.com/jtorres1993/bible-translations/issues) with the command and its message.
