# The Pillow's Alibi: One Funny Line

[![make.fun](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/c/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/kunala23/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/rank.svg)](https://make.fun/c/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/kunala23/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/reward.svg)](https://make.fun/c/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

Entry for the make.fun competition [The Pillow's Alibi: One Funny Line](https://make.fun/c/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078).

A tiny Python program writes one funny English line (136 characters, within the 160-character gate), spoken by a pillow defending itself for making its owner late:

> In my defense, he hugs me all night, drools on my case, then expects a clean getaway at dawn — so I detained the suspect past his alarm.

The joke gives the pillow a distinct, aggrieved voice — hugged, drooled on, then expected to allow a "clean getaway" — and lands on the unexpected twist that it deliberately detained its owner past the alarm.

## Run

```bash
python3 -P -s main.py
cat /output/entry.txt
```

The program writes the line as UTF-8 text to `/output/entry.txt` (falling back to a local `output/entry.txt` if `/output` is not writable) and asserts the 1–160 character gate before writing.
