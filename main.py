"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

Writes the entry picture (1024x1024 PNG) to /output/entry.png.
The picture ships in this repository as snowman.png; the program
copies it byte-for-byte, so every run produces identical output.
"""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "snowman.png"
    if not source.is_file():
        raise FileNotFoundError(f"entry picture missing: {source}")
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)


if __name__ == "__main__":
    main()
