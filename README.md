# AI Bible drafts

Draft Bibles in twenty languages, made with AI so that native speakers and translators have something to correct and build on.

**No native speaker has checked any of this text.** It contains mistakes, some of which change the meaning. Please don't print it, teach from it or present it as a finished translation until people who speak the language have reviewed it.

Every draft has all 66 books (31,102 verses, King James numbering).

| Code | Language | How it was made | How it reads so far |
|---|---|---|---|
| `kmr` | Kurmanji Kurdish | New text, written verse by verse by AI | Not rated |
| `bho` | Bhojpuri | Converted from the Hindi IRV | Good in the passages sampled |
| `pnb` | Western Punjabi (Shahmukhi) | Converted from the Punjabi IRV | Good in the passages sampled, small grammar slips |
| `skr` | Saraiki | Converted from the Punjabi IRV | Good in the passages sampled, small grammar slips |
| `apd` | Sudanese Arabic | Six books written verse by verse, 60 converted from Van Dyck | Fair in the six books, weak in the rest |
| `apc` | Levantine Arabic | Six books converted from the Sudanese text here, 60 from Van Dyck | Fair in the six books, weak in the rest |
| `arq` | Algerian Arabic | Same as Levantine | Fair in the six books, weak in the rest |
| `aec` | Sa'idi Arabic | Same as Levantine | Fair in the six books, weak in the rest |
| `ayn` | Sanaani Arabic | Same as Levantine | Fair in the six books, weak in the rest |
| `acq` | Ta'izzi-Adeni Arabic (Yemen) | Same as Levantine | Fair in the six books, weak in the rest |
| `acw` | Hijazi Arabic (Saudi Arabia) | Same as Levantine | Fair in the six books, weak in the rest |
| `ayh` | Hadrami Arabic (Yemen) | Same as Levantine | Fair in the six books, weak in the rest |
| `acx` | Omani Arabic | Same as Levantine | Fair in the six books, weak in the rest |
| `abv` | Baharna Arabic (Bahrain) | Same as Levantine | Fair in the six books, weak in the rest |
| `ext` | Extremaduran (Spain) | Converted from the Reina-Valera of 1909 | Good in the passages sampled |
| `jax` | Jambi Malay (Indonesia) | Converted from the old Malay Bible | Fair, some old Malay wording remains |
| `kxd` | Brunei Malay | Converted from the old Malay Bible | Fair, some old Malay wording remains |
| `aiq` | Aimaq (Afghanistan) | Converted from the Persian Bible of 1895 | Weak: everyday grammar, but many bookish Persian words |
| `luz` | Southern Luri (Iran) | Converted from the Persian Bible of 1895 | Weak: many Persian words, and the spelling and verb forms need a speaker |
| `ctg` | Chittagonian | Converted from the Bengali IRV | Weakest: much of it is still standard Bengali |

The six books are Genesis, Exodus, Matthew, Mark, Luke and John. The ratings come from the AI's own reading of samples, not from a speaker.

"Converted" means that word lists and grammar rules turned an open Bible in a related language into this one. The same mistake can therefore repeat across many books, and one fix in a word list can correct many verses. In the weak Arabic books, classical Arabic is still mixed in and some verb forms are wrong. The nine other Arabic dialects share one base with the Sudanese, so they share its mistakes. Omani, Hadrami and Baharna are still very close to one another.

## What is here

- `bibles/<code>/<code>.json`: the whole Bible in one file. `books` holds each book as a list of chapters, and each chapter as a list of verses.
- `bibles/<code>/usfm/`: the same text, one USFM file per book, for Paratext and other translation tools.
- `samples/`: short passages side by side, a quick way to judge a language.
- `sources/`: the word lists and the scripts that did the converting.
- `tools/`: `make_usfm.py` rebuilds the USFM from the JSON, and `check.py` checks that no verse is missing.

In Chittagonian, 8 verses are joined to the verse before them. They are `null` in the JSON and listed under `joined`.

## How to help

If you speak one of these languages, the most useful thing you can do is read a chapter and tell us what is wrong.

- **Report a mistake:** open an issue with the language, the verse, and what it should say.
- **Fix a verse:** edit `bibles/<code>/<code>.json`, run `python3 tools/make_usfm.py <code>` and `python3 tools/check.py`, and open a pull request.
- **Fix a word everywhere:** the lists in `sources/` are plain text. Say in your issue or pull request which word is wrong and what it should be.

Please don't paste text from a copyrighted Bible, even as a correction.

The scripts in `sources/` are published as they were used. They expect a working folder at `/root/w` and the source Bibles in it, which are not included, so they need small changes before they run elsewhere.

## Licence and credits

Everything here is under [Creative Commons Attribution-ShareAlike 4.0](LICENSE) (CC BY-SA 4.0). You may use, change and share it, also commercially, if you credit the sources, say what you changed, and share your version under the same licence.

- **Hindi IRV** (`bho`): © 2017-2019 Bridge Connectivity Solutions, eBible.org, CC BY-SA 4.0
- **Punjabi IRV** (`pnb`, `skr`): © 2017, 2019 Bridge Connectivity Solutions, eBible.org, CC BY-SA 4.0
- **Bengali IRV** (`ctg`): © 2018, 2019 Bridge Connectivity Solutions, eBible.org, CC BY-SA 4.0
- **Van Dyck Arabic Bible**, 1865 (`apd`, `apc`, `arq`, `aec`, `ayn`, `acq`, `acw`, `ayh`, `acx`, `abv`): public domain
- **Reina-Valera**, 1909 (`ext`): public domain
- **Malay Bible**, Klinkert 1879 and Bode 1938 (`jax`, `kxd`): public domain
- **Persian Old Version**, 1895 (`aiq`, `luz`): public domain

These texts were changed by converting them into other languages. Bridge Connectivity Solutions and eBible.org have not reviewed or endorsed the drafts.
