"""Aica Coco Recipe.

A make.fun entry for "u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186".

Deterministic and standard-library only: validates the entry text,
runs a strengthened self-check on its specifics (exact length, required
details and numbered steps in order, no tabs, safety note intact), and
writes it to ``/output/entry.txt`` (falling back to
``./output/entry.txt`` when ``/output`` is not writable, e.g. locally).
"""

import os
from pathlib import Path

ENTRY = 'Inspired-by (not the original formula), 30 ml bottle: 1) Pour in 24 ml plain vodka. 2) Top notes: 6 drops bergamot + 4 sweet orange; shake. 3) Heart: 5 drops rose, 4 jasmine, 2 lychee fragrance oil; shake. 4) Base: 4 drops patchouli, 2 vetiver, 3 vanilla, 3 white-musk oil. 5) Add 3 ml distilled water, shake 30 seconds, rest overnight somewhere dark, shake again, spritz. Patch-test first; keep off silk.'

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 800
EXPECTED_LENGTH = 405
REQUIRED = ['bergamot', 'patchouli', 'Patch-test']


def validate(text):
    """Reject anything that is not one clean, single-spaced line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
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
    """Pin the exact final recipe so an accidental edit fails loudly."""
    validate(text)
    assert len(text) == EXPECTED_LENGTH, f"expected {EXPECTED_LENGTH} chars"
    positions = [text.index(detail) for detail in REQUIRED]
    assert positions == sorted(positions), "required details out of order"
    steps = [text.index(f"{n})") for n in range(1, 6)]
    assert steps == sorted(steps), "numbered steps 1-5 must stay in order"
    assert text.endswith("keep off silk."), "safety note must end the recipe"
    assert text.startswith("Inspired-by (not the original formula)"), "disclaimer must open"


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
