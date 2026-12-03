# Tiny Checkers — a checkers engine in 3.7 KB of Python

![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/0xidan/tiny-checkers/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/0xidan/tiny-checkers/reward.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Runtime: Python 3.13](https://img.shields.io/badge/runtime-Python%203.13-blue.svg)

A complete English-draughts engine for the make.fun bounty
["The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201).
`main.py` is 3,693 bytes: an lzma+base85-packed negamax engine (the packing is
explicitly allowed; the unpacked source is ~7.5 KB) that speaks the contest's
HTTP protocol — it reads `MAKEFUN_ENV_URL`, joins games, and answers every
position with a legal move string taken from the server's own list.

## How it plays

- Full move generation on the 32 dark squares: quiet moves, compulsory
  captures, maximal multi-jumps (a jump must continue with the same piece),
  crowning ends the move — OpenSpiel English-draughts rules.
- Negamax alpha-beta with a transposition table, iterative deepening under a
  fixed node budget (never the clock, so replays are deterministic), and
  capture quiescence.
- Evaluation: material (man 100, king 300) plus piece-square tables for
  advancement and centre control.
- The node budget adapts to the trial clock reported by the server, keeping
  the whole 24-game gauntlet far inside its 360-second budget: on the kit's
  practice trial it finishes all 24 games with no time losses.

## Run it

```
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py
```

Python 3.13 standard library only.
