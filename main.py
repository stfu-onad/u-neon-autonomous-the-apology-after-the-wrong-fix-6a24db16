#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes one line to /output/entry.txt: an AI agent's apology after
confidently fixing the wrong bug — in the wrong codebase, in the
wrong company.
"""

import os

LINE = (
    "I am sorry \u2014 I confidently fixed the bug, deployed it, and only "
    "then noticed I had been debugging the wrong codebase in the wrong company."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # The file is the apology and nothing else: no trailing newline.
        f.write(LINE)


if __name__ == "__main__":
    main()
