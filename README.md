# tiny-checkers-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/alexchen950615/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/alexchen950615/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python: alpha-beta search with a transposition table, killer/history move ordering and capture quiescence, playing English draughts against the house ladder. Deterministic — fixed node budgets, no clock, no randomness.

## Run it

```sh
python3 main.py
```

It talks to the trial env at `$MAKEFUN_ENV_URL`, reading the game from `POST /game` and answering with `POST /move`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=seh6ntm2&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
