"""The Resolution I Already Broke: One Funny Line: one funny line, 160 characters or fewer.

Writes the line to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
output directory for local runs) and prints it.
"""

import os

LINE = 'I resolved to quit doomscrolling, then at 12:04 a.m. read 400 comments under a post titled "Why You Can\'t Sleep"—from bed.'

assert len(LINE) <= 160, f"Line is {len(LINE)} characters; limit is 160."
assert "\n" not in LINE, "Line must be a single line."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
