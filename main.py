#!/usr/bin/env python3
"""Entry program for make.fun: writes exactly one text to /output/entry.txt.

Runs with the Python 3.13 runtime, standard library only, no network.
The output path defaults to /output/entry.txt (the harness path) and can be
overridden with MAKEFUN_OUTPUT_DIR or OUTPUT_PATH for local testing.
"""

import os

# The entry itself: a dog's Yelp review of living with its owner.
# The rating comes first, then one exact household habit (the same coffee
# reheated three times and forgotten beeping in the microwave, with the
# owner apologising to the dog as if the dog did it), then the thing the
# dog keeps coming back for (the warm couch spot, always left for it),
# and a reviewer's verdict to close. 198 characters, inside the 1-199 gate.
ENTRY_TEXT = (
    "★★★★☆ He reheats the same coffee three times, forgets it beeping "
    "in the microwave, and apologizes to me like I did it — docked a "
    "star, but he leaves me the warmest couch spot. Would live here again."
)


def main():
    out_path = os.environ.get("OUTPUT_PATH")
    if not out_path:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
