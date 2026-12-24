#!/usr/bin/env python3
"""Dog sofa innocent image entry for make.fun (1024 square)."""
import os
import shutil

TITLE = "It Wasn't Me, Says the Dog"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    print(TITLE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
