# u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/mbahjito087-stack/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/mbahjito087-stack/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover, bitmask branch-and-bound: leaf rule (some optimum contains a leaf's neighbour), connected-component decomposition, greedy upper bounds, maximal-matching lower bound, memoisation on the active-vertex mask, branching on a maximum-degree vertex (take it, or take all its neighbours). Standard library only, no network. Reads `/input/<id>.in` → `/output/<id>.out`, or stdin → stdout.

Tests: public sample `3/3/2`; 300 random graphs (n≤16, densities 0.1–0.8) match brute force exactly. N=40 timing (avg of 3): p=0.1 → 0.002s, p=0.25 → 0.036s, p=0.5 → 0.052s, p=0.8 → 0.035s, complete graph → 0.036s; a mixed batch of 64 N=40 graphs → 2.46s.

## Run it

```sh
python3 main.py < sample.txt
```

<sub>Entered on [make.fun](https://make.fun/?ref=2behakk4&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
