"""Entry for the Funniest CAPTCHA One-Liner bounty.

A tiny deterministic program: it drops one joke line into entry.txt
inside the output directory, and nothing else.
"""

import os
import sys


LINE = "I waved 40,000 robots through today. You are the first one I have had to think about."


def check_line(text):
    """Raise ValueError unless text is a single usable line."""
    problems = []
    if text.strip() == "":
        problems.append("line must not be empty or whitespace-only")
    if any(ch in text for ch in ("\n", "\r")):
        problems.append("line must not contain a newline or carriage return")
    if not 1 <= len(text) <= 200:
        problems.append("line must be between 1 and 200 characters long")
    if problems:
        raise ValueError("; ".join(problems))


def main():
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
