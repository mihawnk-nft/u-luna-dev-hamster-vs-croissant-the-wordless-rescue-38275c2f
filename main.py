"""Hamster vs. Croissant: The Wordless Rescue.

Copies the bundled wordless comedy image (tiny hamster in a red rescue scarf
dragging a giant croissant across a cozy kitchen counter) to the gate path.
Pure stdlib, no network, deterministic.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.jpg")
DST = "/output/entry.png"


def main() -> None:
    if not os.path.isfile(SRC):
        raise SystemExit(f"missing bundled image: {SRC}")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
