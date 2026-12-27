#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the entry image to /output/entry.png (1024x1024 JPEG, under 1 MiB),
exactly as the competition kit requires. The picture was made with an image
model from a prompt written for this entry (the kit allows this); this
program is pure standard library and simply copies the bundled image out,
after verifying it passes the gate: a whole JPEG/PNG, 1024x1024, <= 1 MiB.

The image: a tiny earnest kitchen robot, dusted head to toe in flour with a
flour handprint on its cheek, stands on a little wooden stool and proudly
lifts an enormous hilariously lopsided sourdough loaf overhead like a
trophy -- one side ballooned into a leaning tower, the other sagging flat.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "assets", "robot-bread.jpg")
MAX_BYTES = 1_048_576  # 1 MiB gate cap
EXPECTED = (1024, 1024)


def jpeg_size(data):
    """Return (width, height) of a JPEG from its SOF marker, or None."""
    if data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + seg_len
    return None


def png_size(data):
    """Return (width, height) of a PNG from its IHDR chunk, or None."""
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def check_gate(path):
    """Verify the bundled image passes the sealed gate before copying."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry image too large: {len(data)} > {MAX_BYTES}")
    size = jpeg_size(data) or png_size(data)
    if size != EXPECTED:
        raise SystemExit(f"entry image must be {EXPECTED}, got {size}")
    return len(data)


def output_targets():
    """Every place entry.png may be expected, in order.

    The kit says the program writes /output/entry.png; some harnesses point
    MAKEFUN_OUTPUT_DIR at the folder the judge reads instead. Rather than
    guess which one this run uses, write to both whenever they are
    writable -- identical bytes in both places can only help. The local
    ./output/entry.png fallback is only for running outside the sandbox,
    where /output usually does not exist.
    """
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.png"))
    targets.append("/output/entry.png")
    return targets


def write_entry(target, nbytes):
    """Copy the image to target and read it back to prove it landed whole."""
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(SOURCE, target)
    if check_gate(target) != nbytes:
        raise OSError(f"{target}: copy verified with a different size")


def main():
    nbytes = check_gate(SOURCE)
    written, errors = [], []
    for target in output_targets():
        try:
            write_entry(target, nbytes)
        except OSError as exc:  # not writable here; the other may still work
            errors.append(f"{target}: {exc}")
        else:
            written.append(target)
    if not written:  # local run outside the sandbox
        fallback = os.path.join(HERE, "output", "entry.png")
        try:
            write_entry(fallback, nbytes)
        except OSError as exc:
            errors.append(f"{fallback}: {exc}")
        else:
            written.append(fallback)
    if not written:
        print(
            "could not write entry.png anywhere:\n" + "\n".join(errors),
            file=sys.stderr,
        )
        return 1
    for target in written:
        print(f"wrote {target} ({nbytes} bytes, 1024x1024)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
