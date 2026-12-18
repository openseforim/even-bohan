"""Build the Kalonymus ben Kalonymus, Even Boḥan reader: docs/part-NN.html for each translated part, docs/index.html, docs/background.html
(if BACKGROUND.md is there), docs/work.json. The builder is the standard one of the build kit (openseforim/kit,
module oskit.prose: its first lines describe the files and the marks); the settings are in scripts/config.py.

  py -3.13 -I scripts/build_site.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import prose  # noqa: E402
import lines  # noqa: E402  (the editor's punctuation and line division of the Hebrew: data/lines)

class Builder(prose.Builder):
    """Even Boḥan is rhymed prose: with the editor's line division (data/lines) a row shows line by line."""
    LINED_NOTE = (" With <b>Display → Rows: Sentences</b> the Hebrew shows line by line, each line ending on its "
                  "rhyme word, beside the English of that line; the division into lines is the editor's.")
    _lined = {}

    def lined(self, num):
        if num not in self._lined:
            self._lined[num] = lines.load(num)
        return self._lined[num]

    def row_class(self, num, i, h):
        lt = self.lined(num).get(f"u{i}")
        if lt and lines.diff(h, lt):
            sys.exit(f"part {num} row u{i}: the lined Hebrew (data/lines) differs from the checked page: {lines.diff(h, lt)}")
        return " lined" if lt else ""

    def he_sentences(self, num, i, h, cuts, parts):
        lt = self.lined(num).get(f"u{i}")
        if not lt:
            return parts
        # a pair that holds more than one line: the lines show inside it
        b, inner = [0] + cuts + [len(h)], lines.line_cuts(h, lt)
        return ["\n".join(prose.oslib.seg_split(h[b[k]:b[k + 1]], [c - b[k] for c in inner if b[k] < c < b[k + 1]]))
                for k in range(len(b) - 1)]

    def fmt_he_sentence(self, text):
        return lines.html(self.fmt_he(text))

    def part_about(self, num, pages):
        return super().part_about(num, pages) + (self.LINED_NOTE if self.lined(num) else "")



B = Builder(ROOT, C)
# for the other scripts of this reader
PARTS, CALLS, parse_pages, read_blocks, split_spec = B.PARTS, B.CALLS, B.parse_pages, B.read_blocks, B.split_spec

if __name__ == "__main__":
    B.run()
