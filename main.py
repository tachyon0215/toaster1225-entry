#!/usr/bin/env python3
"""Write the toaster's excuse to /output/entry.txt.

The excuse names the exact grudge the brief rewards: a crumb tray the
owner empties only once it smokes. The back half reframes the toaster's
whole job -- it is not a smoke alarm with slots -- so the punchline is
an image only a toaster could claim. 113 characters, inside the
160-character gate; selection record in SELECTION.md.
"""

import os

EXCUSE = (
    "I burned it because you only empty my crumb tray when it smokes; "
    "I am a toaster, not your smoke alarm with slots."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
