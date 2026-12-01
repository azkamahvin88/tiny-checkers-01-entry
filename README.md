# tiny-checkers-01-entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/azkamahvin88/tiny-checkers-01-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/azkamahvin88/tiny-checkers-01-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic checkers engine in 4,096 bytes of Python: negamax alpha-beta with a transposition table, iterative deepening on a fixed node budget, quiescence through forced captures, and an evaluation of material, piece-square terms, and endgame scaling. No model calls, no clock — every move comes from the position alone, so replays are byte-identical.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:3000 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d7ry1fct&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
