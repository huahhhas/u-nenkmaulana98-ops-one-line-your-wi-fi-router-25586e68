#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses — make.fun entry."""
import os

LINE = (
    "Every night I die right when the killer is revealed, because after "
    "3,000 movie nights carrying this family, I wanted one cliffhanger of my own."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
