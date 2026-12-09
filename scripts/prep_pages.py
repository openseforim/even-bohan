"""Copy the Kraken OCR and the page images of the Lemberg 1865 scan into this repository.

  py -3.13 -I scripts/prep_pages.py

Source: ..\\openseforim-scans\\scans\\kalonymus-even-bohan\\ (archive.org item evenboankalonymu01qalo).
  ocr-kraken-lemberg1865\\pNNNN.txt  ->  data/he_raw/pNNN.txt   (raw OCR, one line per printed line)
  lemberg1865_jp2.zip (..._NNNN.jp2)  ->  data/pages/pNNN.png    (greyscale; not in git)
File pNNN is image NNNN of the archive.org item (leaf NNN). Existing files are kept.
"""
import io
import sys
import zipfile
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT.parent / "openseforim-scans" / "scans" / "kalonymus-even-bohan"
RAW = ROOT / "data" / "he_raw"
PAGES = ROOT / "data" / "pages"


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    PAGES.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in sorted((SRC / "ocr-kraken-lemberg1865").glob("p*.txt")):
        out = RAW / f"p{int(f.stem[1:]):03d}.txt"
        if not out.exists():
            out.write_text(f.read_text(encoding="utf-8"), encoding="utf-8")
            n += 1
    print(f"OCR files copied: {n}", flush=True)
    with zipfile.ZipFile(SRC / "lemberg1865_jp2.zip") as z:
        names = sorted(x for x in z.namelist() if x.endswith(".jp2"))
        for i, name in enumerate(names, 1):
            out = PAGES / f"p{int(name[-8:-4]):03d}.png"
            if not out.exists():
                Image.open(io.BytesIO(z.read(name))).convert("L").save(out)
            if i % 20 == 0 or i == len(names):
                print(f"{i}/{len(names)} images", flush=True)


if __name__ == "__main__":
    main()
