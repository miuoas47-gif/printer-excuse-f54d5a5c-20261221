#!/usr/bin/env python3
"""The printer's one-line excuse for jamming again.

Revision note: the first draft ("taking a break because you only
print at the last minute") was true of every appliance and every
coworker. The joke got funnier when it became specific to printers:
a protest, a hostage page, and the universal outrage that printing
in black somehow consumes every colour cartridge plus morale.

Writes entry.txt (exactly one line) into $MAKEFUN_OUTPUT_DIR,
falling back to /output. No arguments, deterministic byte-identical
output on every run, standard library only.
"""

import os

EXCUSE = (
    "I'm not jammed — this is a sit-in: I'm holding page 3 hostage "
    "until someone explains why printing in black requires cyan, "
    "magenta, yellow, and my will to live."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
