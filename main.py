"""Copy the bundled entry.png to the output directory.

Standard library only: the grading environment has no Pillow,
so this entrypoint must not depend on any imaging package.
The image bytes are passed through untouched.
"""

import os
import sys


def resolve_source():
    base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, "entry.png")


def main():
    src = resolve_source()

    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    os.makedirs(out_dir, exist_ok=True)

    with open(src, "rb") as src_file:
        payload = src_file.read()

    dst = os.path.join(out_dir, "entry.png")
    # Write as a brand-new file so no restrictive source mode is inherited.
    with open(dst, "wb") as dst_file:
        dst_file.write(payload)

    # Make the result readable by the user that collects the output.
    os.chmod(dst, 0o644)
    print(f"copied {src} -> {dst} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
