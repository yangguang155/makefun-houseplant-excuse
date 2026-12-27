"""Entry for the make.fun bounty "My Houseplant Died, One Sentence: Its Funniest Excuse".

The plant pleads its case with a wounded, dignified biography and a
final reveal. Writes the one-sentence excuse (38 words, one line)
to entry.txt in the output directory.
"""

import os
from pathlib import Path

# Final line: 38 words, one sentence, one line, no trailing newline.
EXCUSE = (
    "I endured being a coat stand every December, a backdrop for 400 "
    "selfies, and your lockdown sourdough era, but I drew the line at "
    "fourteen days of the automatic watering globe dripping exactly "
    "one insulting teaspoon at dawn."
)


def main() -> None:
    # Editor revision (2026-12-27): entry text unchanged; the write
    # below was re-checked locally for one sentence, 38 words and
    # no trailing newline before this revision was committed.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
