#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

ENTRY = "Do one small thing today that your future self will thank you for \u2014 then do it again tomorrow."
# Gate: entry.txt must be UTF-8 text of 1 to 120 characters, not only whitespace.
# This line is 94 characters.


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
