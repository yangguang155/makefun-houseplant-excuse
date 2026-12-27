#!/usr/bin/env python3
"""Emit the Houseplant entry for make.fun.

Contract
--------
* Destination: ``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` when that
  variable is set (and non-empty), otherwise under ``/output``.
* Payload: the single judged sentence in ``EXCUSE`` and nothing else —
  one line, UTF-8, no trailing newline, no decoration.
* Side effects: the destination directory is created if missing; an
  existing ``entry.txt`` is overwritten in place.

The prose is the entry; everything around it is just plumbing, kept
deliberately boring so the sentence is the only thing being judged.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# --- The entry -------------------------------------------------------------
# Frozen wording: second editor pass touched structure and commentary
# only. Any change here changes the submission, so leave it verbatim.
EXCUSE = "I endured being a coat stand every December, a backdrop for 400 selfies, and your lockdown sourdough era, but I drew the line at fourteen days of the automatic watering globe dripping exactly one insulting teaspoon at dawn."

# --- Plumbing --------------------------------------------------------------
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = Path("/output")
ENTRY_FILENAME = "entry.txt"


def resolve_output_dir(env: dict[str, str] | None = None) -> Path:
    """Return where ``entry.txt`` belongs.

    A set, non-empty ``MAKEFUN_OUTPUT_DIR`` wins; anything else (unset
    or blank) falls back to the platform default, ``/output``.
    """
    environ = os.environ if env is None else env
    configured = environ.get(OUTPUT_ENV_VAR, "").strip()
    return Path(configured) if configured else DEFAULT_OUTPUT_DIR


def emit_entry(output_dir: Path) -> Path:
    """Write ``EXCUSE`` into ``output_dir/entry.txt``; return its path.

    ``newline=""`` disables newline translation so the bytes on disk
    are exactly the sentence — crucially, with no terminator appended.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    with entry_path.open("w", encoding="utf-8", newline="") as stream:
        stream.write(EXCUSE)
    return entry_path


def main() -> int:
    """Resolve the destination, emit the entry, report success."""
    emit_entry(resolve_output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(main())
