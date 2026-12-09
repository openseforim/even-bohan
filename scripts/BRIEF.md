# Brief: proofread and translate one unit of Kalonymus ben Kalonymus, *Even Boḥan*

You work on the Open Seforim reader of *Even Boḥan* ("The Touchstone", finished in the winter of 1322–23), a moral
rebuke and satire by Kalonymus ben Kalonymus of Arles, in the edition of M. Wolf (Lemberg 1865). The repository is
`C:\Users\ezrab\Ezra Brandt\Claude\judaica\even-bohan` (below: REPO). Printed pp. 1–7 are done (the pilot, part 1). Your
unit is five page images. Other agents work in parallel on other units, so stay inside your own pages and files.

Use `py -3.13` for Python (never `python`), and put `sys.stdout.reconfigure(encoding="utf-8")` at the top of every
script. Write scripts, crops and work files only inside your unit folder `REPO\data\work\uNN\`. Write no other files
than the ones named under "Output". Do not run git and do not use the network. Write scripts with the Write tool, not
in a shell heredoc (the shell damages backslashes).

## The book

The first half (printed pp. 1–62) is rhymed prose; from p. 62 the author writes plain prose. Almost every clause is a
phrase taken from the Bible, and many others from the Mishnah, the Talmud, the Midrash and the prayer book
(*melitsah*). The author often bends the phrase: a play on a word, a changed letter, a verse used against its sense, a
name used for its sound. The content, in order: the address to the heart (death, old age, the vices the heart led him
to); the regret at being born male and the prayer to be a woman; the decline of the generation; the Jewish year,
festival by festival (what people do in place of what they should do); the types of men who boast (the rich man, the
man of lineage, the clever man, the pious cheat, the half-learned philosopher, the physician, the astrologer, the
grammarian, the poet, the Talmud scholar); then in prose: God and man, the world as a ruin, death and heirs, wealth,
the suffering of the righteous, three parables, body and soul, the persecutions of the author's time, confession and
prayer; then the author's closing note with a dedication to ten men of Catalonia and the date.

## Inputs

- `REPO\data\work\uNN\input.txt`: Kraken OCR of your pages, one line per printed line, as `[stem:line] text`, body
  and notes together, not corrected. Each page block starts with `=== page STEM (image PATH)`. The last block is the
  next unit's page: read it only to finish your last paragraph or note.
- The page images `REPO\data\pages\STEM.png` (grayscale, 1448×2376). To read them, crop each page into horizontal
  strips with a small overlap (PIL): the body in strips of about 8 lines, the notes (small Rashi-like type at the
  foot) in strips of about 6 lines, each enlarged 2× (LANCZOS). Save the crops in your unit folder and Read them, at
  most about 8 images per Read batch. Enlarge a single word further when you are in doubt. Use `for` loops over fixed
  ranges only, and count the files after the first page (about 5–6 crops per page).
- Style model: read `REPO\data\he\p021.txt` and `p022.txt`, and `REPO\data\en\part-01.en.txt`, `part-01.fn.en.txt`
  and `part-01.notes.json` before you start. Your English must look like that part.

## 1. Proofread the Hebrew and write one file per page

Compare every OCR line with the image and correct it. Typical OCR errors here: ה read for ח and the reverse (the type
itself confuses them: decide by the image first, then by the word; where the word is certain write the intended
letter), ג/נ, ד/ר, ב/כ, ו/ז, ם/ס; the first word of a line is sometimes lost; the note calls lose their parenthesis.
Keep spelling, abbreviations and punctuation as printed, but put one space after a full stop or comma and none before
it.

Write `REPO\data\he\STEM.txt` for each page of your unit (not for the next unit's page), in this format:

```
@ 8
first line of the body as printed
...
last line of the body
---
24) first line of note 24 as printed
second line of note 24
25) note 25 ...
```

- Line 1 is `@ N`, the printed page number (file number minus 16: p024 is page 8; check it against the running head
  `— 8 —`). Drop the running head, the line `אבני מלואים` that stands over the notes, and any catchword or signature
  mark at the foot.
- One line per printed line.
- If the first body line of the page **begins a new paragraph** (it is indented) put one empty line right after
  `@ N`. If it continues the paragraph of the page before, start with that line directly.
- An empty line marks a paragraph break (an indented line) inside the page. Look at the image for the indents: the OCR
  does not show them. The text has no headings. If you do meet a line centred on its own as a title, write it as
  `# title`.
- A note call in the body stays as printed, the number and a parenthesis after the word: `עוברה 24)`. Write the call
  even when the OCR lost it or its parenthesis; find it in the image. The edition numbers the notes through the whole
  book (your pages will have numbers such as 24–40 or 250–270).
- `---` on its own line, then the notes, each starting `N)` as printed. If the notes block begins with the end of a
  note from the page before (no number), put those lines first, right after `---`. If the page has no notes, leave
  out `---`. Latin-letter words in a note (German glosses) stay as printed.

## 2. Translate

You write English **rows**: one row for every paragraph that **begins** on your pages, in order. Skip the lines at
the top of your first page that finish a paragraph from the page before (the previous unit translates them). Finish
the paragraph that is still open at the end of your last page, reading on into the next unit's page (its OCR block and
its image) as far as needed; if it runs on further, read `REPO\data\he_raw\STEM.txt` and `REPO\data\pages\STEM.png` of
the following pages. Do the same for the notes: translate every note that begins on your pages, and finish one that
continues onto the next page.

**The English.** Close and literal, plain prose, no rhyme, nothing left out and nothing added; the owner wants a
conservative academic translation. Keep the author's person and tense. Where the Hebrew rhyme forces a strange word,
translate what it says. Do not smooth a satire into a sermon: keep the jokes.

**Sources in gray brackets.** After each phrase that the author takes from a verse, give the reference in square
brackets, in the short form: `[Isa 42:18]`, `[1 Kgs 22:11]`, `[Ps 79:5; Jer 20:9]`. Book forms: Gen, Exod, Lev, Num,
Deut, Josh, Judg, Ruth, 1 Sam, 2 Sam, 1 Kgs, 2 Kgs, Isa, Jer, Ezek, Hos, Joel, Amos, Obad, Jonah, Mic, Nah, Hab, Zeph,
Hag, Zech, Mal, Ps, Prov, Job, Song, Lam, Eccl, Esth, Dan, Ezra, Neh, 1 Chr, 2 Chr. Give a reference when at least two
or three characteristic words of the verse are there, or one rare word; do not give one for common words. Translate
the phrase so that a reader who opens the verse sees the link (use the verse's usual English sense, unless the author
changes it).

- **Every reference must be checked against the text.** Write your references to a file in your unit folder, one per
  line as `Isa 42:18 <the Hebrew words of the author>`, and run
  `py -3.13 REPO\scripts\verses.py REPO\data\work\uNN\refs.txt`. It prints each verse without vowels (Sefaria's verse
  count). Remove or correct every reference whose verse does not have the words. Three of 70 references written from
  memory were wrong in an earlier project; expect the same of yours. A line `B: <Hebrew phrase>` searches the
  Babylonian Talmud for an exact phrase and prints the leaves.
- **Rabbinic sources.** The edition's notes already give the Talmud and Midrash source of many phrases: do not repeat
  those in a bracket. For a rabbinic phrase that the notes do not cover (a Mishnah, a saying of the Talmud, a line of
  the prayer book), give the source in a bracket only when you have checked it (the `B:` search, or the Mishnah files
  in `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\Mishnah\`), in the form `[Chagigah 3b]`,
  `[Avot 1:14]`; for the liturgy say what it is: `[the Grace after Meals]`. If you know the phrase is rabbinic but
  cannot check the place, write the bracket without a place: `[a talmudic phrase]`.
- **Word plays.** Where the author plays on a word or uses a verse against its sense, explain it shortly inside the
  bracket: `[Gen 36:27; the names are used for their sound: terror (*behalah*) and trembling (*zeva'ah*)]`. Give a
  transliterated Hebrew word in italics with asterisks where the play needs it. Do not write notes on things that are
  plain.
- Square brackets are only for the translator's additions. A word that English needs and the Hebrew lacks may go in
  the sentence without brackets.

**Note calls.** Where the Hebrew has a call `24)`, put the token `{STEM:24}` in the English at the same place (STEM is
the page file where the call stands, e.g. `{p024:24}`). A call that stands on the next unit's page, inside the
paragraph you finish, also gets its token; that note is translated by the unit that owns the page.

**The notes (*Avnei Milluim*, by Joseph Kohen-Zedek).** Each gives the rabbinic source of a phrase, often with a
short quotation. Translate the quotation in quotation marks and give the reference in parentheses in English form,
with tractate names as Sefaria spells them: `ברכות כ"ט ב'` → `Berakhot 29b` (א' = a, ב' = b); `אבות פ"א משנה י"ד` →
`Avot 1:14`; `ירושלמי ביצה פ"ה ה"א` → `Yerushalmi Beitzah 5:1`; `ב"ר` → Genesis Rabbah; `ויק"ר` → Leviticus Rabbah;
`שם` → ibid.; `רש"י` → Rashi. Bible references inside a note in full: `(Psalms 144:14)`, `(Job 24:24)`. A German
gloss stays, in italics, with its sense in a bracket: `*Zweig* [German: twig]`. Keep the note's reference as printed
even when it looks wrong, and add a ⚠ note; you may check with the `B:` search. Tractate spellings: Berakhot, Shabbat,
Eruvin, Pesachim, Yoma, Sukkah, Beitzah, Rosh Hashanah, Ta'anit, Megillah, Mo'ed Katan, Chagigah, Yevamot, Ketubot,
Nedarim, Nazir, Sotah, Gittin, Kiddushin, Bava Kamma, Bava Metzia, Bava Batra, Sanhedrin, Makkot, Shevuot, Avodah
Zarah, Horayot, Zevachim, Menachot, Chullin, Bekhorot, Arakhin, Temurah, Keritot, Me'ilah, Tamid, Niddah, Avot.

**Names and terms.** God's names: "the Lord" for the Tetragrammaton and its abbreviations, "God" for אלהים, "the
Almighty" for שדי. Hebrew terms in plain roman letters: Torah, Mishnah, Talmud, halakhah, aggadah, mitzvah (or
"commandment"), Sabbath, New Year (ראש השנה), Day of Atonement, Sukkot, Hanukkah, Purim, Passover, Shavuot, lulav,
sukkah, matzah (pl. matzot), haroset, tefillin, kiddush. Book titles in italics with asterisks (*Sefer Yetzirah*).
Names of sages: R. Akiva, R. Eliezer, Rav, Rabbi (Judah the Prince); "R." for ר'. Greek and Arabic authorities:
Hippocrates, Galen, Aristotle, Ptolemy. Foreign words in Hebrew letters (Romance, Arabic, Latin): transliterate, in
italics, with the sense in a bracket if you know it, else a ⚠ note.

**Uncertain places.** Mark an uncertain rendering, an unreadable or doubtful word in the print, or a reference of the
edition that looks wrong, with ⚠1, ⚠2 … (numbered from 1 in **each row or note**) and give a note for each:
`{"he": "<the Hebrew words>", "note": "<why; your best reading>"}`. Keep notes short and factual. A Bible reference
inside such a note is in the short form too (`Isa 10:6`) and must be checked like the others.

## 3. Output

Write `REPO\data\work\uNN.json` (UTF-8, `ensure_ascii=False`, indent 1):

```json
{"unit": 2, "pages": ["p028", "p029", "p030", "p031", "p032"],
 "rows": [
  {"start": "p028:3", "kind": "p",
   "en": "My heart, why did you trouble me [Josh 7:25] ...{p028:55} ...⚠1 ...",
   "notes": {"1": {"he": "...", "note": "..."}}}
 ],
 "footnotes": [
  {"page": "p028", "n": "55", "en": "\"...\" (Shabbat 152a).", "notes": {}}
 ],
 "report": "three or four sentences: pages done, kinds of OCR errors fixed, how many references the check removed, anything the editor should look at"}
```

`start` is the page and the line number in input.txt where the row begins; `kind` is `p` for a paragraph (`h` for a
heading, if there is one). `n` is the printed number of the note.

Then check your work with a short script: every row's ⚠n has a note n and the reverse; every `{STEM:N}` token in the
English has a call `N)` on that page in your Hebrew files (or on the next unit's page, for a paragraph you finish
there), and each call on your pages (outside a continued paragraph at the top of your first page) has a token; every
note `N)` of your pages appears once in `footnotes`; the number of rows equals the number of paragraphs that begin on
your pages (a paragraph begins after an empty line, or at the top of a page that starts with an empty line after
`@ N`); no OCR line is lost or doubled (compare word counts per page with the OCR). Also run
`py -3.13 REPO\scripts\f_check_calls.py`: it reads the calls as the site builder does and lists pages whose calls and
notes differ; fix any of your pages it lists (ignore pages of other units). The builder reads `N)` as a call when it
follows a word, a quotation mark, a comma, a full stop or `)` directly or after one space. Fix what fails. Reply with
the report and the row and note counts only.
