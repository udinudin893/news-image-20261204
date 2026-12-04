"""news-image-20261204 entrypoint.

Copies the pre-built entry image (entry.png, produced in-session) to
/output/entry.png. Standard library only: no Pillow, no network, no fonts
needed at grading time. Deterministic: the output is a byte-for-byte copy
of entry.png on every run. The copy is guarded: entry.png must start with
the PNG magic bytes, so a corrupt or truncated asset fails loudly instead
of silently grading a broken file.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    with open(SRC, "rb") as f:
        header = f.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        raise ValueError("entry.png is not a valid PNG file")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
