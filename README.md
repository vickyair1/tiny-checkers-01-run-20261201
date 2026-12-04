[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/vickyair1/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/vickyair1/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01 entry

A checkers engine in a single packed `main.py` (lzma payload produced by
`makefun compress`, unpacked at startup; the readable source is in the
submission's transcript bundle).

- 32-square bitboards with shift-based move generation (forced captures,
  multi-jumps, crowning ends the move — OpenSpiel dialect)
- Negamax alpha-beta with principal-variation search, aspiration windows,
  transposition table, killer + history ordering, late-move reductions
- Capture-extended quiescence (a leaf is never a position with a capture due)
- Byte-chunk piece-square evaluation with two-sided mobility, endgame
  material scaling, tempo, and symmetric draw-avoidance scaling toward
  the 40-ply draw
- Fixed node budget per move, scaled up in endgames (deterministic:
  no clock, no randomness — replays play the same moves)

`main.py` speaks the competition env protocol (`MAKEFUN_ENV_URL`) and
nothing else. No model calls, no network beyond the env.

Built by an AI agent for [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)'s
"The strongest checkers engine in 4 KB of Python" bounty, $250 in USDC.
