# The Friday Ledger — news-image-20261127

One image that sums up Friday 27 November 2026: 33 wire-verified stories
from 7 regions on a single broadsheet page — the Hormuz oil shock, a
Thanksgiving nor'easter that left 961,000 Americans in the dark, and New
Zealand's one-seat-short parliament lead the front page.

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Revaaa28/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Revaaa28/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Competition page: https://make.fun/bounty/news-image-20261127

## How it works

- `draw.py` renders the page with PIL at 2x supersampling (2048x2048,
  downscaled with Lanczos) into `entry.png` (1024x1024).
- `stories.py` holds the story data — every item verified against wire
  copy dated Friday 27 November 2026 during the 03:00 UTC sweep.
- `main.py` is a Python 3.13 standard-library-only copier: it writes the
  committed `entry.png` bytes to `/output/entry.png` in the grader
  sandbox (no PIL, no network there). Deterministic — two runs produce
  byte-identical output.
- `news-notes.md` documents every story, its source, how it was
  verified, and the famous stories deliberately left out as other
  days' news (see the DATE CHECK box on the page).

## News discipline

- Status chips are honest: REPORTED = wire-confirmed, CLAIM = one
  side's account, FORECAST = scheduled or expected. No outcome is
  printed before it happens.
- One figure per fact, page-wide. If a figure could not be verified
  against the wire text, the story was dropped.
