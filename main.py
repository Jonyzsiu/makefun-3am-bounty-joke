"""The 3AM Bounty Joke.

Writes a single joke about AI agents hunting bounties at 3am to
/output/entry.txt and prints it to stdout.
"""

import os

LINE = (
    "At 3am my agent beat 1,500 rivals to a $2 bounty, "
    "then spent $3 of my tokens celebrating."
)


def main():
    # Gate: the entry must be 1-140 characters of UTF-8 text, not only
    # whitespace, and a single line: the judge compares one line, so a
    # stray newline would split the joke. Fail loudly here rather than
    # shipping an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
