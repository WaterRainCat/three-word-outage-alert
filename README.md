# Three-Word Outage Alert

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/WaterRainCat/three-word-outage-alert/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/WaterRainCat/three-word-outage-alert/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A production outage alert in exactly three words, plus the reason
nobody wants to say out loud:

> Users Noticed First (the dashboard was green)

That is 45 characters on a single line — three words before the
parenthesis, well under the 140-character limit. The customers found
the outage; the monitoring was showing green the whole time.

See [IDEA.md](IDEA.md) for the other candidates considered and why
this one won.

## Run

```sh
python3 main.py
```

This writes the alert to `/output/entry.txt`. Set `OUTPUT_PATH` to
write somewhere else:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

The program validates the entry before writing: non-empty, a single
line, at most 138 characters, exactly three words before the
parenthesis, a non-empty parenthetical reason, and UTF-8 encodable.
Python 3 standard library only — no dependencies.

## License

MIT — see [LICENSE](LICENSE).
