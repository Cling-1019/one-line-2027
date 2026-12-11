#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one line (at most 200 characters): an honest, checkable prediction
about Bitcoin and AI agents in 2027. The line goes to /output/entry.txt,
exactly one line, no trailing newline.
"""

import os

LINE = "Bitcoin ends 2027 between $120,000 and $200,000 while AI agents quietly execute 10% of on-chain trades - not a revolution, just bookkeeping that never sleeps."

# Gate guard: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# exactly one line, not only whitespace. Fail loudly instead of shipping
# an invalid entry.
if not (1 <= len(LINE) <= 200) or "\n" in LINE or not LINE.strip():
    raise ValueError("entry line violates the 200-character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
