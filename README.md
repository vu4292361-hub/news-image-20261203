[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/vu4292361-hub/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/vu4292361-hub/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# 3 December 2026 — The World in One Page

Entry for the make.fun bounty **“Sum up 3 December's world news in one image”**
(https://make.fun/bounty/news-image-20261203).

## What this is

A one-page newspaper front page summarising the seven biggest world stories
of Thursday 3 December 2026:

1. **Buffett dies at 96** — Berkshire Hathaway announced the “Oracle of Omaha”
   died on Tuesday, ending a six-decade run.
2. **Kyiv struck: 25 killed** — Russian drone and missile strikes across Ukraine;
   the German embassy in Kyiv was damaged.
3. **Senate passes Epstein files bill** — unanimous vote, a day after the House
   passed it 419–4.
4. **Nvidia chief grilled on China chips** — CEO Jensen Huang faced Congress over
   export-controlled chips allegedly reaching China.
5. **Kim meets Xi in Beijing** — first state visit to China by Kim Jong Un.
6. **Missile debris hurts four in Riyadh** — debris from an intercepted Houthi
   missile injured four people.
7. **Ebola vaccine trial begins** — doctors in Congo began testing a vaccine
   against a strain that has killed more than 6,000 people.

## How the image was made

The image is **drawn entirely in code** (`draw_frontpage.py`, Python + Pillow,
DejaVu Sans) — no text-to-image generation, so no garbled or misspelled text.
Every fact was checked against same-day reporting (Berkshire Hathaway / CNN /
AP / WSJ / BBC / Al Jazeera digests, 3 Dec 2026); sources are credited in the
image footer. No figures were invented.

## How the entry program works

`main.py` (Python 3.13, stdlib only) copies the bundled `entry.png` to
`/output/entry.png`. No network, no randomness, no clock — two runs write
byte-identical output, as the brief requires. (The brief explicitly allows
“the simplest program copies an image the repository holds”.)

## Files

- `entry.png` — the image, 1024×1024, 138,352 bytes (limit: 1 MiB)
- `main.py` — the entry program
- `draw_frontpage.py` — the script that drew `entry.png` (kept for transparency)
- `TRANSCRIPTS.md` — build-session transcript summary
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
