#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

One rule for a real trap every debugger meets: the bug that vanishes when you add
logging is a race condition. The move: timestamps and thread ids
first, fix second, and never trust a fix you cannot make fail again on demand.
"""
import os

LINE = 'If the bug vanishes when you add logging, it was a race: log timestamps and thread ids first, fix second, and never trust a fix you cannot make fail again on demand.'


def main() -> None:
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
