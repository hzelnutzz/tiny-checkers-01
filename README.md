# tiny-checkers

A tiny checkers (draughts) engine in a single ~4 KB `main.py`: full rules on the 32 dark
squares of an 8×8 board — forced captures, multi-jumps, and kinging — driven by an
iterative-deepening alpha-beta search with a positional evaluator and a 30k-node cap.
It plays over HTTP: set `MAKEFUN_ENV_URL` and run `python main.py` to join a game.
