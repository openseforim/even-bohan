"""One file with every open point of the edition, for a review from outside (the owner, or another model).

py -3.13 -I scripts/open_points.py     ->  data/review/OPEN-POINTS.md

Section A is written by hand (data/review/PRIORITY.md). Section B is made from the uncertain renderings of each part
(data/en/part-NN.notes.json), each with the English words around its mark, the printed page and a link to the scan.
Section C is the list of doubtful line breaks (data/lines/REVIEW.md). Run it again after any change of the notes.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402

OUT = ROOT / "data" / "review" / "OPEN-POINTS.md"
STRIP = re.compile(r"[^א-ת]")


def letters(s):
    return STRIP.sub("", s)


def page_of(he, stems):
    """The page file (of this part) whose text has the Hebrew words of the note; None when they are not found."""
    key = letters(re.split(r"\.\.\.|…", he)[0])
    if len(key) < 3:
        return None
    for spec in stems:
        stem = spec[:4]
        if key in letters((ROOT / "data" / "he" / f"{stem}.txt").read_text(encoding="utf-8")):
            return stem
    return None


def context(text, n, width=170):
    m = re.search(rf"⚠{n}(?!\d)", text)
    if not m:
        return None
    a, b = max(0, m.start() - width), min(len(text), m.end() + 60)
    s = text[a:b].replace("\n", " ")
    return ("…" if a else "") + s + ("…" if b < len(text) else "")


def kind(note, in_fn):
    if in_fn and re.search(r"Sefaria|standard|leaf|folio|not found|does not|differs|printed reference|reference", note):
        return "reference of the 1865 notes"
    if re.search(r"^So printed|OCR|[Rr]ead |printed|letter|misprint", note):
        return "reading of the Hebrew"
    return "sense or rendering"


def main():
    out = ["# Even Boḥan: open points for review", "",
           "Kalonymus ben Kalonymus, *Even Boḥan* (1322), Hebrew and English: https://openseforim.org/even-bohan/  ",
           "Text: the Lemberg edition of 1865 (ed. M. Wolf), https://archive.org/details/evenboankalonymu01qalo  ",
           "This file is generated (`scripts/open_points.py`); do not edit sections B and C by hand.", "",
           "## How to answer", "",
           "Each point has an id (`A3`, `P07-W12`). For each point that you can judge, give one row of a table with tabs:", "",
           "`id`, `verdict` (`keep` / `change` / `cannot judge`), `proposal` (the new English or the new Hebrew reading; empty for "
           "`keep`), `evidence` (the verse, the Talmud leaf, the parallel, or the page of a study, exact enough to check), "
           "`confidence` (`high` / `medium` / `low`).", "",
           "Rules: the translation is close and literal, with no rhyme; biblical phrases keep the reference in square brackets. "
           "The Hebrew is kept as printed: a better reading goes into a note, not into the text. Give a source only if you "
           "read it; say `from memory` when you did not. Skip a point rather than guess. Points outside these lists are welcome: "
           "use the id `NEW-<part>-<row>`.", ""]
    pr = ROOT / "data" / "review" / "PRIORITY.md"
    out += ["## A. Questions with the most weight", "", pr.read_text(encoding="utf-8").strip(), ""]
    out += ["## B. Uncertain renderings, part by part", "",
            "The mark ⚠N in the English shows the place. `Hebrew` is the word or phrase in question as printed.", ""]
    total, kinds = 0, {}
    for num, (title, _summary, stems) in sorted(C.PARTS.items()):
        notes = json.loads((ROOT / "data" / "en" / f"part-{num:02d}.notes.json").read_text(encoding="utf-8"))
        en = (ROOT / "data" / "en" / f"part-{num:02d}.en.txt").read_text(encoding="utf-8")
        fn = (ROOT / "data" / "en" / f"part-{num:02d}.fn.en.txt").read_text(encoding="utf-8")
        rows = [b for b in re.split(r"\n\s*\n", en.strip()) if b.strip()]
        pages = f"pp. {int(stems[0][1:4]) - 16}–{int(stems[-1][1:4]) - 16}"
        out += [f"### Part {num}: {title} ({pages}; {len(notes)} points)", "",
                f"Reader: https://openseforim.org/even-bohan/part-{num:02d}.html", ""]
        for n, d in sorted(notes.items(), key=lambda kv: int(kv[0])):
            where, ctx, in_fn = "", None, False
            for k, r in enumerate(rows, 1):
                ctx = context(r, n)
                if ctx:
                    where = f"row {k}"
                    break
            if not ctx:
                for line in fn.splitlines():
                    ctx = context(line, n)
                    if ctx:
                        m = re.match(r"(\d+)\)", line.strip())
                        where, in_fn = f"note {m.group(1)} of the 1865 edition" if m else "a note of the 1865 edition", True
                        break
            stem = page_of(d.get("he", ""), stems)
            place = f"p. {int(stem[1:]) - 16}, scan {C.scan_url(stem)}" if stem else pages
            k = kind(d.get("note", ""), in_fn)
            kinds[k] = kinds.get(k, 0) + 1
            total += 1
            out += [f"**P{num:02d}-W{n}** ({k}; {where or 'place not found'}; {place})  ",
                    f"Hebrew: {d.get('he', '')}  ",
                    f"English: {ctx or '(mark not found in the English)'}  ",
                    f"Note: {d.get('note', '')}", ""]
    rev = (ROOT / "data" / "lines" / "REVIEW.md").read_text(encoding="utf-8")
    rev = re.sub(r"^# ", "### ", rev.split("---", 1)[1].strip() if "---" in rev else rev, flags=re.M)
    out += ["## C. Doubtful line breaks (rhymed half)", "",
            "In the line view each Hebrew line is one rhyme member. These are the places where another division is possible. "
            "Ids: `C-<part>-<number>`. The entries of Part 2 were written for an earlier version that also punctuated the "
            "Hebrew; there only entries 1, 7, 8, 14 and 17 still matter.", "", rev, ""]
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {total} points in section B", kinds, f"; {len(chr(10).join(out).split())} words")


if __name__ == "__main__":
    main()
