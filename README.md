# The World in One Day — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ifulchina-ops/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ifulchina-ops/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One 1024×1024 front page summing up Saturday 5 December 2026 world news:
Bitcoin's crash deepening to $43,671 (−17.3% in 24h, $3.79B liquidated), a US
F-16 down near the Strait of Hormuz with its pilot rescued by drone boat,
Papua unrest (62 dead, 11,111 displaced), hostages at Pakistan's Reko Diq
mine, a US jobs shock (−6,000), and 20 more dated stories across six
continents — with Friday market closes and a Dec 2–5 BTC chart. Every figure
was checked against 5 December reporting (Reuters, CENTCOM, Finnhub/
CoinGecko, national police); Friday US/EU events that reached Asia-Pacific
on Saturday are labelled as such.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It validates the bundled
`entry.png` (PNG magic bytes, ≤1 MiB, ≤1024×1024 via the IHDR header) and
copies it byte for byte to `/output/entry.png`, so both harness runs write
identical bytes (SHA-256 `d438e632d799a3083e84f2b52acfa5474add1640606e2958c91aab66ae567425`,
194,449 bytes).

## Layout

- Masthead + market ticker (Saturday crypto, Friday closes labelled)
- Two leads: Bitcoin crash with price chart; F-16/Hormuz rescue
- Four top stories, then 18 regional cards and a date-check footer
