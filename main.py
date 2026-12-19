"""Writes the group chat reply to entry.txt."""

from os import environ
import pathlib

LINE = "I've archived this thread and disabled the search bar for everyone's safety."


def destination():
    root = environ.get("MAKEFUN_OUTPUT_DIR")
    folder = pathlib.Path(root) if root else pathlib.Path(__file__).resolve().parent / "output"
    return folder / "entry.txt"


def main():
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == '__main__':
    main()
