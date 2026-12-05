#!/usr/bin/env python3
"""make.fun entry: 'Sum up 4 December's world news in one image'.

The artwork ships in this repository as entry.jpg (1024x1024 JPEG,
248,542 bytes). This program copies it byte-for-byte to
/output/entry.png, so every run writes identical bytes.
Python 3 standard library only, no network access.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")


if __name__ == "__main__":
    main()
