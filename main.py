#!/usr/bin/env python3
# main.py — writes one one-line houseplant review to entry.txt.
# The review is written in the plant's own voice: an honest performance
# review of its owner as a plant parent, covering watering, light, and
# neglect, with the punchline landing at the end.

import os
import pathlib

REVIEW = "He waters me when he remembers, parks me where the sun forgot, and mourns each yellow leaf like it's a surprise. Still, I'm rooting for him."


def main():
    # Bounty gate guard: fail hard unless the review is valid UTF-8 text,
    # exactly one line, 1-199 characters, and not only whitespace.
    if not REVIEW or not REVIEW.strip():
        raise SystemExit("review is empty or only whitespace")
    if "\n" in REVIEW or "\r" in REVIEW:
        raise SystemExit("review must be exactly one line")
    if len(REVIEW) > 199:
        raise SystemExit(f"review is {len(REVIEW)} characters, over the 199 limit")
    REVIEW.encode("utf-8")
    output_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(REVIEW, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
