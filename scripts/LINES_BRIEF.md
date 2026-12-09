# Brief: divide the Hebrew of one Even Boḥan part into lines

Repo: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\even-bohan`. Run commands from it with `py -3.13 -I`.
Text: Kalonymus ben Kalonymus, *Even Boḥan* (1322), rhymed prose (maqama style), Lemberg 1865. Each paragraph of the
print is one block. You divide it into short lines, one rhyme member per line, as in the Taḥkemoni reader. The reader
then shows one line per row, beside the English of that line. You do not change the English, the checked pages
(`data/he`), or any script. Do not commit. No web, no API.

The owner decided on 09-Dec-2026: no added punctuation in the Hebrew (the page shows the print's own marks), and no
stanzas: only lines.

## Files

- First run `py -3.13 -I scripts/lines.py src NN` (it writes the src file; delete it when you finish).
- Read: `data/lines/part-NN.src.txt` (the rows `== uK` as printed, footnote calls as `[N]`), and
  `data/seg/part-NN.dump.txt` (the same rows with the English translation, which gives the syntax and, in
  [brackets], the verse behind each phrase).
- Model: `data/lines/part-02.he.txt` (its line breaks; ignore its punctuation and its empty lines, which are from
  an earlier plan).
- Write: `data/lines/part-NN.he.txt`, one block per row: a line `== uK`, then the lines of the row. Copy the text
  of the src file and add only line breaks. If the file exists, keep the rows that are in it.
- Write: `data/lines/part-NN.review.md`, the uncertain places (see the end).

## Hard rules

- **Never change a letter.** You add line breaks. Nothing else: no vowels, no spelling fix, no correction of a
  reading (also not where a footnote says צ"ל). The marks `. , ; : ? !` are not compared, so the print's marks may
  stay as they are.
- A footnote call `[N]` stays after its word, on the same line.
- Keep an Aramaic or talmudic phrase on one line where possible: `חדא דאזלא ולא אתיא`.
- Check: `py -3.13 -I scripts/lines.py check NN` must say that every row you wrote is unchanged in its letters.
  Fix every ERROR (it shows the place). Copy the Hebrew from the src file; do not type it from memory.

## Lines

- **End each line on a rhyme word.** The prose is made of rhyme runs (תצור / מצור; שאנן / רענן / יתלונן / ענן).
  Break after each rhyme word. The print's full stops often (not always) mark the rhyme words; where the print's
  stop cuts a phrase (קודם שיפשיטוני זקונים. כתנת עדנים), the rhyme and the sense decide, not the stop.
- One rhyme member per line. Lines are short: 2–8 words, about 4 on average. A rhyme member of more than about 9
  words: break it again at a clause boundary.
- A row that opens with the address `לבי ...` has the address clause on its first line.
- The English translation and the verse behind a phrase (in the English brackets) show where a clause ends. A
  verse fragment stays on one line where possible. The Bible is on disk:
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\Tanakh\<Book>.json` (`text[chapter-1][verse-1]`).
- Where the text is plain prose without rhyme, break at sentence and clause boundaries, lines of about 5–9 words.

## Review file (`data/lines/part-NN.review.md`)

One entry per uncertain place: row, the lines as you divided them, the other division, one sentence why. Only real
doubts (a word that can go with the line before or the line after, a rhyme that disagrees with the print's stop or
with the English). If the English translation seems to divide a phrase wrongly, say so here; do not change it.

## Report (short, under 150 words)

Rows done, lines made, the result of the check, the number of review entries, anything odd.
