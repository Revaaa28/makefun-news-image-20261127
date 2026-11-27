#!/usr/bin/env python3
"""make.fun entrypoint for news-image-20261127 (revision 1).

Copies the committed entry.png to /output/entry.png using only the
Python standard library.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    with open(SRC, "rb") as fh:
        data = fh.read()
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
