"""Sentence alignment of a part: the reader can show each paragraph row as sentence pairs, the Hebrew beside the
English that translates it. The code is in the build kit (openseforim/kit, module oskit.seg: its first lines
describe the commands, the file data/seg/part-NN.align.txt and the settings).

  py -3.13 -I scripts/seg_align.py dump NN | check NN | apply NN | refjobs NN | refapply NN

This reader: a spaced em dash also ends a piece. A row that has the editor's lines (data/lines) is cut at those
lines: a Hebrew piece is one line, and the English of such a row may also be cut at a clause. A pair of more than
40 English words is a job for refjobs (rhymed prose, long comma runs).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
import build_site as B  # noqa: E402
import lines  # noqa: E402  (the editor's lines of the Hebrew: data/lines)
from oskit import seg  # noqa: E402

LINED = {}  # printed row text -> its lined form (filled by rows_of)


def lined_cuts(he, lt):
    """A row with the editor's lines: a Hebrew piece is one line (offsets in the printed row `he`, at the start
    of the next word, before its page mark if it has one)."""
    hpos, out, k = lines.scan(he)[1], [], 0
    ls = [l for l in lt.splitlines() if l.strip()]
    for l in ls[:-1]:
        k += len(lines.scan(l)[0])
        if k < len(hpos):
            off = hpos[k]
            m = re.search(r"\{page:p\d{3}\}\s*$", he[:off])
            out.append(m.start() if m else off)
    return out


CONJ = ("and", "but", "or", "nor", "for", "when", "while", "if", "lest", "until", "before", "after", "that", "which",
        "who", "whose", "whom", "where", "so", "then", "yet", "because", "since", "though", "like", "as", "than", "to",
        "with", "without", "in", "on", "from", "by", "upon", "over", "under", "among", "between", "into", "at", "of")


def clause_cuts(text):
    """English of a lined row: a piece may also end after , ; : and after a [reference], and before a conjunction
    or a preposition (outside brackets and italics). More cuts than needed is harmless: the alignment groups them."""
    out, depth, ital = [], 0, False
    for i, c in enumerate(text):
        if c in seg.OPEN:
            depth += 1
        elif c in seg.CLOSE:
            depth = max(0, depth - 1)
            if depth == 0 and c == "]" and text[i + 1:i + 2] == " ":
                out.append(i + 2)
        elif c == "*" and text[i - 1:i] != ":":
            ital = not ital
        elif depth == 0 and not ital:
            m = re.match(r"[,;:](\{[^}]+\})? (?!\[)", text[i:]) if c in ",;:" else None
            if m:  # a footnote call after the mark stays with the piece before
                out.append(i + m.end())
            elif c == " " and re.match(r"(%s) " % "|".join(CONJ), text[i + 1:]) and text[i + 1:i + 2] != "[":
                out.append(i + 1)
    return [k for k in out if k < len(text) and text[k] not in "[{⚠"]


class Align(seg.Aligner):
    DASH = "all"
    WORDS = 40

    def rows_of(self, num):
        units, _ = B.parse_pages(B.PARTS[num][2])
        lined = lines.load(num)
        for i, (kind, he) in enumerate(units, 1):
            lt = lined.get(f"u{i}")
            if lt and not lines.diff(he, lt):
                LINED[he] = lt
        return super().rows_of(num)

    def split_row(self, he, en):
        if he not in LINED:
            return super().split_row(he, en)
        return (lined_cuts(he, LINED[he]),
                seg.merge_short(en, sorted(set(self.cuts(en, "en")) | set(clause_cuts(en))), 2))

    def show_pieces(self, he, hc):
        if he not in LINED:
            return super().show_pieces(he, hc)
        # the lined form, " / " for a line break
        return [seg.readable(" / ".join(l.strip() for l in x.splitlines() if l.strip()))
                for x in lines.pieces(he, LINED[he], hc)]

    def refine_row(self, he):
        return he not in LINED  # a lined row is cut at the editor's lines; the older extra cuts are not needed


A = Align(ROOT, B)

if __name__ == "__main__":
    A.cli()
