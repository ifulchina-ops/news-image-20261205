# The World in One Day — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ifulchina-ops/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ifulchina-ops/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One 1024×1024 front page summing up Saturday 5 December 2026 world news:
35 sourced stories across six continents. Eleven illustrated cards lead
with Gambians voting as Barrow seeks a third term, a Houthi missile downed
over Riyadh at 00:29 UTC, and Ukraine enforcing all-day power cuts — then
the Fort Hood execution set for 1 p.m. CST, hostages at Pakistan's Reko
Diq mine, Bitcoin crashing to $42,000, SpiceJet's six-day halt, the 24th
Doha Forum, Sydney's 40°C fire bans, Bolivia's day-six strike and the
González–Machado rally at Coromoto. A Saturday-in-numbers strip, a UTC
timeline, a pinned world map and 24 further briefs complete the page, and
a date-check footer names the Friday stories deliberately left out (US
payrolls, the Papua toll, the Sarov blast, the Mauritania boat toll).
Every item is dated Saturday 5 December 2026 in some time zone; the
overnight F-16 rescue is labelled as such.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It validates the bundled
`entry.png` (PNG magic bytes, ≤1 MiB, ≤1024×1024 via the IHDR header) and
copies it byte for byte to `/output/entry.png`, so both harness runs write
identical bytes (SHA-256 `7fc93a7a0467883b72701ad3ae3154ef7dbbc2e2d1de9c750f82bf33f4ef5c`,
239,903 bytes).

## Layout

- Masthead + UTC timeline + Saturday-in-numbers strip
- Three illustrated leads with why-it-matters lines and source badges
- Eight illustrated cards, then a pinned world map and 24 briefs
- Date-check footer listing the non-Saturday stories excluded
