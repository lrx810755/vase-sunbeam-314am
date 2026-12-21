"""The cat's official statement on the vase incident (261 of 280 chars)."""

import os

EXCUSE = (
    "At 3:14 a.m. I nudged Grandma Rose's blue vase, the one with the "
    "chipped gold rim, two inches, watched it wobble for nine full "
    "seconds, then let gravity sign the paperwork: you parked it in "
    "my 7 a.m. sunbeam, Brenda, and I don't share real estate with "
    "crockery."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
