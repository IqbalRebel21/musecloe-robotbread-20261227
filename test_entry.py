#!/usr/bin/env python3
"""Gate + determinism checks for the robot-bread entry (stdlib only)."""

import hashlib
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import main  # noqa: E402


def digest(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def run_into(directory):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=directory)
    subprocess.run(
        [sys.executable, os.path.join(HERE, "main.py")],
        check=True,
        env=env,
        capture_output=True,
        text=True,
    )
    return os.path.join(directory, "entry.png")


def main_test():
    nbytes = main.check_gate(main.SOURCE)
    assert nbytes <= main.MAX_BYTES, nbytes
    with tempfile.TemporaryDirectory() as tmp:
        first = run_into(os.path.join(tmp, "one"))
        second = run_into(os.path.join(tmp, "two"))
        assert os.path.basename(first) == "entry.png"
        assert main.check_gate(first) == nbytes
        assert digest(first) == digest(second) == digest(main.SOURCE)
    print(f"OK: gate passes ({nbytes} bytes, 1024x1024), runs byte-identical")
    return 0


if __name__ == "__main__":
    raise SystemExit(main_test())
