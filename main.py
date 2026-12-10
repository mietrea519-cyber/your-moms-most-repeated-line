#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun bounty entry.

Writes one line, the sentence mom has repeated ten thousand times,
to /output/entry.txt.
"""

import os

LINE = (
    "Eat your rice before it gets cold \u2014 you\u2019re skin and bones, "
    "and I saw you bury the vegetables under the chicken. "
    "There\u2019s more in the pot."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
