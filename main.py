"""Cutest Dog Picture Showdown entry.

Writes the bundled dog picture to the output directory as entry.png.
The gate accepts a whole PNG or JPEG at most 1 MiB and 1024x1024;
dog.jpg is a 1024x1024 JPEG, copied byte for byte so both grader
runs produce identical output.
"""

import os
import shutil
import sys

# Gate caps for /output/entry.png (competition rules).
MAX_BYTES = 1_048_576  # 1 MiB
MAX_PIXELS = 1024  # per side; dog.jpg is 1024x1024


def bot_dir() -> str:
    env = os.environ.get("MAKEFUN_BOT_DIR")
    if env:
        return env
    return os.path.dirname(os.path.abspath(__file__))


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "out")


def main() -> int:
    src = os.path.join(bot_dir(), "dog.jpg")
    if not os.path.isfile(src):
        # Fall back to the script's own directory.
        alt = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dog.jpg")
        if os.path.isfile(alt):
            src = alt
        else:
            print(f"missing bundled image: {src}", file=sys.stderr)
            return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"bundled image too large for gate: {size} > {MAX_BYTES}", file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
