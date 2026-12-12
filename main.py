"""One image: the fridge at 3 a.m.

A layer cake, caught mid-party under the fridge light, eating a forkful
of itself — bite missing from its corner, crumbs on its face, party hat
tilted, clock showing 3:00, eyes darting sideways. The picture is
pre-rendered as entry.png beside this file; this entrypoint only copies
it into the output directory, byte for byte, every run.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"missing bundled image: {SOURCE}")
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
