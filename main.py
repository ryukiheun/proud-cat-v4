"""Proud Cat, Obvious Crime Scene: Wordless Picture.

Copies the bundled picture to the output directory as entry.png.
"""

import os
import shutil


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "picture.png")
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
