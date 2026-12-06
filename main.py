"""News Image 6 December 2026 — emit the bundled front page.

The front page itself is stored in this repository at assets/entry.png.
This program only copies those bytes to /output/entry.png, so every run
writes exactly the same bytes and uses no network at all.
"""

from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parent / "assets" / "entry.png"
DESTINATION = Path("/output") / "entry.png"


def emit() -> int:
    """Copy the bundled picture out; return a process exit code."""
    if not SOURCE.is_file():
        print(f"bundled picture is missing: {SOURCE}", file=sys.stderr)
        return 1
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    size = DESTINATION.stat().st_size
    print(f"wrote {DESTINATION} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit())
