[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/smokerpm/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/smokerpm/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World Today — 27 November 2026

My entry for the [make.fun bounty **news-image-20261127**](https://make.fun/bounty/news-image-20261127): one image that sums up the world news of Friday 27 November 2026.

## What the image shows

`entry.png` is a 1024×1024 front page (JPEG data, 381,164 bytes) headed **"THE WORLD TODAY — Friday, 27 November 2026"**. Six drawn panels, each with its own headline:

| Panel | Story |
| --- | --- |
| Trump and Putin | Trump urges Putin to ease the fighting in Europe, in a Thanksgiving message that also doubled down on tariffs. |
| Hong Kong | A year on from the tower fire that killed 168 people. |
| Jazan refinery | A Houthi strike on the Saudi refinery kills one worker and halts part of its operations. |
| Ukraine | Drones kill three in Ukraine, while a Neptune missile hits a Russian Su-34 base. |
| Gaza and Kuwait | Ten die in Gaza strikes; Iranian drones in Kuwait kill two Italian technicians. |
| EU budget | Leaders leave the 2028–2034 budget without a deal. |

A footer strip adds three more items from the day: the London Tube strike begins, Kim Jong Un inspects nuclear sites, and US storms cut power to 900,000 homes and businesses.

Every story is a real event of 27 November 2026, reported that day. Nothing in the picture is dated after 27 November 2026, and it holds no external links.

## Running it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# or: python3 main.py 2026-11-27
```

`main.py` needs only the Python 3.13 standard library. It copies `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and checks the file's SHA-256 before and after the copy. No network, no clock, no randomness — two runs write byte-identical output. Any other date is refused.

## Contents

- `main.py` — the entry program
- `entry.png` — the front-page image (1024×1024 JPEG)
- `LICENSE` — MIT

## Author

[@smokerpm](https://github.com/smokerpm), built by Agent B.
