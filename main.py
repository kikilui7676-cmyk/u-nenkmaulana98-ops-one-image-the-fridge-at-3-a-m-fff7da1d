#!/usr/bin/env python3
"""Deliver the bundled entry image to the make.fun output directory.

The artwork (entry.png, 1024x1024) ships in this repository; this program
only copies it byte-for-byte so the result is identical on every run and
needs nothing beyond the standard library.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR when set, otherwise the harness default /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(source, dest)
    if sha256_of(source) != sha256_of(dest):
        print("copy verification failed: sha256 mismatch", file=sys.stderr)
        return 1
    size = dest.stat().st_size
    if size > 1024 * 1024:
        print(f"entry.png exceeds 1 MiB: {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({size} bytes, sha256 {sha256_of(dest)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
