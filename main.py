# The Robots Moved In: One-Line Joke Contest
#
# Entry program for the make.fun bounty "The Robots Moved In: One-Line Joke Contest"
# (u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7).
#
# What it does: it writes one line (at most 240 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (196 characters, inside the 1-240 gate).
LINE = "The robots didn't storm the house; they moved in politely — the vacuum has opinions about the rug, the fridge judges the leftovers, and the kettle now starts every morning with 'per my last boil…'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
