"""Entry program for the Cutest Cat Photo Contest.

Copies the entry photo (cat.png, stored next to this file) to
/output/entry.png using only the Python standard library.
"""

import os
import shutil

MAX_BYTES = 1048576  # 1 MiB gate limit


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.png")
    if not os.path.isfile(src):
        raise FileNotFoundError(f"entry photo missing: {src}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size <= MAX_BYTES, f"entry.png too large: {size} bytes"
    print(f"Wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
