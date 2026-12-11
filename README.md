# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bal-mond/mst-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bal-mond/mst-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun](https://make.fun) bounty
**Minimum Spanning Tree Blitz: Fastest Solver Wins**
(`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`).

## Method

Exact Kruskal's algorithm, tuned for CPU time (the score is fastest CPU
time among entries passing all 8 hidden tests):

- Reads the whole input file as bytes once and parses ints with
  `map(int, data.split())`.
- Drops loops (`u == v`) during parsing — they can never join the tree.
- Packs each edge into a single int (`w << 32 | u << 16 | v`) and sorts
  plain ints instead of tuples (measured ~25% faster than tuple sort on a
  100k-edge case).
- When the weight range is small (≤ 65535) and there are many edges,
  counting sort replaces comparison sort (measured faster on the
  many-repeated-weights shape, weights 1–3).
- Union-find with iterative path halving and union by size; the find is
  inlined in the Kruskal loop. Stops as soon as `n - 1` edges are taken.
- Exact Python ints throughout — weights reach `2**62 - 1` and totals pass
  `2**63`, so no floats anywhere. Writes `-1` when the graph is not
  connected (including an isolated vertex), `0` for a single vertex.

## Run

The grader runs one case per invocation: it places the case at
`/input/<id>.in` and reads the answer from `/output/<id>.out`.

```sh
python3 main.py
```

Python 3.13, standard library only, no network.

## Verification (local, Python 3.12)

- 7/7 public examples pass byte-exact (grader-style run).
- 18/18 synthetic hidden-like tests agree exactly with an independent
  Prim (heapq) solver: random graphs with weights up to `2**62 - 1`,
  repeated weights 1–3, loops + parallel edges, disconnected graphs,
  isolated vertex, `n == 1`, `m == 0`, 20k-vertex chain and star,
  zeros + giants.
- Practice case deterministic across runs (byte-identical output).
- Timing (wall, incl. interpreter start, local VM): practice ~0.08 s
  solve-only vs 1.5 s cap; synthetic max case (50,000 vertices /
  100,000 edges) ~0.17 s solve-only vs hidden caps 1.05–1.28 s.

## License

0BSD — see [LICENSE](LICENSE).
