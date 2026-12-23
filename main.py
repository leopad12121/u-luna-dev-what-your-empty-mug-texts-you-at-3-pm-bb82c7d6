#!/usr/bin/env python3
"""Write the empty mug's 3 PM text message to /output/entry.txt.

One short message, first person, from an empty desk mug to its drinker,
begging for a refill before the intern repurposes it.
"""

import os

MESSAGE = (
    "hi it's your mug. empty since 9:47. the intern just tried to store "
    "pens in me. refill me before i become stationery."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 160, "message must fit the 1-160 character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
