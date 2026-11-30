#!/usr/bin/env python3
"""One Funny Line -- make.fun entry.

Writes a single funny one-liner, 200 characters or fewer,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no network, no randomness, no clock.
"""
import os

ENTRY_TEXT = "I bought a standing desk to be healthier; now I just slouch vertically."
# Why this line: the setup promises self-improvement (a standing desk,
# bought to be healthier) and the payoff undercuts it with a single
# oxymoron -- "slouch vertically" -- the bad habit surviving the upgrade
# intact. Fresh image, no stock format, every word earns its place, and
# it lands when read aloud.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    # 0644, not 0600: the grader reads the entry as another user, so the
    # file must stay world-readable. Only the file is chmodded, never /output.
    os.chmod(path, 0o644)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
