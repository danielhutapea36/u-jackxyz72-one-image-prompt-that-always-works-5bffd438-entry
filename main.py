#!/usr/bin/env python3
"""One Image Prompt That Always Works.

Writes a two-line text to /output/entry.txt:
  line 1 - a reusable image-generation prompt (<=140 chars) with a
           {subject} slot, so it can be pointed at many different
           subjects and still produce a believable picture;
  line 2 - the one concrete visual detail the prompt forces.

Deterministic, stdlib only, no network, no secrets.
"""

import os

PROMPT = "{subject} on a worn wooden table at dusk, a chipped enamel mug, steam curling off the mug"
DETAIL = "A chipped enamel mug, steam curling off it"

BANNED = ("stunning", "beautiful", "realistic", "8k")


def main() -> None:
    assert len(PROMPT) <= 140, "prompt line exceeds 140 characters"
    lowered = PROMPT.lower()
    for word in BANNED:
        assert word not in lowered, f"banned word in prompt: {word}"
    text = PROMPT + "\n" + DETAIL + "\n"
    assert len(text) <= 140, "whole entry must be 1-140 characters"
    assert text.count("\n") == 2, "entry must be exactly two lines"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
