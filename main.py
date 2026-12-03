"""Entry for make.fun's "One Sentence, One Unpopular Truth" bounty.

Writes exactly one sentence -- a brutally honest, slightly unpopular
truth about everyday life on the internet -- to /output/entry.txt.

The line: people do not ghost out of rudeness; they ghost because
answering would force them to admit they do not care. It is the thing
everyone half knows about unread messages and nobody says out loud.

The output path honours MAKEFUN_OUTPUT_DIR so the judge harness can
point it at /output; defaulting to /output keeps the local run
identical to the judged run. The entry is self-checked against the
contest gate (UTF-8, 1-200 characters, exactly one line, not blank)
and refuses to write an invalid entry.
"""
import os
import sys

LINE = "People don't ghost you because they're rude; they ghost you because replying would force them to admit they don't care."

def validate_line(line):
    """Gate check: one sentence, 1-200 characters, not blank."""
    if not line or not line.strip():
        return "entry is empty"
    if "\n" in line or "\r" in line:
        return "entry is not a single line"
    if not 1 <= len(line) <= 200:
        return "entry is %d characters, outside 1-200" % len(line)
    return None

def main():
    problem = validate_line(LINE)
    if problem:
        print("invalid entry: %s" % problem, file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
