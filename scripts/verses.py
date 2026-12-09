"""py -3.13 scripts/verses.py FILE  (FILE: one reference per line, see below)
Print the verses of the references given in refs.txt (one 'Book c:v' per line), without vowels, and search
phrases in the Bavli (lines 'B: phrase').   py -3.13 verses.py"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "refs.txt"
COR = HERE.parents[1] / "corpora" / "sefaria"
AB = {"Gen": "Genesis", "Exod": "Exodus", "Lev": "Leviticus", "Num": "Numbers", "Deut": "Deuteronomy",
      "Josh": "Joshua", "Judg": "Judges", "Ruth": "Ruth", "1 Sam": "I Samuel", "2 Sam": "II Samuel",
      "1 Kgs": "I Kings", "2 Kgs": "II Kings", "Isa": "Isaiah", "Jer": "Jeremiah", "Ezek": "Ezekiel",
      "Hos": "Hosea", "Joel": "Joel", "Amos": "Amos", "Obad": "Obadiah", "Mic": "Micah", "Nah": "Nahum",
      "Hab": "Habakkuk", "Zech": "Zechariah", "Mal": "Malachi", "Ps": "Psalms", "Prov": "Proverbs", "Job": "Job",
      "Song": "Song of Songs", "Lam": "Lamentations", "Eccl": "Ecclesiastes", "Esth": "Esther", "Dan": "Daniel",
      "Neh": "Nehemiah", "1 Chr": "I Chronicles", "2 Chr": "II Chronicles", "Jonah": "Jonah",
      "Zeph": "Zephaniah", "Hag": "Haggai", "Ezra": "Ezra"}


def plain(s):
    s = re.sub(r"<[^>]+>|&nbsp;|\{ס\}|\{פ\}", " ", s)
    s = re.sub("[־׀׃]", " ", s)
    s = re.sub("[֑-ׇ]", "", s)
    return re.sub(r"\s+", " ", s).strip()


books = {}


def verse(book, c, v):
    if book not in books:
        books[book] = json.loads((COR / "Tanakh" / f"{book}.json").read_text(encoding="utf-8"))["text"]
    try:
        return plain(books[book][c - 1][v - 1])
    except IndexError:
        return "!! NO SUCH VERSE"


def flat(x):
    if isinstance(x, str):
        yield x
    else:
        for y in x:
            yield from flat(y)


def bavli(phrase):
    hits = []
    for f in sorted((COR / "Bavli").glob("*.json")):
        t = json.loads(f.read_text(encoding="utf-8"))["text"]
        for i, side in enumerate(t):
            for seg in flat(side):
                if phrase in plain(seg):
                    hits.append(f"{f.stem} {i // 2 + 1}{'ab'[i % 2]}")
    return sorted(set(hits))[:8]


for line in SRC.read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if not line:
        continue
    if line.startswith("B:"):
        print("BAVLI", line[2:].strip(), "->", bavli(line[2:].strip()))
        continue
    m = re.match(r"(.+?) (\d+):(\d+)\s*(.*)", line)
    if not m or m.group(1) not in AB:
        print("!! CANNOT READ:", line)
        continue
    b = AB[m.group(1)]
    print(f"{m.group(1)} {m.group(2)}:{m.group(3)}  [{m.group(4)}]  {verse(b, int(m.group(2)), int(m.group(3)))}")
