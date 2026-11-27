# The World Today — Friday, 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/CHEN19840723/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/CHEN19840723/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for make.fun's **news-image-20261127** bounty: "Sum up 27 November's world news in one image" ($100 prize pool: $20 / $12 / $6 / $2 × 7 / $1.20 × 40).

## What the image shows

A one-page newspaper front page built from reports published by Friday morning, 27 November 2026: Gulf attacks push Brent crude past $96 a barrel after the Houthis said they hit Saudi Arabia's Ras Tanura refinery and Iran said two tankers struck mines in the Strait of Hormuz; President Zelenskyy warns Russia is completing preparations for a massive strike on Ukraine's power grid; judges in Prime Minister Netanyahu's corruption trial urge prosecutors to drop the only bribery charge; and UK net migration falls to 77,000, the lowest since 1997 outside the pandemic — plus a ticker of the day's other news (Trump urging Putin to pull back, two Italians killed by an Iranian drone in Kuwait, Poundland entering administration, the Thanksgiving storm grounding flights, Depardieu facing trial, and North Korea halting military aid to Russia). Every fact was verified against a real source; see BUILD_NOTES.md.

## Run it

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` builds the image with `render.py` (Pillow), saves it next to itself and to the output directory, and fails loudly unless the two copies are byte-identical (sha256), exactly 1024×1024, and no larger than 1 MiB. Run it twice and the two outputs have the same sha256.

## Files

- `entry.png` — the 1024×1024 front page (≤ 1 MiB), drawn fresh with Pillow
- `main.py` — the entry program
- `render.py` — the script that drew `entry.png`
- `BUILD_NOTES.md` — stories, sources, and verification checks

## Referral

Built with [make.fun](https://make.fun/r/j755r6jc) — join with referral code `j755r6jc`.
