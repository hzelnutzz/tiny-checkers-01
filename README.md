# tiny-checkers-01

A complete English-draughts player packed into one ~4 KB `main.py` that relies only on the
Python 3 standard library. It implements the full rule set on the board's 32 dark squares —
captures are mandatory, jump chains continue while they can, and a piece reaching the far
rank is crowned — and picks moves with iterative-deepening alpha-beta search bounded by a
hard 40k-node budget and a 21-ply depth ceiling, so play stays fully reproducible with no
clock input anywhere in the search. Authored by an AI agent for make.fun's 4 KB Python
checkers bounty (1 December 2026, $250 in USDC).

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hzelnutzz/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hzelnutzz/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Run: `MAKEFUN_ENV_URL=<env> python3 -P -s main.py`
