"""The editor's punctuation and line division of the Hebrew (rhymed prose): data/lines/part-NN.he.txt.

The checked pages data/he/pNNN.txt stay as printed. This file is a second form of the same letters, one block per
row of the part:

    == u3
    לבי, חזור בך,
    ויירש אלהים בקרבך.
    (empty line = a stanza break)

- One line of the file is one line on the page (a line ends on a rhyme word); an empty line is a stanza break.
- Only the marks . , ; : ? ! and the line breaks are the editor's. Every other character must be the same as in the
  checked page, in the same order: the check fails loudly if not.
- A footnote call of the print is written [N] (the printed number), after the word and its punctuation: למות.[22]
- Page marks are not written here; the builder puts them back at the same word.

  py -3.13 -I scripts/lines.py check [NN ...]     the letters-unchanged check (all parts that have a file, or NN)
  py -3.13 -I scripts/lines.py src NN             the rows of part NN as printed (data/lines/part-NN.src.txt)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUNCT = set(".,;:?!")
TOK = re.compile(r"\{page:p\d{3}\}|⟦\d+⟧")
CALL = re.compile(r"⟦(\d+)⟧")


def load(num):
    """{'u3': text with \\n line breaks and \\n\\n stanza breaks, calls as ⟦N⟧}; {} if the part has no file."""
    f = ROOT / "data" / "lines" / f"part-{num:02d}.he.txt"
    if not f.exists():
        return {}
    rows, key = {}, None
    for l in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"==\s*(u\d+)\s*$", l)
        if m:
            key = m.group(1); rows[key] = []
        elif key:
            rows[key].append(l.strip())
    out = {}
    for k, ls in rows.items():
        t = re.sub(r"\n{3,}", "\n\n", "\n".join(ls)).strip()
        out[k] = re.sub(r"\[(\d+)\]", r"⟦\1⟧", t)
    return out


def scan(s):
    """(kept characters, their offsets in s, calls as (kept count before, number), page marks as (offset, kept count
    before, text))."""
    kept, pos, calls, pages, i = [], [], [], [], 0
    while i < len(s):
        m = TOK.match(s, i)
        if m:
            c = CALL.match(m.group(0))
            if c:
                calls.append((len(kept), c.group(1)))
            else:
                pages.append((i, len(kept), m.group(0)))
            i = m.end()
            continue
        if not s[i].isspace() and s[i] not in PUNCT:
            kept.append(s[i]); pos.append(i)
        i += 1
    return "".join(kept), pos, calls, pages


def diff(h, lt):
    """'' if the lined text has the letters and the calls of the printed row `h`; else what differs."""
    a, _, ca, _ = scan(h)
    b, _, cb, pb = scan(lt)
    if pb:
        return "a page mark in the lined text"
    if a != b:
        k = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
        return f"letters differ at letter {k}: printed '…{a[max(0, k - 15):k + 15]}…' / lined '…{b[max(0, k - 15):k + 15]}…'"
    if ca != cb:
        return f"footnote calls differ: printed {ca} / lined {cb}"
    return ""


def pieces(h, lt, cuts):
    """The lined text cut where the sentence alignment cuts the printed row `h` (offsets `cuts`), with the page
    marks of `h` put back before the same word."""
    _, hpos, _, pages = scan(h)
    _, lpos, _, _ = scan(lt)

    def before(off):  # kept characters of h before offset `off`
        return sum(1 for p in hpos if p < off)

    def cut_at(k):  # offset in lt after the kth kept character, its punctuation and its call
        if k <= 0:
            return 0
        if k >= len(lpos):
            return len(lt)
        i = lpos[k - 1] + 1
        while i < len(lt) and not lt[i].isspace():
            i += 1
        return i

    b = [0] + [cut_at(before(c)) for c in cuts] + [len(lt)]
    out = []
    for j in range(len(b) - 1):
        seg, ins = lt[b[j]:b[j + 1]], []
        for off, k, text in pages:
            if sum(1 for c in cuts if c <= off) != j:
                continue
            at = lpos[k] - b[j] if k < len(lpos) and b[j] <= lpos[k] < b[j + 1] else None
            ins.append((at, text))
        for at, text in sorted(ins, key=lambda x: (x[0] is None, x[0] or 0), reverse=True):
            seg = seg + " " + text if at is None else seg[:at] + text + " " + seg[at:]
        out.append(seg.strip())
    return out


def line_cuts(h, lt):
    """Offsets in the printed row `h` where a new line of the lined text begins (before the word's page mark)."""
    hpos, out, k = scan(h)[1], [], 0
    ls = [l for l in lt.splitlines() if l.strip()]
    for l in ls[:-1]:
        k += len(scan(l)[0])
        if k < len(hpos):
            m = re.search(r"\{page:p\d{3}\}\s*$", h[:hpos[k]])
            out.append(m.start() if m else hpos[k])
    return out


def html(x):
    """Line breaks of a formatted piece: shown in the Sentences view (docs/style.css), a space in the paragraph view."""
    x = re.sub(r"[ \t]*\n[ \t]*\n\s*", ' <br class="vl"><span class="vgap"></span>', x)
    return re.sub(r"[ \t]*\n[ \t]*", ' <br class="vl">', x)


def units(num):
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_site as B
    return B.parse_pages(B.PARTS[num][2])[0]


def check(nums):
    bad = 0
    for num in nums:
        rows, us = load(num), units(num)
        if not rows:
            continue
        done = 0
        for i, (_, h) in enumerate(us, 1):
            lt = rows.get(f"u{i}")
            if lt is None:
                continue
            d = diff(h, lt)
            if d:
                bad += 1; print(f"ERROR part {num} u{i}: {d}")
            else:
                done += 1
        extra = set(rows) - {f"u{i}" for i in range(1, len(us) + 1)}
        if extra:
            bad += 1; print(f"ERROR part {num}: no such rows {sorted(extra)}")
        print(f"part {num}: {done} of {len(us)} rows lined and unchanged in their letters")
    if bad:
        sys.exit(f"{bad} error(s)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(ROOT / "scripts"))
    import config as C
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else "check"), [int(a) for a in sys.argv[2:]]
    if cmd == "check":
        check(args or sorted(C.PARTS))
    elif cmd == "src":
        for num in args:
            (ROOT / "data" / "lines").mkdir(exist_ok=True)
            body = "\n\n".join(f"== u{i}\n" + TOK.sub(lambda m: (f"[{CALL.match(m.group(0)).group(1)}]" if CALL.match(m.group(0)) else ""), h).strip()
                               for i, (_, h) in enumerate(units(num), 1))
            (ROOT / "data" / "lines" / f"part-{num:02d}.src.txt").write_text(re.sub(r"  +", " ", body) + "\n", encoding="utf-8")
            print(f"wrote data/lines/part-{num:02d}.src.txt")
