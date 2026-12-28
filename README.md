# Bible translations

Whole Bibles in 133 languages, in one simple format, for anyone to use and build on. Every Bible here is one of two kinds, and each kind has its own folder:

| | Folder | What it is |
|---|---|---|
| **AI-made** | [`ai-made/`](ai-made) | 25 new drafts that AI wrote or converted. **No native speaker has checked them.** |
| **Existing** | [`existing/`](existing) | 112 published Bibles in 108 languages that were already free to share. This project only collected them and put them in one format. |

The kind is also marked in every file (`"type": "ai-made"` or `"type": "existing"`) and in [`catalog.csv`](catalog.csv), which lists every Bible with its licence and credit.

## AI-made drafts

These are for native speakers and translators to correct and build on. They contain mistakes, some of which change the meaning. Please don't print them, teach from them or present them as finished translations until people who speak the language have reviewed them.

Every draft has all 66 books (31,102 verses, King James numbering).

| Language | Code | How it was made | How it reads so far |
|---|---|---|---|
| [Kurmanji Kurdish](ai-made/kmr/kmr.json) | `kmr` | New text, written verse by verse by AI | Not rated |
| [Bhojpuri](ai-made/bho/bho.json) | `bho` | Converted from the Hindi IRV | Good in the passages sampled |
| [Western Punjabi (Shahmukhi)](ai-made/pnb/pnb.json) | `pnb` | Converted from the Punjabi IRV | Good in the passages sampled, small grammar slips |
| [Saraiki](ai-made/skr/skr.json) | `skr` | Converted from the Punjabi IRV | Good in the passages sampled, small grammar slips |
| [Extremaduran (Spain)](ai-made/ext/ext.json) | `ext` | Converted from the Reina-Valera of 1909 | Good in the passages sampled |
| [Neapolitan (Italy)](ai-made/nap/nap.json) | `nap` | Converted from the Italian Riveduta of 1927 | Good in the passages sampled, some Italian wording remains |
| [Sicilian (Italy)](ai-made/scn/scn.json) | `scn` | Converted from the Italian Riveduta of 1927 | Good in the passages sampled, some Italian wording remains |
| [Betawi (Jakarta, Indonesia)](ai-made/bew/bew.json) | `bew` | Converted from the old Malay Bible | Fair, some old Malay wording remains |
| [Banjar (Borneo, Indonesia)](ai-made/bjn/bjn.json) | `bjn` | Converted from the old Malay Bible | Fair, some old Malay wording remains |
| [Jambi Malay (Indonesia)](ai-made/jax/jax.json) | `jax` | Converted from the old Malay Bible | Fair, some old Malay wording remains |
| [Brunei Malay](ai-made/kxd/kxd.json) | `kxd` | Converted from the old Malay Bible | Fair, some old Malay wording remains |
| [Sudanese Arabic](ai-made/apd/apd.json) | `apd` | Six books written verse by verse, 60 converted from Van Dyck | Fair in the six books, weak in the rest |
| [Levantine Arabic](ai-made/apc/apc.json) | `apc` | Six books converted from the Sudanese text here, 60 from Van Dyck | Fair in the six books, weak in the rest |
| [Algerian Arabic](ai-made/arq/arq.json) | `arq` | Same as Levantine | Fair in the six books, weak in the rest |
| [Sa'idi Arabic](ai-made/aec/aec.json) | `aec` | Same as Levantine | Fair in the six books, weak in the rest |
| [Sanaani Arabic](ai-made/ayn/ayn.json) | `ayn` | Same as Levantine | Fair in the six books, weak in the rest |
| [Ta'izzi-Adeni Arabic (Yemen)](ai-made/acq/acq.json) | `acq` | Same as Levantine | Fair in the six books, weak in the rest |
| [Hijazi Arabic (Saudi Arabia)](ai-made/acw/acw.json) | `acw` | Same as Levantine | Fair in the six books, weak in the rest |
| [Hadrami Arabic (Yemen)](ai-made/ayh/ayh.json) | `ayh` | Same as Levantine | Fair in the six books, weak in the rest |
| [Omani Arabic](ai-made/acx/acx.json) | `acx` | Same as Levantine | Fair in the six books, weak in the rest |
| [Baharna Arabic (Bahrain)](ai-made/abv/abv.json) | `abv` | Same as Levantine | Fair in the six books, weak in the rest |
| [Najdi Arabic (Saudi Arabia)](ai-made/ars/ars.json) | `ars` | Same as Levantine | Fair in the six books, weak in the rest |
| [Aimaq (Afghanistan)](ai-made/aiq/aiq.json) | `aiq` | Converted from the Persian Bible of 1895 | Weak: everyday grammar, but many bookish Persian words |
| [Southern Luri (Iran)](ai-made/luz/luz.json) | `luz` | Converted from the Persian Bible of 1895 | Weak: many Persian words, and the spelling and verb forms need a speaker |
| [Chittagonian](ai-made/ctg/ctg.json) | `ctg` | Converted from the Bengali IRV | Weakest: much of it is still standard Bengali |

The six books are Genesis, Exodus, Matthew, Mark, Luke and John. The ratings come from the AI's own reading of samples, not from a speaker.

"Converted" means that word lists and grammar rules turned an open Bible in a related language into this one. The same mistake can therefore repeat across many books, and one fix in a word list can correct many verses. In the weak Arabic books, classical Arabic is still mixed in and some verb forms are wrong. The ten other Arabic dialects share one base with the Sudanese, so they share its mistakes. Omani, Hadrami and Baharna are still very close to one another.

## Existing Bibles

These were published by others and were not made by this project. Each keeps its own licence, so check the last column before you reuse one. The full credit is in [`catalog.csv`](catalog.csv) and inside each file.

| Language | Code | Bible | Year | Licence |
|---|---|---|---|---|
| Acholi | `ach` | [Baibul Acoli](existing/ach/ABR.json) | 2025 | Public domain |
| Akuapem Twi | `ak` | [Akuapem Twi Nkwa Asɛm](existing/ak/OAKCB.json) | 2020 | CC BY-SA 4.0 |
| Arabic | `ar` | [ترجمة فان دايك](existing/ar/SVD.json) | 1865 | Public domain |
| Armenian | `hy` | [Արարատ թարգմանություն](existing/hy/ARA.json) | 1896 | Public domain |
| Aruamu | `msy` | [Godɨn Eghaghanim](existing/msy/MSY.json) | 2020 | CC BY-SA 4.0 |
| Asante Twi | `tw` | [Asante Twi Nkwa Asɛm](existing/tw/OASCB.json) | 2020 | CC BY-SA 4.0 |
| Assamese | `as` | [ইণ্ডিয়ান ৰিভাইচ ভাৰচন (IRV)](existing/as/IRVASM.json) | 2019 | CC BY-SA 4.0 |
| Basque | `eu` | [Duvoisin eta Leizarraga](existing/eu/DUVLEI.json) | 1859 / 1571 | Public domain |
| Bedamuni | `beo` | [Gode Ea Sia: Ida:iwane Gala](existing/beo/BEO.json) | 2001 | CC BY-SA 4.0 |
| Bengali | `bn` | [ইন্ডিয়ান রিভাইজড ভার্সন (IRV)](existing/bn/IRVBEN.json) | 2019 | CC BY-SA 4.0 |
| Bhadrawahi | `bhd` | [भड्लाई बाइबिल](existing/bhd/BHD.json) | 2020 | CC BY-SA 4.0 |
| Bislama | `bi` | [Baebol long Bislama](existing/bi/OBB.json) | 2012 | CC BY-SA 4.0 |
| Burmese | `my` | [ယုဒသန်ကျမ်းစာ](existing/my/JUD.json) | 1835 | Public domain |
| Carpathian Romani | `rmc` | [Le Devleskero Lav](existing/rmc/RMC.json) | 2022 | CC BY-SA 4.0 |
| Cebuano | `ceb` | [Balaan nga Bibliya (ULB)](existing/ceb/ULBCEB.json) | 2019 | CC BY-SA 4.0 |
| Chhattisgarhi | `hne` | [समकालीन छत्तीसगढ़ी अनुवाद](existing/hne/OSCA.json) | 2024 | CC BY-SA 4.0 |
| Chichewa | `ny` | [Mawu a Mulungu mu Chichewa Chalero](existing/ny/OCCB.json) | 2016 | CC BY-SA 4.0 |
| Chinese (Simplified) | `zh` | [和合本（简体）](existing/zh/CUVS.json) | 1919 | Public domain |
| Chinese (Traditional) | `zh-hant` | [和合本](existing/zh-hant/CUV.json) | 1919 | Public domain |
| Church Slavonic | `cu` | [Елизаветинская Библия](existing/cu/ELIZ.json) | 1757 | Public domain |
| Czech | `cs` | [Bible kralická](existing/cs/BKR.json) | 1613 | Public domain |
| Danish | `da` | [Bibelen 1871/1907](existing/da/DA1871.json) | 1871 · 1907 | Public domain |
| Dawuro | `dwr` | [Geeshsha Mas’aafaa](existing/dwr/DWR.json) | 2024 | CC BY-SA 4.0 |
| Dutch | `nl` | [Statenvertaling](existing/nl/SV.json) | 1637 | Public domain |
| English | `en` | [American Standard Version](existing/en/ASV.json) | 1901 | Public domain |
| English | `en` | [Berean Standard Bible](existing/en/BSB.json) | 2023 | CC0 1.0 |
| English | `en` | [King James Version](existing/en/KJV.json) | 1769 | Public domain |
| English | `en` | [World English Bible](existing/en/WEB.json) |  | Public domain |
| English | `en` | [Young's Literal Translation](existing/en/YLT.json) | 1898 | Public domain |
| Esperanto | `eo` | [La Sankta Biblio](existing/eo/LSB.json) | 1926 | Public domain |
| Ewe | `ee` | [Agbenya La](existing/ee/OECB.json) | 2020 | CC BY-SA 4.0 |
| Finnish | `fi` | [Raamattu 1933/38](existing/fi/FI1938.json) | 1933 · 1938 | Public domain |
| French | `fr` | [Louis Segond](existing/fr/LSG.json) | 1910 | Public domain |
| Gamo | `gmv` | [Geeshsha Maxaafa](existing/gmv/GMV.json) | 2024 | CC BY-SA 4.0 |
| Gedeo | `drs` | [Woyyichchaa Maxaafa](existing/drs/DRS.json) | 2025 | CC BY-SA 4.0 |
| German | `de` | [Lutherbibel](existing/de/LUT1912.json) | 1912 | Public domain |
| Gofa | `gof` | [Geeshsha Maxaafa](existing/gof/GOF.json) | 2024 | CC BY-SA 4.0 |
| Greek | `el` | [Μετάφραση Βάμβα](existing/el/VAM.json) | 1850 | Public domain |
| Gujarati | `gu` | [ઇન્ડિયન રીવાઇઝ્ડ વર્ઝન (IRV)](existing/gu/IRVGUJ.json) | 2019 | CC BY-SA 4.0 |
| Guji Oromo | `gax` | [Kitaaba Woyyuu](existing/gax/GAX.json) | 2025 | CC BY-SA 4.0 |
| Haitian Creole | `ht` | [Bib Sen An](existing/ht/BSA.json) | 2017 | CC BY-SA 4.0 |
| Haryanvi | `bgc` | [हरियाणवी बाइबिल](existing/bgc/BGC.json) | 2021 | CC BY-SA 4.0 |
| Hausa | `ha` | [Sabon Rai Don Kowa](existing/ha/OHCB.json) | 2020 | CC BY-SA 4.0 |
| Hawaiian | `haw` | [Ka Baibala Hemolele](existing/haw/HAW1868.json) | 1868 | Public domain |
| Hebrew | `he` | [תנ״ך והברית החדשה](existing/he/HEB.json) | דליטש 1877 | Public domain |
| Hiligaynon | `hil` | [Ang Pulong Sang Dios](existing/hil/HLGN.json) | 2022 | CC BY-SA 4.0 |
| Hindi | `hi` | [इंडियन रिवाइज्ड वर्जन (IRV)](existing/hi/IRVHIN.json) | 2019 | CC BY-SA 4.0 |
| Hungarian | `hu` | [Károli Gáspár](existing/hu/KAR.json) | 1908 | Public domain |
| Ibibio | `ibb` | [Adisana Ñwed Abasi](existing/ibb/ICB.json) | 2025 | CC BY-SA 4.0 |
| Igbo | `ig` | [Baịbụlụ Nsọ nʼIgbo Ndị Ugbu a](existing/ig/OICB.json) | 2020 | CC BY-SA 4.0 |
| Ilocano | `ilo` | [Ti Biblia (ULB)](existing/ilo/ULBILO.json) | 2019 | CC BY-SA 4.0 |
| Indonesian | `id` | [Terjemahan Lama](existing/id/TL.json) | 1879 / 1938 | Public domain |
| Irish | `ga` | [An Bíobla Naomhtha](existing/ga/BEDELL.json) | 1817 | Public domain |
| Italian | `it` | [La Riveduta](existing/it/RIV1927.json) | 1927 | Public domain |
| Japanese | `ja` | [文語訳聖書](existing/ja/BUNGO.json) | 1887 · 1917 | Public domain |
| Kamano-Kafe | `kbq` | [Anumzamofo Ruotage Avontafe](existing/kbq/KBQ.json) | 2022 | CC BY-SA 4.0 |
| Kannada | `kn` | [ಇಂಡಿಯನ್ ರಿವೈಜ್ಡ್ ವರ್ಸನ್ (IRV)](existing/kn/IRVKAN.json) | 2019 | CC BY-SA 4.0 |
| Khumi Chin | `cek` | [Asang Khongca Bible](existing/cek/AKB.json) | 2019 | Public domain |
| Kikuyu | `ki` | [Kiugo Gĩtheru Kĩa Ngai](existing/ki/OKCB.json) | 2013 | CC BY-SA 4.0 |
| Kirundi | `rn` | [Bibiliya mu Kirundi coroshe](existing/rn/KCB.json) | 2025 | CC BY-SA 4.0 |
| Kituba | `mkw` | [Mambu ya Nzambi](existing/mkw/MKW.json) | 2024 | CC BY-SA 4.0 |
| Kosraean | `kos` | [Bible Mutal](existing/kos/KOS.json) | 1928 | Public domain |
| Kulvi (Outer Seraji) | `kfx` | [कुलवी औउटर सिराजी बाइबिल](existing/kfx/KFX.json) | 2026 | CC BY-SA 4.0 |
| Kurdish (Sorani) | `ckb` | [کوردیی سۆرانیی ستاندەر](existing/ckb/KSS.json) | 2020 | CC BY-SA 4.0 |
| Lao | `lo` | [ພຣະຄຳພີລາວສະບັບສະໄໝໃໝ່](existing/lo/OLCV.json) | 2025 | CC BY-SA 4.0 |
| Latin | `la` | [Vulgata Clementina](existing/la/VULG.json) | 1592 | Public domain |
| Latvian | `lv` | [Glika Bībele](existing/lv/LG8.json) | 1898 | Public domain |
| Lingala | `ln` | [Mokanda na Bomoi](existing/ln/OLNCB.json) | 2020 | CC BY-SA 4.0 |
| Luganda | `lg` | [Bayibuli Entukuvu](existing/lg/OLCB.json) | 2017 | CC BY-SA 4.0 |
| Luo | `luo` | [Muma, Loko Manyien](existing/luo/OLUO.json) | 2020 | CC BY-SA 4.0 |
| Maale | `mdy` | [ጌኤዦ ማፃኣፖ](existing/mdy/MDY.json) | 2015 | CC BY-SA 4.0 |
| Mahasu Pahari | `bfz` | [बघल्याणी बाइबल](existing/bfz/BFZ.json) | 2021 | CC BY-SA 4.0 |
| Malagasy | `mg` | [Ny Baiboly](existing/mg/MG1865.json) | 1865 | Public domain |
| Malayalam | `ml` | [ഇന്ത്യൻ റിവൈസ്ഡ് വേർഷൻ (IRV)](existing/ml/IRVMAL.json) | 2019 | CC BY-SA 4.0 |
| Marathi | `mr` | [इंडियन रीवाइज्ड वर्जन (IRV)](existing/mr/IRVMAR.json) | 2019 | CC BY-SA 4.0 |
| Mashi | `shr` | [Bibliya Ntagatifu omu Mashi](existing/shr/MKB.json) | 2024 | CC BY 4.0 |
| Matupi Chin | `hlt` | [Baibal Olcim](existing/hlt/MCSB.json) | 2019 | Public domain |
| Mzieme Naga | `nme` | [Northern Zeme Bible](existing/nme/NME.json) | 2023 | CC BY-SA 4.0 |
| Ndebele | `nd` | [IBhayibhili Elingcwele LesiNdebele](existing/nd/ONDCB.json) | 2022 | CC BY-SA 4.0 |
| Nepali | `ne` | [पवित्र बाइबल (ULB)](existing/ne/ULBNEP.json) | 2019 | CC BY-SA 4.0 |
| Norwegian | `nb` | [Bibelen 1930](existing/nb/NB1930.json) | 1930 | Public domain |
| Norwegian Nynorsk | `nn` | [Studentmållagsbibelen](existing/nn/NN1921.json) | 1921 | Public domain |
| Odia | `or` | [ଇଣ୍ଡିୟାନ ରିୱାଇସ୍ଡ୍ ୱରସନ୍ (IRV)](existing/or/IRVORY.json) | 2019 | CC BY-SA 4.0 |
| Oromo | `om` | [Kitaaba Qulqulluu, Hiikkaa Ammayyaa](existing/om/OOCB.json) | 2022 | CC BY-SA 4.0 |
| Persian | `fa` | [ترجمه قدیم](existing/fa/POV.json) | 1895 | Public domain |
| Portuguese | `pt` | [Bíblia Livre](existing/pt/BLIVRE.json) | 2018 | CC BY 3.0 BR |
| Punjabi | `pa` | [ਇੰਡਿਅਨ ਰਿਵਾਇਜ਼ਡ ਵਰਜ਼ਨ (IRV)](existing/pa/IRVPAN.json) | 2019 | CC BY-SA 4.0 |
| Romanian | `ro` | [Biblia Traducerea Fidelă](existing/ro/BTF.json) | 2015 | Public domain |
| Runyankore-Rukiga | `nyn` | [Baibuli Erikwera](existing/nyn/RR64.json) | 1964 | Public domain |
| Russian | `ru` | [Синодальный перевод](existing/ru/RST.json) | 1876 | Public domain |
| Serbian | `sr` | [Даничић–Караџић](existing/sr/DK.json) | 1868 | Public domain |
| Shona | `sn` | [Bhaibheri Dzvene MuChiShona Chanhasi](existing/sn/OSCB.json) | 2017 | CC BY-SA 4.0 |
| Slovenian | `sl` | [Chráskov prevod](existing/sl/CHR.json) | 1914 | Public domain |
| Spanish | `es` | [Reina-Valera](existing/es/RV1909.json) | 1909 | Public domain |
| Swahili | `sw` | [Neno: Biblia Takatifu](existing/sw/ONEN.json) | 2018 | CC BY-SA 4.0 |
| Swedish | `sv` | [1917 års Bibel](existing/sv/SV1917.json) | 1917 | Public domain |
| Tagalog | `tl` | [Ang Dating Biblia](existing/tl/ADB1905.json) | 1905 | Public domain |
| Tamil | `ta` | [இண்டியன் ரிவைஸ்டு வெர்ஸன் (IRV)](existing/ta/IRVTAM.json) | 2019 | CC BY-SA 4.0 |
| Tandroy | `tdx` | [Saontsin’ Añahare](existing/tdx/SLE.json) | 2023 | CC BY-SA 4.0 |
| Telugu | `te` | [ఇండియన్ రివైజ్డ్ వెర్షన్ (IRV)](existing/te/IRVTEL.json) | 2019 | CC BY-SA 4.0 |
| Thado Chin | `tcz` | [Pathen Lekhabu Theng](existing/tcz/CHO.json) | 2020 | CC BY-SA 4.0 |
| Thai | `th` | [ฉบับอมตธรรมร่วมสมัย](existing/th/TNCV.json) | 2007 | CC BY-SA 4.0 |
| Thaiphum Chin | `cth` | [Thai Phum Holy Bible](existing/cth/BCF.json) | 2020 | CC BY-SA 4.0 |
| Tongan | `to` | [Ko e Tohi Tapu Kātoa](existing/to/TON.json) |  | Public domain |
| Tswana | `tn` | [Bibela ea Boitsépho](existing/tn/TSN1890.json) | 1890 | Public domain |
| Ukrainian | `uk` | [Переклад Куліша](existing/uk/KUL.json) | 1903 | Public domain |
| Urdu | `ur` | [اردو ہم عصر ترجمہ](existing/ur/OUCV.json) | 2024 | CC BY-SA 4.0 |
| Uyghur | `ug` | [مۇقەددەس كالام](existing/ug/MKUYG.json) | 2010 | CC BY-SA 4.0 |
| Vietnamese | `vi` | [Kinh Thánh Bản Truyền Thống](existing/vi/VI1934.json) | 1934 | Public domain |
| Xhosa | `xh` | [Incwadi Yezibalo Ezingcwele](existing/xh/XHO1902.json) | 1902 | Public domain |
| Yalunka | `yal` | [Kisin Kiraan Kitabuna](existing/yal/UNKA.json) | 2012 | CC BY-SA 4.0 |
| Yoruba | `yo` | [Bíbélì Mímọ́ ní Èdè Yorùbá Òde Òní](existing/yo/OYCB.json) | 2017 | CC BY-SA 4.0 |

"Public domain" follows what the publisher or source collection says, or the age of the text. The law differs between countries, so check your own if it matters to you.

Most of these were put into King James verse numbering, with small typing fixes. The `changes` and `numbering` fields in each file say what applies. They may differ a little from the printed editions, so go to the publisher for an official text.

### Left out

Eight Bibles are not here because their terms don't clearly allow a changed copy:

- **No changes allowed** (CC BY-ND 4.0): Polish Uwspółcześniona Biblia Gdańska, Turkish Yorumsuz Türkçe Çeviri, and the Chuukese, Yapese, Kapingamarangi, Roviana and Dadibi Bibles. You can get them from [eBible.org](https://ebible.org).
- **Rights unclear outside Korea:** the Korean Revised Version (개역한글) of 1961.

## What is in the files

- `ai-made/<code>/<code>.json` and `existing/<code>/<ID>.json`: one whole Bible per file. `books` holds each book as a list of chapters, and each chapter as a list of verses.
- `ai-made/<code>/usfm/`: the drafts again as USFM, one file per book, for Paratext and other translation tools. For an existing Bible, run `python3 tools/make_usfm.py existing/<code>/<ID>.json`.
- `samples/`: short passages from the drafts, a quick way to judge a language.
- `sources/`: the word lists and scripts that made the drafts.
- `tools/`: `make_usfm.py` writes the USFM, and `check.py` checks that nothing is missing.

A verse that is `null` is either joined to the verse before it, and then listed under `joined`, or not in that edition.

## How to help

If you speak one of the languages with an AI-made draft, the most useful thing you can do is read a chapter and tell us what is wrong.

- **Report a mistake:** open an issue with the language, the verse, and what it should say.
- **Fix a verse:** edit `ai-made/<code>/<code>.json`, run `python3 tools/make_usfm.py <code>` and `python3 tools/check.py`, and open a pull request.
- **Fix a word everywhere:** the lists in `sources/` are plain text. Say in your issue or pull request which word is wrong and what it should be.

Please don't paste text from a copyrighted Bible, even as a correction.

The scripts in `sources/` are published as they were used. They expect a working folder at `/root/w` and the source Bibles in it, so they need small changes before they run elsewhere.

## Licence and credits

**The existing Bibles** each have their own licence, shown in the table above. The licence below does not apply to them.

**Everything else**, including the AI-made drafts, word lists and scripts, is under [Creative Commons Attribution-ShareAlike 4.0](LICENSE) (CC BY-SA 4.0). You may use, change and share it, also commercially, if you credit the sources, say what you changed, and share your version under the same licence.

The drafts were converted from these texts:

- **Hindi IRV** (`bho`): © 2017-2019 Bridge Connectivity Solutions, eBible.org, CC BY-SA 4.0
- **Punjabi IRV** (`pnb`, `skr`): © 2017, 2019 Bridge Connectivity Solutions, eBible.org, CC BY-SA 4.0
- **Bengali IRV** (`ctg`): © 2018, 2019 Bridge Connectivity Solutions, eBible.org, CC BY-SA 4.0
- **Van Dyck Arabic Bible**, 1865 (`apd`, `apc`, `arq`, `aec`, `ayn`, `acq`, `acw`, `ayh`, `acx`, `abv`, `ars`): public domain
- **Reina-Valera**, 1909 (`ext`): public domain
- **La Riveduta**, 1927 (`nap`, `scn`): public domain
- **Malay Bible**, Klinkert 1879 and Bode 1938 (`jax`, `kxd`, `bew`, `bjn`): public domain
- **Persian Old Version**, 1895 (`aiq`, `luz`): public domain

None of the publishers named here has reviewed or endorsed this collection or the drafts.
