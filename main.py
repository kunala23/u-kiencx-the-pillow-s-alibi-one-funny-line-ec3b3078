"""The Pillow's Alibi: One Funny Line.

Writes one English line, spoken by a pillow defending itself for
making its owner late, to /output/entry.txt (gate: 1-160 chars).
"""

import os

LINE = (
    "In my defense, he hugs me all night, drools on my case, then expects "
    "a clean getaway at dawn — so I detained the suspect past his alarm."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {out_path}: {LINE}")


if __name__ == "__main__":
    main()
