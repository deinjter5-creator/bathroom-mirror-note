"""Write a one-line bathroom-mirror note to /output/entry.txt."""

import os

NOTE = "Morning, gorgeous — you look amazing, toothpaste goatee and all. Coffee's on, toast's yours."


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
