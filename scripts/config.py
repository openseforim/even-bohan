"""Settings of the Even Boḥan reader, used by build_site.py and make_scans.py."""

SHORT = "Kalonymus, Even Boḥan"
TITLE_HE = "אבן בחן"
TITLE_HTML = "Kalonymus ben Kalonymus, <i>Even Boḥan</i>"
SUBTITLE = "The Touchstone (1322), with an English translation paragraph by paragraph"
EDITION = "Lemberg 1865"
SCAN_NAME = "the archive.org scan"
NOTES_HEAD = "<i>Avnei Milluim</i>: the source notes of the 1865 edition, by Joseph Kohen-Zedek"
REST = ""  # the edition is complete in its scope: the rhymed half and the end of the book

# Page files are the images of the archive.org item evenboankalonymu01qalo (file pNNN = image NNNN of the item's jp2
# set). The text begins on file p017 = printed page 1, so printed page = file number - 16.
PAGES_DIR = "data/pages"
ITEM = "evenboankalonymu01qalo"


def scan_url(stem):
    """The archive.org book reader counts leaves from 0, as the image files do."""
    return f"https://archive.org/details/{ITEM}/page/n{int(stem[1:]) - 1}/mode/1up"  # archive.org counts leaves from n0: file p017 is leaf n16


def _pages(a, b):
    return [f"p{i:03d}" for i in range(a, b + 1)]


# number: (title, subtitle, page files). 'p023-1' = the page up to its 1st paragraph break; 'p023+1' = from it.
PARTS = {
    1: ("The opening: the author's apology and his quarrel with his heart",
        "The call to hear; why he dares to rebuke; he turns the rebuke on himself; the lament over his time; "
        "the soul and the heart, sister and brother",
        _pages(17, 22) + ["p023-1"]),
    2: ("The address to the heart",
        "Death is certain and old age has come early; how the heart led him after food, clothes, women, money, "
        "feasts and honour; the heart's covenant",
        ["p023+1"] + _pages(24, 30) + ["p031-1"]),
    3: ("The wish to be a woman",
        "The loss of being born male; the burdens of a Jewish man; the life he would have as a woman; the prayer "
        "and the blessing; the folly of joy at sons and grief at daughters",
        ["p031+1"] + _pages(32, 34) + ["p035-1"]),
    4: ("The decline of the generation",
        "A foolish people; the decree in the court above and the lords of the demons; the wise die and the "
        "fool is honoured",
        ["p035+1"] + _pages(36, 38) + ["p039-1"]),
    5: ("The Jewish year, festival by festival",
        "What people do in place of what they should do: the New Year, the ten days and the Day of Atonement, "
        "Sukkot, Hanukkah, Purim, the eve of Passover and the Seder night, Shavuot, the Sabbaths and festivals",
        ["p039+1"] + _pages(40, 50)),
    6: ("The men who boast (1)",
        "The rich man; the man proud of his fathers and his lineage; the clever man without learning; "
        "the pious cheat",
        _pages(51, 56) + ["p057-1"]),
    7: ("The men who boast (2)",
        "The half-learned philosopher; the physician; the astrologer",
        ["p057+1"] + _pages(58, 67) + ["p068-1"]),
    8: ("The men who boast (3)",
        "The grammarian; the poet; the Talmud scholar",
        ["p068+1"] + _pages(69, 73) + ["p074-1"]),
    9: ("The end of the rhymed half",
        "The chief blemishes of the time; the strong man and the man of the sharp tongue; the days to come. "
        "Here the author leaves rhyme for plain prose",
        ["p074+1"] + _pages(75, 77) + ["p078-1"]),
    10: ("From the end of the book: the lament over the persecutions, the confession and the prayer",
         "Plain prose, pp. 102–105. The expulsion of seventeen years before (France, 1306); the Shepherds (1320); "
         "the charge of the year after (1321) and the burning of the Torah; the confession and the closing prayer. "
         "Pp. 62–102 of the book are not translated here",
         ["p118+1"] + _pages(119, 121)),
    11: ("The author's closing note",
         "Why the book is called a touchstone; the dedication to ten men of Catalonia; the colophon, Tevet 5083 "
         "(winter 1322–23), and the signature",
         _pages(122, 123)),
}

ABOUT = """Kalonymus ben Kalonymus ben Meir (born at Arles in 1286, died after 1328), called Maestro Calo, was a
translator of Arabic science and philosophy into Hebrew and Latin and a writer of satire. He wrote <i>Even Boḥan</i>
("The Touchstone") in 1322: a moral satire in rhymed prose on the Jewish society of Provence and Catalonia, on its
scholars, its rich men and himself, which ends in a lament for the sufferings of the Jews in his time. The book is
known now above all for the passage in which the author wishes that he had been born a woman. No complete English
translation is known."""

# The pages also load docs/style.css (the verse lines of the Sentences view).
OWN_CSS = True
# The paragraph "About this text" at the top of each part page ({pages}, {edition}, {scan_name} are filled in).
PART_ABOUT = """Pp. {pages} ({edition}). One row is one heading or one paragraph of the print. The notes of the
1865 edition (<i>Avnei Milluim</i>, by Joseph Kohen-Zedek: the rabbinic sources of the author's phrases) follow the
text, with their numbers as printed. Boxes marked "p. N" in the Hebrew show where a printed page begins; they link to
{scan_name}, and the <b>Scan</b> button at the top shows the page beside the text. References in
<span class="ref">[gray brackets]</span> are the translator's. <a class="warn" href="#notes">⚠</a> marks an uncertain
rendering. The Hebrew was checked against the scan line by line; spelling and abbreviations are as printed."""

BACKGROUND_BLURB = "Kalonymus of Arles, how the book is built, and the persecutions of 1306–1321 behind it."

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> the edition of Michael Wolf, Lemberg 1865, which reprints the Cremona edition of 1558. Scan:
<a href="https://archive.org/details/evenboankalonymu01qalo">archive.org, evenboankalonymu01qalo</a> (public domain).</li>
<li><b>Notes:</b> the Lemberg edition has source notes at the foot of the page, <i>Avnei Milluim</i>, by Joseph
Kohen-Zedek: the places in the Talmud and the Midrash that the author's phrases come from. They are given here after
the text, with their numbers as printed.</li>
<li><b>OCR:</b> Kraken, line by line, then checked against the scan by eye. Spelling and abbreviations are as printed.
The type confuses ה and ח: where the word is certain it is given in its intended form.</li>
<li><b>Not used as a source:</b> the critical edition of A. M. Habermann (Tel Aviv 1956) is in copyright.</li>
<li><b>Elsewhere online:</b> <a href="https://benyehuda.org/author/749">Project Ben-Yehuda</a> has six passages of
the book in Hebrew, with vowels:
<a href="https://benyehuda.org/read/21478" lang="he" dir="rtl">מה טוב גורלה של אשה</a> (the wish to be a woman,
<a href="part-03.html">Part 3</a> here);
<a href="https://benyehuda.org/read/21479" lang="he" dir="rtl">פורים</a> (Purim, pp. 29–30,
<a href="part-05.html#u7">Part 5</a>);
<a href="https://benyehuda.org/read/21480" lang="he" dir="rtl">המתפאר ביחוס אבותיו</a> (the man who boasts of his
ancestors, pp. 36–37, <a href="part-06.html#u2">Part 6</a>);
<a href="https://benyehuda.org/read/21481" lang="he" dir="rtl">הרופא</a> (the physician, pp. 44–48,
<a href="part-07.html#u2">Part 7</a>);
<a href="https://benyehuda.org/read/21482" lang="he" dir="rtl">המשורר</a> (the poet, pp. 54–56,
<a href="part-08.html#u2">Part 8</a>); and
<a href="https://benyehuda.org/read/21483" lang="he" dir="rtl">תפלה</a> (a prayer from the prose half, p. 65, which is
not translated here). Their text comes from another edition, so single words differ from the Lemberg print.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Extent.</b> The rhymed first half of the book (pp. 1–62 of the Lemberg edition, Parts 1–9), and from the
prose second half only its end: the lament over the persecutions of 1306–1321, the confession and the prayer
(pp. 102–105, Part 10), and the author's closing note with the date (Part 11). Pp. 62–102 are not translated; the
<a href="background.html">background page</a> describes them.</li>
<li><b>Rows.</b> One row is one paragraph of the print. In the rhymed half, <b>Display → Rows: Sentences</b> shows the
Hebrew line by line, each line ending on its rhyme word, beside the English of that line.</li>
<li><b>English.</b> Close to the Hebrew, in plain prose; the rhyme is not kept. The text is a mosaic of biblical and
rabbinic phrases: the verses are identified in gray brackets, and a play on a word is explained there too.</li>
<li><b>Uncertain renderings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>

<h2>Translations that exist</h2>
<ul>
<li><b>English:</b> excerpts only. "Admonitions to His Heart" in B. Halper, <i>Post-Biblical Hebrew Literature</i>
(Philadelphia 1921); the prayer to be a woman, in several anthologies.</li>
<li><b>German:</b> Sulzbach 1705; W. Meisel, <i>Der Prüfstein</i> (Budapest 1878).</li>
</ul>"""

WORK = {"schema": 1, "slug": "even-bohan", "order": 27, "kind": "translation",
        "title": "Kalonymus ben Kalonymus, *Even Boḥan*", "short_title": "*Even Boḥan*", "title_he": TITLE_HE,
        "author": "Kalonymus ben Kalonymus (1286 – after 1328)",
        "source_lang": "Hebrew",
        "status_label": "Complete · the rhymed half (pp. 1–62), with the lament and the closing note",
        "start": "part-01.html", "start_label": "The opening",
        "summary": "A moral satire in rhymed prose on the Jewish society of Provence and Catalonia, written in 1322, "
                   "with an English translation paragraph by paragraph.",
        "base_edition": {"label": "Lemberg 1865 (ed. M. Wolf); archive.org scan",
                         "scan_url": "https://archive.org/details/evenboankalonymu01qalo",
                         "scan_rights": {"name": "public domain"}},
        "method": "Paragraph-aligned Hebrew and English; Hebrew from Kraken OCR checked against the scan.",
        "cite": "Kalonymus ben Kalonymus, *Even Boḥan*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/even-bohan/", "repo": "https://github.com/openseforim/even-bohan", "doi": "10.5281/zenodo.25419302",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
