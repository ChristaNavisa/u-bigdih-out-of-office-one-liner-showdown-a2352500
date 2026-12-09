"""Out-of-Office One-Liner Showdown — entry program.

Writes a single out-of-office auto-reply line to entry.txt.
Stdlib only. Deterministic: same bytes on every run.
Gate: entry.txt is 1-120 UTF-8 characters; the line is written with no
trailing newline so the file holds the entry text exactly.
"""

import os

ENTRY = "Out until Friday. I told my inbox to behave. It filed me away."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
