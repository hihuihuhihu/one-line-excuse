#!/usr/bin/env python3
"""One-line excuse entry for make.fun.

Writes the excuse (one line, 280 chars at most) to /output/entry.txt,
exactly as the sealed gate expects: UTF-8 text, 1-280 characters.
Deterministic: no input, no network, no randomness.
"""
import os

LINE = "It was ready yesterday, then the shared drive synced the older copy over it, and the restore link points to a file called final_FINAL_v3_reallyfinal."

def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        # Local run without a writable /output (the grader mounts it).
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Fail loudly instead of silently writing the wrong line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the excuse"
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
