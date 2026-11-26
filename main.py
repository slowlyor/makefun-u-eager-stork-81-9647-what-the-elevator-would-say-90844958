#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun entry.

Writes a single line, the funniest thing an elevator would say if it
could talk, to /output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = "One more person presses the button I've already lit and I'm taking the stairs out of spite."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
