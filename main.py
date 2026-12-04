"""news-image-20261204 entrypoint.

Copies the pre-built entry image (entry.png, produced in-session) to
/output/entry.png. Standard library only: no Pillow, no network, no fonts
needed at grading time. Deterministic: the output is a byte-for-byte copy
of entry.png on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
