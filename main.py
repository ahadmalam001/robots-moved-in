#!/usr/bin/env python3
"""The robots moved in: a one-line joke.

No invasion, no uprising. They arrived one appliance at a
time, each with a small opinion, until the house had more
residents than the lease allows.
"""

import os
from pathlib import Path

# The whole household in one line, inside the 240 cap.
ROBOT_LINE = (
    "The robots didn't storm the house; they moved in politely — "
    "the vacuum has opinions about the rug, the fridge judges "
    "the leftovers, and the kettle now starts every morning "
    "with 'per my last boil…'"
)


def output_path() -> Path:
    """Graders read /output/entry.txt. MAKEFUN_OUTPUT_DIR
    overrides the directory for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # Rent was discussed. The robots offered firmware
    # updates and a firmware update about the updates.
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Filed with the house manager, who is also a robot now.
    target.write_text(ROBOT_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
