"""Apply a review round to the English and the notes, and keep the sentence and line pairs.

py -3.13 -I scripts/apply_review.py data/review/gpt1-edits.json

The edits file is a list of objects:
  {"id": "P03-W6", "old": "...", "new": "...", "add_note": {"he": "...", "note": "..."}}   English of a row or of a note
        (`new` may hold ⚠NEW: the mark of the added note)
  {"id": "P02-W22", "note_he": "...", "note": "..."}                                       new text of an existing ⚠ note,
        found by its Hebrew words
`old` must be found exactly once in the unit files (data/work/uNN.json: parts 2 on) or in the files of Part 1.
After the edits the parts are assembled again; for each changed row the English cuts of data/seg are moved with the
text (difflib), so no pair is lost. Then run build_site.py and open_points.py.
"""
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import oslib  # noqa: E402  # the shared build kit (openseforim/kit, module oskit.oslib)


def rows_of(num):
    t = (ROOT / "data" / "en" / f"part-{num:02d}.en.txt").read_text(encoding="utf-8")
    return [b for b in re.split(r"\n\s*\n", t.strip()) if b.strip()]


def remap(old, new, cuts):
    ops = difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes()
    out = []
    for c in cuts:
        for tag, i1, i2, j1, j2 in ops:
            if i1 <= c < i2 or (c == i2 == len(old)):
                out.append(c - i1 + j1 if tag == "equal" else (j1 if c == i1 else j2))
                break
    return out


def main():
    edits = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    before = {n: rows_of(n) for n in C.PARTS}
    ufiles = sorted((ROOT / "data" / "work").glob("u[0-9][0-9].json"))
    units = {f: json.loads(f.read_text(encoding="utf-8")) for f in ufiles}
    p1 = {k: (ROOT / "data" / "en" / f"part-01.{k}") for k in ("en.txt", "fn.en.txt", "notes.json")}
    p1t = {k: f.read_text(encoding="utf-8") for k, f in p1.items()}
    p1n = json.loads(p1t["notes.json"])
    for e in edits:
        hits = 0
        if "old" in e:
            for u in units.values():
                for r in u["rows"] + u["footnotes"]:
                    if e["old"] in r["en"]:
                        hits += r["en"].count(e["old"])
                        new = e["new"]
                        if e.get("add_note"):
                            r.setdefault("notes", {})
                            key = str(max([int(k) for k in r["notes"]] + [0]) + 1)
                            r["notes"][key] = e["add_note"]
                            new = new.replace("⚠NEW", f"⚠{key}")
                        r["en"] = r["en"].replace(e["old"], new)
            for k in ("en.txt", "fn.en.txt"):
                if e["old"] in p1t[k]:
                    assert not e.get("add_note"), "add_note in Part 1: not supported"
                    hits += p1t[k].count(e["old"])
                    p1t[k] = p1t[k].replace(e["old"], e["new"])
        else:
            for u in units.values():
                for r in u["rows"] + u["footnotes"]:
                    for n in (r.get("notes") or {}).values():
                        if n.get("he") == e["note_he"]:
                            n["note"] = e["note"]; hits += 1
            for n in p1n.values():
                if n.get("he") == e["note_he"]:
                    n["note"] = e["note"]; hits += 1
        if hits != 1:
            sys.exit(f"{e['id']}: found {hits} times, not once; nothing written")
    for f, u in units.items():
        f.write_text(json.dumps(u, ensure_ascii=False, indent=1), encoding="utf-8")
    p1t["notes.json"] = json.dumps(p1n, ensure_ascii=False, indent=1) + "\n"
    for k, f in p1.items():
        f.write_text(p1t[k], encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "f_assemble.py")] + [str(n) for n in C.PARTS if n > 1],
                   check=True)
    for num in C.PARTS:
        after = rows_of(num)
        assert len(after) == len(before[num]), num
        sf = ROOT / "data" / "seg" / f"part-{num:02d}.seg.json"
        if not sf.exists():
            continue
        seg = json.loads(sf.read_text(encoding="utf-8"))
        n = 0
        for k, (a, b) in enumerate(zip(before[num], after), 1):
            r = seg["rows"].get(f"u{k}")
            if a == b or not r:
                continue
            if r["en"] != oslib.seg_hash(a):
                sys.exit(f"part {num} row {k}: the pairs were not current before the edit; nothing written for this part")
            cuts = remap(a, b, r["en_cuts"])
            assert len(cuts) == len(r["en_cuts"]) and cuts == sorted(set(cuts)), (num, k, cuts)
            r["en_cuts"], r["en"] = cuts, oslib.seg_hash(b)
            n += 1
        if n:
            sf.write_text(json.dumps(seg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"part {num}: pairs moved in {n} rows")
    print(f"{len(edits)} edits applied")


if __name__ == "__main__":
    main()
