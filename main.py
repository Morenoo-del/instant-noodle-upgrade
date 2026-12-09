"""One Instant Noodle Pack, One Genius Upgrade.

Writes one line describing a genius upgrade for one instant noodle
pack to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt locally).
"""

import os

ENTRY = (
    "Crack the egg into the dry noodles, crush the pack over it, and "
    "shake: the crumbs turn the seasoning into a crunchy coat, so the "
    "bowl eats like fried chicken in a noodle costume."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()