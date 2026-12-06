"""Drop It Like It's Prod — one-liner entry.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
The gate wants UTF-8 text of 1 to 280 characters; this line is 124.
Stdlib only.
"""

import os

LINE = (
    "The production database is gone. My postmortem is already written: "
    "root cause, the 3 a.m. deploy you approved in 14 seconds."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
