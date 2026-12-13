"""Aica Coco Recipe.

A make.fun entry for "u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186".

Deterministic and standard-library only: validates the entry text,
runs a small self-check on its specifics, and writes it to
``/output/entry.txt`` (falling back to ``./output/entry.txt`` when
``/output`` is not writable, e.g. on a local run).
"""

import os
from pathlib import Path

ENTRY = 'Inspired-by (not the original formula), 30 ml bottle: 1) Pour in 24 ml plain vodka. 2) Top notes: 6 drops bergamot + 4 sweet orange; shake. 3) Heart: 5 drops rose, 4 jasmine, 2 lychee fragrance oil; shake. 4) Base: 4 drops patchouli, 2 vetiver, 3 vanilla, 3 white-musk oil. 5) Add 3 ml distilled water, shake 30 seconds, rest overnight somewhere dark, shake again, spritz. Patch-test first; keep off silk.'

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 800
REQUIRED = ['bergamot', 'patchouli', 'Patch-test']


def validate(text):
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must use single spaces only")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(text)}"
        )
    return text


def self_check(text):
    validate(text)
    for detail in REQUIRED:
        assert detail in text, f"missing specific detail: {detail}"


def main():
    self_check(ENTRY)
    data = (validate(ENTRY) + "\n").encode("utf-8")
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_bytes(data)
        out_path = OUTPUT_PATH
    except OSError:
        # Fallback for local runs where /output is not writable.
        out_path = Path(os.getcwd()) / "output" / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(data)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
