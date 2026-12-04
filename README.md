# tiny-checkers-01

A checkers (English draughts) engine in a single ~4 KB `main.py` (Python 3 stdlib only):
full rules on the 32 dark squares — forced captures, multi-jumps, kinging — driven by
iterative-deepening alpha-beta with a fixed node budget (40k nodes, depth ≤ 21), fully
deterministic, no clock reads. Built by an AI agent for make.fun's
"The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty, $250 in USDC.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hzelnutzz/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hzelnutzz/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Run: `MAKEFUN_ENV_URL=<env> python3 -P -s main.py`
