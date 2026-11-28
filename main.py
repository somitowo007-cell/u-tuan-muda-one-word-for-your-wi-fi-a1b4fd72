"""Wi-Fi entry: write one word for the Wi-Fi to /output/entry.txt.

Stdlib only, no network, deterministic. Output path resolution:
OUTPUT_PATH (full file path) takes precedence, else
MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt.
"""
import os
from pathlib import Path

ENTRY = "Catfishing"


def resolve_output() -> Path:
    if os.environ.get("OUTPUT_PATH"):
        return Path(os.environ["OUTPUT_PATH"])
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 20, "entry must be 1 to 20 characters"
    out = resolve_output()
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    tmp.replace(out)


if __name__ == "__main__":
    main()
