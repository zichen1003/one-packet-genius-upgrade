#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun one-sentence entry.

Writes one sentence (at most 180 characters) naming the single best
upgrade for a packet of instant noodles to /output/entry.txt, with no
trailing newline, and prints it. Deterministic, standard library only.

Candidates considered while drafting:
- egg ribbons + chili crisp (tasty, but the obvious crowd favourite)
- peanut butter whisked into the broth (dan dan-like, a bit heavy)
- cooking in barely enough water and reducing to a glossy sauce
  (clever and free, but less aromatic on the page)
- butter melted into the broth (rich, but one-note)
- mayo and egg yolk emulsion (viral, creamy, less chef-like)
- hot oil bloomed over the seasoning packet with garlic and chili:
  one cheap pantry step, maximum sizzle, fragrance and gloss. Chosen.
"""

import os
import stat
import tempfile

# Final: one cheap pantry technique (hot-oil blooming, as in oil-splashed
# noodles) with sizzle, spice, fragrance and a lacquered texture in a
# single sentence; trimmed from 198 to 176 characters to fit the cap.
LINE = (
    "Pour smoking-hot oil over the seasoning packet, garlic and chili "
    "flakes: the sizzle blooms them into spicy, fragrant chili-garlic "
    "oil that lacquers every springy noodle strand."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def _write_atomic(path: str, text: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    try:
        _write_atomic(OUTPUT_PATH, LINE)
    except OSError:
        _write_atomic(FALLBACK_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
