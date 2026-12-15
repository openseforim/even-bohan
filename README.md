# Kalonymus ben Kalonymus, *Even Boḥan*: Hebrew and English

Kalonymus ben Kalonymus ben Meir (born at Arles in 1286, died after 1328), called Maestro Calo, wrote *Even Boḥan*
("The Touchstone") in 1322: a moral satire in rhymed prose on the Jewish society of Provence and Catalonia, on its
scholars, its rich men and himself, which ends in a lament for the sufferings of the Jews in his time. No complete
English translation is known. This repository holds a Hebrew text checked against the scan, an English translation
paragraph by paragraph, and the scripts that build the reader.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/even-bohan](https://openseforim.org/even-bohan/)**

- **Status:** Complete · the rhymed half (pp. 1–62), with the lament and the closing note
- **Cite:** Kalonymus ben Kalonymus, *Even Boḥan*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/even-bohan/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/even-bohan/issues) on this repository.
<!-- end of top block -->

## Status

| Part | Pages | Status |
|---|---|---|
| 1. The opening: the author's apology and his quarrel with his heart | pp. 1–7 (files p017–p023, to the first paragraph break of p023) | 09-Dec-2026. Hebrew checked against the scan line by line; 9 rows and 21 source notes translated; 14 uncertain renderings; 260 verse and Talmud references checked against the Sefaria texts. |

Not translated yet: pp. 7–105 of the text (files p023–p121), the author's closing note (file p122), and the front
matter of the 1865 edition (title page, dedication to Zunz, Wolf's poem and introduction, files p005–p016).

## Sources

- **Base text:** the edition of Michael Wolf, Lemberg 1865 (printed by J. M. Stand), which reprints the Cremona
  edition of 1558. Scan: [archive.org, evenboankalonymu01qalo](https://archive.org/details/evenboankalonymu01qalo)
  (public domain). Page files `pNNN` are the images of that item (132 images; printed page = file number − 16).
- **Notes of the edition:** *Avnei Milluim*, by Joseph Kohen-Zedek: the rabbinic sources of the author's phrases, at
  the foot of each page, numbered through the whole book. They are translated with the text.
- **To check readings:** Venice 1544 ([archive.org](https://archive.org/details/EvenBohanKalonymusbenKalonymusbenMeir1544)).
  The critical edition of A. M. Habermann (Tel Aviv 1956) is in copyright and is not used as a source.
- **Translations that exist:** English excerpts only ("Admonitions to His Heart" in B. Halper, *Post-Biblical Hebrew
  Literature*, Philadelphia 1921; the prayer to be a woman). German: Sulzbach 1705; W. Meisel, *Der Prüfstein*
  (Budapest 1878).

## Method

- **OCR:** [Kraken](https://kraken.re/), line by line, on Kaggle GPUs (05-Dec-2026): 123 pages with text, 3,654 lines.
  Raw output for the whole book: `data/he_raw/` (not checked).
- **Checking:** every line compared with the scan by eye; spelling and abbreviations as printed. The type confuses ה
  and ח: where the word is certain it is given in its intended form. A reading that stays in doubt has a ⚠ note.
- **English:** close to the Hebrew, in plain prose; the rhyme is not kept. The verses and Talmud passages that the
  author's phrases come from are identified in [gray brackets], each checked against the Sefaria text; a play on a
  word is explained there too. The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.

## Pipeline

1. `py -3.13 scripts/prep_pages.py` (once): raw OCR to `data/he_raw/`, page images to `data/pages/` (not in git).
2. For each part: `data/he/pNNN.txt` (checked Hebrew), `data/en/part-NN.en.txt`, `part-NN.fn.en.txt`,
   `part-NN.notes.json`; add the part to `PARTS` in `scripts/config.py` (a page `pNNN-1` / `pNNN+1` ends or begins the
   part at the page's first paragraph break).
3. `py -3.13 scripts/f_check_calls.py`, `py -3.13 scripts/make_scans.py pNNN ...`, `py -3.13 scripts/build_site.py`,
   commit, push, then `py -3.13 build.py --only even-bohan` in `openseforim-site`.

## Files

- `data/he/pNNN.txt`: checked Hebrew, one file per page (`@ N` printed page; `#` heading; blank line = paragraph break;
  `---` then the page's notes, `N)` as printed).
- `data/en/part-NN.en.txt`, `part-NN.fn.en.txt`, `part-NN.notes.json`: English rows (`{N}` = note call), notes,
  uncertain renderings.
- `scripts/config.py`: the work's settings; `scripts/build_site.py` builds `docs/`; `scripts/make_scans.py` makes the
  page images for the scan panel; `scripts/cite.py` turns citations into Sefaria links.

## Licence

Text and translation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The Hebrew original is in the
public domain.

## For developers

The pages are built by GitHub Actions on every push (`.github/workflows/build.yml`, with the shared build kit
[openseforim/kit](https://github.com/openseforim/kit)) and are not committed. To preview locally:
`py -3.13 -I scripts/build_site.py` (needs the kit: `py -3.13 -m pip install -e ../openseforim-kit`).
