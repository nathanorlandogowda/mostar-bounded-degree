# The maximum Mostar index of graphs of bounded degree: proof of the conjecture of Henning, Pardey, Rautenbach and Werner

**Proves the conjecture of M. A. Henning, J. Pardey, D. Rautenbach, F. Werner, *Mostar index and bounded maximum degree*, Discrete Optimization (2024),
doi:10.1016/j.disopt.2024.100861 (arXiv:2306.09089), for every order n.** For fixed Δ ≥ 3 the maximum Mostar index of a graph of order n and
maximum degree at most Δ is (Δ/2)·n² − Θ(n log n).

* Upper bound (v1.0): Mo(G) ≤ n·m − min_x σ(x) for every connected G (σ(x) = sum of distances from x), hence Mo(G) ≤ (Δ/2)n² − (1 − o(1))·n·log_{Δ−1} n.
* Lower bound for **every** n ≥ 2Δ (v2.0): a connected bipartite graph of order n, maximum degree ≤ Δ, with Mo(G) ≥ (Δ/2)n² − C_Δ·n·log n.
  Pieces are complete (Δ−1)-ary trees whose leaves are grouped in blocks of Δ joined to Δ−1 extra vertices; pieces of geometrically decreasing sizes
  hang off a path, which reaches every order. The proof (Section 4 of the paper) needs only tree-level counting.

Author: Nathan Orlando Gowda (Universitas Padjadjaran). Paper: [paper/paper.pdf](paper/paper.pdf) (draft of 12 Dec 2026, not yet submitted to a journal).

| Statement | Status |
|---|---|
| Mo(G) ≤ nm − min σ for every connected G; bounded-degree corollary for all n | **PROVEN** by hand (paper, Sections 2-3); intermediate inequalities tested on 15,000 random graphs (`code/check2.py`), final one on ≈1.9·10⁶ graphs (`code/check.py`) |
| Algebraic core of that proof | **Lean 4 kernel check** (`lean/Mostar.lean`); the graph facts are not formalised |
| Lower bound (Δ/2)n² − O(n log n) for **every** n ≥ 2Δ (Theorem 3 in the paper) | **PROVEN** by hand (paper, Section 4). The graph lemmas are *not* formalised in Lean; `lean/Lower.lean` checks only the arithmetic steps (the exceptional case b = 2, m = 1, geometric sums, the greedy recursion) |
| Exact Mo of the construction for every n, Δ = 3, 4, 5, 2Δ ≤ n ≤ 1500 | **COMPUTED** twice, independently: `code/lower/check_all.py` (via Mo = Σ\|σ(u) − σ(v)\|) and `code/lower/mo_def.cpp` (the definition). 0 disagreements. Largest (Δn²/2 − Mo)/(n log₂ n): 7.31, 10.43, 16.17 (`data/lower/check_all_*.log`) |
| Lemmas of the proof (one-jump geodesics, tree-edge counts, cap edges, bound on Φ) | **COMPUTED** exhaustively on the pieces, Δ = 3..7, up to 2185 vertices (`code/lower/check_lemmas.py`, `data/lower/check_lemmas.log`) |
| Mo(G) ≤ nm − 2·min σ (equality for trees) | **CONJECTURED**: true for all 273,192 connected graphs with ≤ 9 vertices (`code/ex.py`, `data/ex.log`), 60,000 random trials, hill-climbing n ≤ 24; no proof |
| Their graphs G_H have (nm − Mo)/σ_min ≈ 8.7, 16.5, 27 for Δ = 3, 4, 5, so the sharp constant is unknown | COMPUTED (`code/gh.py`, `data/gh.log`) |

Run the v1.0 scripts from inside `code/` (`python -I -X utf8 check2.py`). For the lower bound: `cd code/lower; g++ -O3 -o mo_def.exe mo_def.cpp; python -I -X utf8 check_all.py 3 1500` (needs numpy, numba), `python -I -X utf8 check_lemmas.py`.

Licence: code MIT; text and data CC BY 4.0. Computations, proofs and drafting were assisted by an AI system (Claude); all results were checked as described above.
