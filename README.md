# Minimum Spanning Tree Blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zero6557-prog/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zero6557-prog/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver
Wins" (slug `u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`).

`main.py` (Python 3.13, standard library only) reads one undirected weighted
graph from `/input/<id>.in` and writes the total weight of its minimum
spanning tree — or `-1` when the graph is not connected — to
`/output/<id>.out`.

## Algorithm

Kruskal's algorithm, tuned for CPU time (the bounty scores least CPU time
among entries that pass every hidden test):

- **Parsing:** the whole file is read as bytes and converted with a single
  C-level `map(int, data.split())`; edges are built as `(weight, u, v)`
  tuples with a C-level `zip` over strided slices, so the sort compares
  weights first with no Python-level key function.
- **Sort:** one in-place `list.sort()` over the edge tuples.
- **Union-find:** iterative path-halving finds inlined in the scan loop,
  union by size, early exit as soon as `n - 1` tree edges are taken.
- **Exact integers throughout:** weights go up to 2^62 - 1 and answers past
  2^63, so no floating point anywhere.
- The cyclic garbage collector is disabled (`gc.disable()`); the program
  creates no reference cycles, so collection can only cost time.

## Verification

- All 7 public examples pass byte-exact against the kit's reference outputs
  (practice test: ~130 ms wall including interpreter start, cap 1.5 s).
- 351 random small/medium graphs cross-checked against an independent
  Prim's implementation (plus brute-force enumeration for n <= 7): 0 failures.
- 9 near-limit synthetic cases matching the hidden-test shapes (dense,
  repeated weights, long chain, star, two disconnected shapes, loops and
  repeated edges, zeros and giants, 100k-edge random graph): all pass
  against Prim's, every case run twice with byte-identical output, wall
  114-281 ms against 1.05-1.28 s caps, peak RSS ~43 MB.
