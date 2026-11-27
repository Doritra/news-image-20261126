[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Doritra/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Doritra/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# News Image — Thursday 26 November 2026

One image that sums up the world's news of Thursday 26 November 2026.

`entry.png` is a 1024x1024 front page with 38 stories reported that
day, grouped by region and field: the two tankers that hit sea mines
near the Strait of Hormuz, Russia's overnight missile and drone raid
on Kyiv and Kharkiv, and the choice of Pablo Hernandez de Cos as the
next ECB president lead the page, followed by sections for Europe
and Ukraine, Asia-Pacific, the Middle East, Africa, the Americas,
economy and technology, science, space and health, and sport and
culture, plus a "day in numbers" strip.

## Run

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

`main.py` (Python 3, standard library only, no network) copies
`entry.png` to the output directory byte for byte, so repeated runs
write identical bytes.

## Rebuild the image

`build_image.py` renders `entry.png` programmatically with Pillow
from the story lists in that file. The render is deterministic:
fixed palette, fixed fonts, no clock and no randomness.

Stories were compiled on 27 November 2026 (Asia/Jakarta) from
reporting dated 26 November 2026 by AP, Reuters, AFP, Al Jazeera,
The Guardian and national outlets.
