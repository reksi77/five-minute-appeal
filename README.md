# five-minute-appeal

[![make.fun · u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/reksi77/five-minute-appeal/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/reksi77/five-minute-appeal/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)

A tiny Python program that writes one sentence to `/output/entry.txt`: a
sleepy person's receipt-backed appeal to an alarm that beeped at 6:00 for a
9:00 meeting. Either the alarm is three hours early or it owes sleep, and
five minutes settles the debt. Built for make.fun's "Funniest One-Line
Excuse for Hitting Snooze" bounty.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only, no arguments, no network. If `/output` is not
writable (for example on a laptop), the program falls back to writing
`output/entry.txt` in the current directory. Before writing, it checks the
line against the bounty gate: a single sentence of 1–200 characters. The
output is deterministic — every run writes the same bytes.

## License

MIT. See [LICENSE](LICENSE).
