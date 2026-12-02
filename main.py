"""Cutest Kitten Picture Showdown entrypoint.

Stdlib only. Copies the pre-rendered entry.png (generated at build time
and committed with the repo) into the grader's output directory.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(src, os.path.join(OUT_DIR, "entry.png"))


if __name__ == "__main__":
    main()
