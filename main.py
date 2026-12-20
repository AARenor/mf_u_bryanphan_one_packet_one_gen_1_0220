"""Write one noodle-upgrade sentence for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "A soft-boiled egg splits over the noodles, its jammy yolk gilding every strand while soy-scented steam fogs the kitchen window."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    return Path(os.environ["OUTPUT_DIR"]) if "OUTPUT_DIR" in os.environ else Path("/output")


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
