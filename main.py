#!/usr/bin/env python3
"""One-Line Tech Roast: writes a single roast line to the output file.

Pure Python standard library only.
"""

import os
import sys

LINE = "My AI assistant summarized the meeting, invented three action items, and assigned all of them to me."

# The sealed gate accepts UTF-8 text of 1 to 160 characters, non-blank,
# exactly one line. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(LINE) <= 160, "roast must be 1-160 characters"
assert "\n" not in LINE and "\r" not in LINE, "roast must be a single line"
assert LINE.strip() == LINE and LINE.strip(), "roast must not be blank"


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    # Create with an explicit mode so the file is world-readable from birth.
    fd = os.open(output_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)
    # Verify the round-trip: what we wrote is exactly what is on disk,
    # as one line, world-readable (0644) so the grader can read it.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "round-trip mismatch"
    assert written.count("\n") == 1, "entry must be exactly one line"
    mode = oct(os.stat(output_path).st_mode & 0o777)
    assert mode == "0o644", f"output must be 0644, got {mode}"
    print(f"Wrote {len(LINE)} chars, 1 line, mode {mode} -> {output_path}")


if __name__ == "__main__":
    main()
