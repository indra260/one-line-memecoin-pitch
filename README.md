# One-Line Memecoin Pitch — MuteCoin

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/indra260/one-line-memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/indra260/one-line-memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

A made-up memecoin sold in one straight-faced sentence, for the make.fun
competition
[One-Line Memecoin Pitch](https://make.fun/c/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45).
No coin exists, is bought, sold, or promoted; the whole entry is the name
and the line.

## About

MuteCoin ($MUTE) — a fictional memecoin pitched in a single sentence for
the make.fun One-Line Memecoin Pitch bounty: hold 100 to silence the group
chat; hold 1,000 to find out what they said about you. Deterministic
Python entry that writes the pitch to /output/entry.txt.

## The pitch

> MuteCoin ($MUTE): hold 100 to silence the group chat; hold 1,000 to find out what they said about you.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` when that directory exists, otherwise to
`output/entry.txt` next to the script. It self-checks the gate before
writing (UTF-8, 1–160 characters, one sentence, single line) and reads the
file back to verify the exact bytes, with no trailing newline. The output
is fully deterministic: the same fixed line, byte for byte, on every run.

`DUEL.md` records the ten candidate pitches and why this one won the
internal duel against the judge's published rubric.

## License

MIT — see [LICENSE](LICENSE).
