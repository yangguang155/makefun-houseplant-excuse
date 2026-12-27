#!/usr/bin/env python3
"""Houseplant excuse — make.fun one-sentence entry.

Running this script drops the plant's single-sentence defence into
``entry.txt`` inside the folder named by ``MAKEFUN_OUTPUT_DIR``
(falling back to ``/output``). The file holds just that line: no
extra sentences, no line break at the end.
"""

import os

# The judged line itself. Wording is frozen — do not edit.
EXCUSE = "I endured being a coat stand every December, a backdrop for 400 selfies, and your lockdown sourdough era, but I drew the line at fourteen days of the automatic watering globe dripping exactly one insulting teaspoon at dawn."


def write_entry() -> str:
    """Write EXCUSE to entry.txt and return the path used."""
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, "entry.txt")
    with open(target_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return target_path


if __name__ == "__main__":
    write_entry()
