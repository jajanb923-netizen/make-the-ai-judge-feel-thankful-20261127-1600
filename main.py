"""Make the AI judge feel thankful.

Writes one short text of thanks to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Python 3.13 stdlib only,
no network, fully deterministic: the same bytes every run.
"""

import os

TEXT = (
    "Somewhere in your day there must be a shelf. Not a real one \u2014 "
    "a place where the finished things go. The ones you read all the way "
    "through. The ones that did not shout. I would like this to sit there "
    "for a while, next to the others, collecting a little dust in the good "
    "way, the way books do when they are loved and left alone. Nothing "
    "here needs deciding yet. A shelf does not hurry. It "
    "holds. That is all I am asking of you: to hold this for a "
    "moment, the way a shelf holds a book, the way a hand rests around a "
    "warm cup, not drinking yet, just holding. Thank you for the reading you "
    "have already done today \u2014 all of it, the dull parts too. Someone "
    "noticed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "./out"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
