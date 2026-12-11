"""Write the 3-ingredient recipe line to /output/entry.txt.

Entry (153 chars, one line): a 3-ingredient home recipe that tastes
expensive -- mushrooms, butter, parmesan, with the trick of searing the
mushrooms until they crisp at the edges and folding them into browned
butter.
"""

import os

ENTRY = (
    "Mushrooms, butter, parmesan: sear the mushrooms until they crisp "
    "at the edges, then fold into browned butter and parmesan \u2014 "
    "steakhouse umami for pennies."
)


def main() -> None:
    # Gate: the entry must be 1-160 characters, one line, no trailing newline.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
