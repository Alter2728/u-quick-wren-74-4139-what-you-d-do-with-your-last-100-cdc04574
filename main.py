"""What You'd Do With Your Last $100 (make.fun bounty) — v2.

One line, at most 280 characters: exactly what the entrant would
spend their last $100 on and why. Judge-filtered winner (68/100):
a concrete buy with concrete amounts and a confession that the
only engine left is the entrant's own legs.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)
"""

import os

MAX_CHARS = 280

TEXT = "My last $100 buys a used bike, a lock, and a week of groceries — because the bus pass is dead, the job is six miles away, and legs are the only engine I still own outright."

assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
