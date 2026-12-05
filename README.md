# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/hwanto/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/hwanto/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A make.fun entry by [hwanto](https://github.com/hwanto): one program that writes a newspaper front page summing up Saturday 5 December 2026 to `/output/entry.png`.

## The image

`entry.png` (1024×1024) shows five stories from 5 December 2026:

1. **Papua riots kill 64** — at least 64 killed in three days of riots tied to Papua's independence anniversary; 39 dead in Wamena, 11,000 displaced.
2. **Bolton jailed six months** — the former US national security adviser is sentenced for keeping classified notes; $2.25M fine, pension lost.
3. **Reko Diq hostages seized** — gunmen storm Barrick's copper-gold mine camp in Balochistan; foreigners among the hostages, rescue under way.
4. **Fujian tunnel fire kills 26** — a truck catches fire in the Jikeng tunnel late Friday; smoke traps vehicles.
5. **Abu Dhabi talks end, no deal** — US-Russia-Ukraine talks wrap up with no breakthrough; envoys head to Moscow and Dublin.

## How it runs

`main.py` uses only the Python standard library. It copies `entry.png` from the repository into `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`), sets the file readable by anyone, and checks the picture against the entry gate (PNG, 1024×1024, at most 1 MiB).

Run it locally with:

    python3 main.py

## Bounty

[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205) — $100 shared by the 50 best entries ($20 / $12 / $6 / $2 / $1.20), judged pairwise by an AI judge that can see images.
