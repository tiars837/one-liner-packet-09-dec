#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry program.

Writes one vivid sentence (145 characters) naming the single best
real-world upgrade for a packet of instant noodles to /output/entry.txt.

The upgrade: a spoonful of inky black-garlic oil (mayu), the signature
topping of Kumamoto ramen — smoky, nutty, glossy — whisked into the
broth. A home cook can buy it or make it tonight by charring garlic in
oil until black and blending it smooth.

Deterministic: the same text on every run. Only the Python standard
library is used, and no network access is needed.
"""

import os

ENTRY = (
    "Whisk a spoonful of inky black-garlic oil into the broth until it "
    "turns smoky, nutty and glossy, and the packet tastes like a "
    "Kumamoto ramen bar."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_FILE = "entry.txt"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of the mounted output directory, never the
    # directory itself: the grader mounts /output, and deleting the mount
    # point fails with EBUSY.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(OUTPUT_DIR, OUTPUT_FILE), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
