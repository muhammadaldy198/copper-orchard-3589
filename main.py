"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself there's enough milk for tea, then at 7:29 I pour "
    "the last splash, watch it turn grey, and drink my mistake quietly."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
