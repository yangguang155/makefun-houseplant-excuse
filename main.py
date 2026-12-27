"""Entrypoint for the make.fun houseplant-excuse bounty.

Editor pass (2026-12-27): entrypoint rewritten before submission.
The judged line is the quality-gate final and is unchanged.
Running this file writes that one sentence to entry.txt inside
the output directory, with no trailing newline.
"""

import os
from pathlib import Path

# The plant's plea: a long record of quiet endurance, then the one
# petty insult it refused to survive. Thirty-eight words, a single
# sentence, exactly as selected by the blind-judged gate. Revision
# note: wording verified character-for-character against the final
# draft record before this submission; nothing was rephrased.
# The coat stand, the selfies and the sourdough era are the record;
# the teaspoon at dawn is the insult that ended it. Four hundred
# selfies is not a backdrop job, it is a second career.
EXCUSE = (
    "I endured being a coat stand every December, a backdrop for 400 "
    "selfies, and your lockdown sourdough era, but I drew the line at "
    "fourteen days of the automatic watering globe dripping exactly "
    "one insulting teaspoon at dawn."
)


def main() -> None:
    # MAKEFUN_OUTPUT_DIR lets the sandbox point at its output folder;
    # locally it falls back to /output. The folder is created if
    # missing so a bare checkout still runs.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    # One sentence out, no trailing newline, nothing else printed.
    main()
