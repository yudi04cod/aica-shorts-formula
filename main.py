#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes one compact, repeatable 30-second AI Shorts formula to
/output/entry.txt. The formula names the hook template for the first
two seconds, the caption system, the second-by-second retention beats
applied to the example Short ("I Let My AI Farm a Testnet While I
Slept"), the tool chain with exact settings, and how the three locks
carry across a series -- all inside the sealed gate of 1-280 chars.
"""

import os

FORMULA = (
    "HOOK 0-2s: 06:00 alarm; 'My AI earned while I slept—proof @0:28.' "
    "CAPTIONS: word-by-word, bold white, yellow $/#, low-center. "
    "BEATS: 3-12 log 02:00,03:30,05:00; 13-20 1 fail; 21-28 balance; "
    "29-30 Q→next. "
    "TOOLS: ElevenLabs+CapCut 9:16 1080p 30fps. SERIES: same frame/font/loop."
)

OUTPUT_PATH = "/output/entry.txt"

# Sealed gate: /output/entry.txt must be UTF-8 text of 1-280 chars.
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Fail loudly if the formula would break the sealed gate."""
    if not isinstance(text, str):
        raise TypeError("formula must be str")
    if not text.strip():
        raise ValueError("formula must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"formula is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if not encodable UTF-8


def main() -> None:
    validate(FORMULA)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    # Read back and re-check: the file on disk must be the formula,
    # byte for byte, or the run is not trustworthy.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != FORMULA:
        raise ValueError("written entry.txt does not match FORMULA")
    validate(written)
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
