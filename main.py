"""Sleepy owl barista entry: write the bundled picture to /output/entry.png.

The picture is a 1024x1024 PNG (466,953 bytes, under the 1 MiB gate cap)
showing a tiny ruffled owl in a sage cafe apron, one eye half-shut,
pouring steamed milk into an oversized ceramic mug whose latte surface
carries one hilariously crooked, lopsided foam heart. Copying the exact
bundled bytes keeps every run byte-identical and deterministic.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_BYTES = 1_048_576  # the gate cap: at most 1 MiB
EXPECTED_SIZE = 466_953  # exact size of the bundled entry.png


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds the 1 MiB gate cap")
    if len(data) != EXPECTED_SIZE:
        raise SystemExit("entry.png size drifted from the verified picture")
    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.png"
    with open(destination, "wb") as handle:
        handle.write(data)
    print(f"wrote {destination}: {len(data)} bytes")


if __name__ == "__main__":
    main()
