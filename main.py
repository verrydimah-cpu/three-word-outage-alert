"""Three-word production outage alert.

Joke mechanic: the alert itself is a tongue-twister incident report --
the rollback, the thing meant to save prod, has itself rolled back.
The parenthetical escalates instead of explaining: the team is now
deploying in circles, so the cure has become the outage.
"""

import os

LINE = "Rollback Rolled Back (we're deploying in circles)"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
