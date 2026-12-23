"""The Cat Clearly Did Not Knock Over That Mug.

Writes one square 1024x1024 JPEG to /output/entry.png: a chubby orange
tabby sitting calmly on a kitchen table beside a freshly toppled red
coffee mug, coffee spilled across the wood, wearing a wide-eyed look of
total innocence. The picture is embedded as base85 text in cat_image.b85
so the program needs no network and no third-party packages.
"""

import base64
import os
import sys


def load_picture():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "cat_image.b85"),
        os.path.join(os.getcwd(), "cat_image.b85"),
        "cat_image.b85",
    ]
    for path in candidates:
        if os.path.exists(path):
            with open(path, "r", encoding="ascii") as handle:
                return base64.b85decode("".join(handle.read().split()))
    raise FileNotFoundError("cat_image.b85 not found next to main.py")


def main():
    picture = load_picture()
    if not picture.startswith(b"\xff\xd8"):
        raise ValueError("embedded picture is not a JPEG")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(picture)
    # The cat, for the record, was nowhere near the mug.
    print(f"wrote {out_path} ({len(picture)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
