#!/usr/bin/env python3
"""Write one funny Monday-morning excuse line to entry.txt."""

import os

LINE = "Sorry I'm late — my alarm went off at 6, I snoozed it in my sleep, and woke up at 7:40 cradling my phone like a newborn I don't remember having."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE

    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
