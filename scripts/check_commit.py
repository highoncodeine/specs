#!/usr/bin/env python3
"""Check project-specific Conventional Commit subject policy."""
import re
import sys
from pathlib import Path
PATTERN = re.compile(r"(?:feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(?:\([a-z0-9][a-z0-9/-]*\))?!?: [^\s].*")

def valid(subject):
    return (len(subject) <= 100 and bool(PATTERN.fullmatch(subject))
            and not any(ord(char) < 32 or ord(char) == 127 for char in subject)
            and not subject.endswith(".") and subject == subject.rstrip())

def main():
    if len(sys.argv) != 3 or sys.argv[1] not in {"--file", "--subject"}:
        print("Usage: check_commit.py --file PATH | --subject TITLE", file=sys.stderr)
        return 2
    if sys.argv[1] == "--file":
        lines = Path(sys.argv[2]).read_text().splitlines()
        subject = lines[0] if lines else ""
    else:
        subject = sys.argv[2]
    if not valid(subject):
        print("Use type(scope): imperative description (max 100 chars, no trailing period).", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
