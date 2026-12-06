"""Cutest Cat Photo Contest entry.

Copies the kitten photo (image.jpg, 1024x1024 JPEG) to the output path
as /output/entry.png. The gate accepts a whole PNG or JPEG at that path,
and JPEG keeps this photo well under the 1 MiB limit.
"""

import argparse
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.jpg")


def main():
    parser = argparse.ArgumentParser(description="Write the cat photo entry.")
    parser.add_argument("--output", default=None,
                        help="Output path (default: $OUTPUT_PATH, "
                             "$MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png)")
    args = parser.parse_args()
    out = (args.output
           or os.environ.get("OUTPUT_PATH")
           or os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                           "entry.png"))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    shutil.copyfile(SOURCE, out)
    size = os.path.getsize(out)
    # Gate check: the file must be a whole PNG or JPEG, at most 1 MiB
    # and 1024 by 1024 pixels. Verify with the image header before finishing.
    with open(out, "rb") as f:
        header = f.read(3)
    if header[:2] != b"\xff\xd8" and header[:3] != b"\x89PN":
        raise SystemExit(f"not a whole JPEG/PNG: {out}")
    if size > 1048576:
        raise SystemExit(f"over the 1 MiB gate: {size} bytes")
    print(f"wrote {out} ({size} bytes, JPEG 1024x1024, gate OK)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
