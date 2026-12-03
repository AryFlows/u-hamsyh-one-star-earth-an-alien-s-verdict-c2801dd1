"""One-Star Earth: An Alien's Verdict — entry runner.

Writes the two-sentence one-star review to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). The text is UTF-8
and stays inside the 250-character gate.
"""
import os
from pathlib import Path

ENTRY = "Stayed three rotations for the 'charming locals,' yet every local ignored me to stare into a glowing rectangle, tapping it even while talking to me. One star, would not return — even that one star, their sun, spent the trip trying to burn me."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write the review exactly as judged: no trailing newline, so the
    # artifact stays as small as possible for the size tie-break.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
