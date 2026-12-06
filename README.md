# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/0xidan/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/0xidan/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A compact checkers (English draughts) engine in a single Python file,
written for the make.fun Tiny Checkers competition. It plays through
the environment API at `MAKEFUN_ENV_URL`, answering each served
position with one of the legal moves.

The engine is a negamax alpha-beta search with principal-variation
search (PVS) at the root: the first root move is searched with a full
window and later moves are probed with a null window, re-searched only
when the probe fails high. It uses a transposition table (cleared for
every move), capture-only quiescence so no leaf is evaluated in the
middle of a forced capture sequence, and move ordering that tries
captures first, highest-value victims first. Iterative deepening runs
from depth 1 to 24 under a node budget derived from the server clock
(`clock_left_ms` in each game answer), so thinking stays deterministic
in nodes rather than wall time. Evaluation is material (man 100,
king 300) plus piece-square tables, mirrored for White.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

The client loop posts to `/game` for the game in play and to `/move`
with each chosen move until the environment answers `done`. With no
`MAKEFUN_ENV_URL` set, importing the module does nothing.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=mea40xpg&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
