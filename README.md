[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/galih90/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/galih90/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# knapsack-blitz-solver

Entry for the make.fun bounty `u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313`
(https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

An exact 0/1 knapsack solver in pure Python 3.13 (standard library only),
built for speed: it answers a batch of cases exactly, picking the cheapest
exact method per case.

## How it works

`main.py` reads the batch from `/input/<id>.in` and writes one answer per case
to `/output/<id>.out`. Per case it first drops items that can never help
(weight over capacity, value zero), then:

- **All fit** — if the usable items' total weight is at most `W`, the answer
  is their total value.
- **DP over capacities** — when `n * W` is smallest; one list comprehension
  per item (`dp[w:] = [max(old[c], old[c-w] + v) ...]`).
- **DP over values** — when `n * total_value` is smallest; `dp[v]` is the
  minimum weight achieving value `v`.
- **Meet in the middle** — when `n <= 34` and both DPs are too big; subset
  sums per half, first half pruned to its Pareto frontier, binary search.
- **Pareto-frontier merge** — exact fallback for any other case.

Everything is deterministic: same input, byte-identical output, every run.

## Verified

- All 4 public examples pass byte-identical to the kit's reference outputs.
- 307 random small cases match brute force exactly (all method paths).
- Meet in the middle cross-checked against the Pareto method on 6 cases.
- Synthetic hidden-style tests run well inside their caps on this machine
  (practice test 0.17 s wall incl. interpreter start; slowest hidden-like
  case, 3 meet-in-the-middle cases of n = 26/28/30, 0.34 s wall).

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
