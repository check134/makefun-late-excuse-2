#!/usr/bin/env python3
"""Print a one-line excuse for being late to work."""

LINE = (
    "Sorry I'm late \u2014 a drone dropped a stranger's divorce papers "
    "on my roof, and I had to return them discreetly before my sprinklers "
    "watered the evidence."
)


def main() -> None:
    print(LINE)
    from pathlib import Path

    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
