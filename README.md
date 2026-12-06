# The World in One Day — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ifulchina-ops/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ifulchina-ops/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One 1024×1024 front page summing up Saturday 5 December 2026 world news:
36 sourced stories across six continents. Round 3 is the outcomes
edition — the round-2 page went to press before Saturday resolved, so
this page reports results: Barrow ahead 30,384–17,359 in the first
eight IEC sheets as Gambia's count runs overnight; Nidal Hasan
executed by firing squad at Fort Hood (pronounced dead 19:17 UTC,
first US military execution since 1961); Chelsea's 3–0 rout of 10-man
Liverpool; Isack Hadjar's maiden F1 pole in Abu Dhabi (1:23.956).
The Riyadh missile interception, Ukraine's all-day power cuts, the
Reko Diq mine attack, Bitcoin's crash to $42,000, SpiceJet's halt,
Sydney's 40°C fire bans and Bolivia's day-six strike complete the
eleven illustrated cards, with a Saturday-in-numbers strip, a UTC
timeline, a pinned world map, 25 further briefs and a date-check
footer naming the non-Saturday stories deliberately left out. Every
item is dated Saturday 5 December 2026 in some time zone.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It validates the bundled
`entry.png` (PNG magic bytes, ≤1 MiB, ≤1024×1024 via the IHDR header,
IEND present) and copies it byte for byte to `/output/entry.png`, so
both harness runs write identical bytes (SHA-256
`9baa38608be26316def7274806cb4d9fb31c5931a88b0643a056e8a1e8405dd7`,
216,900 bytes). `render_r3.py` is the Pillow render script that
produced the image, kept for provenance; the grader runs only
`main.py`.

## Layout

- Masthead + UTC timeline + Saturday-in-numbers strip
- Eleven illustrated cards with why-it-matters lines and source badges
- Pinned world map (pins 1–11) and 25 briefs
- Date-check footer listing the non-Saturday stories excluded
