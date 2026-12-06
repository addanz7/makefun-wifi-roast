"""Roast your Wi-Fi: a single brutal line, at most 180 characters.

roast.txt is the burn. This little program refuses to ship anything
that is not exactly one line inside the limit, prints it, and files
it under MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os
import sys
from pathlib import Path

HARD_LIMIT = 180
ROAST_PATH = Path(__file__).resolve().parent / "roast.txt"


def load_roast(path=ROAST_PATH):
    burn = path.read_text(encoding="utf-8").strip()
    if "\n" in burn:
        raise ValueError("the roast must fit on one line")
    if not burn:
        raise ValueError("empty roast; the Wi-Fi wins by default")
    if len(burn) > HARD_LIMIT:
        raise ValueError(f"{len(burn)} chars exceeds the {HARD_LIMIT} limit")
    topic = burn.lower()
    if "wi-fi" not in topic and "wifi" not in topic and "router" not in topic:
        raise ValueError("the roast has to name its target: the Wi-Fi")
    return burn


def deliver(burn):
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        folder = Path(out)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(burn + "\n", encoding="utf-8")
    print(burn)


if __name__ == "__main__":
    deliver(load_roast())
    sys.exit(0)
