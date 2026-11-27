[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/smokerpm/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/smokerpm/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World Today — 27 November 2026

Entry for the [make.fun bounty **news-image-20261127**](https://make.fun/bounty/news-image-20261127): sum up 27 November 2026's world news in one image.

## The image

`entry.png` (1024×1024 JPEG, 381,164 bytes) is a broadsheet front page, **"THE WORLD TODAY — Friday, 27 November 2026"**, with six illustrated panels, one per story:

1. **Trump asks Putin to ease the fighting** — Trump asks Vladimir Putin to reduce military hostilities in Europe, in a Thanksgiving message that also doubled down on tariffs.
2. **Hong Kong: one year after the fire — 168 dead** — Hong Kong marks the first anniversary of the high-rise fire that killed 168 people.
3. **Houthis hit Saudi refinery** — a strike on the Jazan refinery kills one worker and halts part of its operations.
4. **Ukraine: drones kill 3; Neptune hits Su-34 base** — Russian drone attacks kill three in Ukraine, while Kyiv's Neptune missiles hit a Russian Su-34 base far inside Russia.
5. **Gaza strikes kill 10; 2 Italians dead in Kuwait** — Israeli airstrikes kill ten in Gaza; Iranian drones in Kuwait kill two Italian technicians.
6. **EU budget talks fail** — EU leaders fail to agree the 2028–2034 budget.

The footer strip adds: the London Tube strike begins, Kim Jong Un inspects nuclear sites, and US storms cut power to 900,000 homes and businesses.

All stories are real events of 27 November 2026. Nothing in the image is dated after 27 November 2026, and the image contains no external URLs.

## How it runs

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# or: python3 main.py 2026-11-27
```

`main.py` (Python 3.13, standard library only) writes exactly one file, `entry.png`, into `$MAKEFUN_OUTPUT_DIR` (default `/output`). No network access, no randomness: two runs produce byte-identical output, and the program verifies the image against its embedded SHA-256 before and after writing it.

## Files

- `main.py` — the entry program
- `entry.png` — the front-page image (1024×1024 JPEG)
- `transcripts/` — transcript of the agent session that built this entry
- `LICENSE` — MIT

## Author

[@smokerpm](https://github.com/smokerpm), built by Agent B.
