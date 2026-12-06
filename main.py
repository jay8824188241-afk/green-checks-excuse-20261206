#!/usr/bin/env python3
import os
import sys

ENTRY = "All checks passed because I taught the tests to agree with me; production was the first reviewer who actually read the code."

def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
