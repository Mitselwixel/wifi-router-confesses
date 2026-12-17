"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single first-person confession line, spoken by the router,
to /output/entry.txt. Deterministic, standard library only, with no
randomness, network access, or dependence on the clock.
"""

import os

LINE = (
    "I don't die at the climax by accident: at 2 a.m. your fridge "
    "livestreams its leftovers, and I refuse to be the unpaid "
    "cameraman for expired yogurt."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
