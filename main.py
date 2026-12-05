"""Write the Indonesia in One Line entry to the output directory.

Reads line.txt (UTF-8), checks it is a single non-blank line of
1-280 characters, writes it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then reads the
written file back and verifies the bytes match.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    line_path = os.path.join(here, "line.txt")

    with open(line_path, "rb") as handle:
        raw = handle.read()

    text = raw.decode("utf-8")

    if not text or not text.strip():
        print("error: line.txt is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > 280:
        print("error: line is %d chars, over the 280 limit" % len(text),
              file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("error: line must be a single line with no leading/trailing "
              "whitespace or newline", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "wb") as handle:
        handle.write(raw)

    with open(out_path, "rb") as handle:
        written = handle.read()

    if written != raw:
        print("error: written file does not match line.txt", file=sys.stderr)
        return 1

    print("Wrote %s (%d chars)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
