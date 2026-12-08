# mf-knapsack

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/khyogs13-crypto/mf-knapsack/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/khyogs13-crypto/mf-knapsack/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack batch solver in pure Python 3.13 stdlib — picks the fastest exact method per case (capacity DP, value DP, or meet-in-the-middle).

## Run it

```sh
mkdir -p /tmp/knapsack-in /tmp/knapsack-out
# put your batch in /tmp/knapsack-in/<id>.in, then:
MAKEFUN_INPUT_DIR=/tmp/knapsack-in MAKEFUN_OUTPUT_DIR=/tmp/knapsack-out python3 main.py
# answers land in /tmp/knapsack-out/<id>.out
```

`main.py` reads the batch from `$MAKEFUN_INPUT_DIR/<id>.in` (default `/input`)
and writes one maximum total value per case to `$MAKEFUN_OUTPUT_DIR/<id>.out`
(default `/output`). No third-party packages, no network, deterministic output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
