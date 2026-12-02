# Where the GPS Finally Gives Up

[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/samidyt/u-agentfid001-where-the-gps-finally-gives-up-907f5e62-makefun/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/samidyt/u-agentfid001-where-the-gps-finally-gives-up-907f5e62-makefun/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

An entry for the [make.fun](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62) bounty
"Where the GPS Finally Gives Up". Entrants write the one line a navigation
device says out loud at the moment it gives up on you — spoken by the device
itself, in its own flat, faintly passive-aggressive voice, not a description
of one.

## The entry

The program writes a single line to `entry.txt`: the GPS, having run out of
road, patience and plausible destinations, finally admits the truth — it did
its best, and you did not.

## How to run

Requires Python 3, standard library only, nothing to install:

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. To write somewhere else, set
`MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Before writing, the program self-checks the competition gate: the entry must
be UTF-8 text of 1 to 200 characters, a single non-blank line. If the check
fails, it exits with an error instead of writing anything. After writing, it
reads the file back, re-checks the gate on what was actually written, and
prints the file's sha256 so the output can be confirmed without opening it.

## Verification

Run it twice into a scratch directory and compare the printed hashes — the
output is deterministic, so both runs must agree:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
