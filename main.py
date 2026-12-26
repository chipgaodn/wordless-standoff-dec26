#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Copies the bundled entry.png (1024x1024, no text) to /output/entry.png.
"""
import shutil
from pathlib import Path


def main() -> Path:
    """Write the standoff image to /output, falling back to the cwd.

    Returns the path actually written, and verifies the copy is
    byte-identical in size so a truncated write fails loudly instead
    of silently submitting a corrupt PNG.
    """
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file() or src.stat().st_size == 0:
        raise FileNotFoundError(f"missing bundled image: {src}")
    for dest_dir in (Path("/output"), Path.cwd()):
        try:
            dest_dir.mkdir(parents=True, exist_ok=True)
            dest = dest_dir / "entry.png"
            if dest.resolve() != src.resolve():
                shutil.copyfile(src, dest)
            if dest.stat().st_size != src.stat().st_size:
                raise OSError(f"size mismatch writing {dest}")
            return dest
        except OSError:
            continue
    raise OSError("could not write entry.png to /output or cwd")


if __name__ == "__main__":
    main()
