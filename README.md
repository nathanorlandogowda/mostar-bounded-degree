# An upper bound for the Mostar index, and the conjecture of Henning, Pardey, Rautenbach and Werner

**Proves the missing upper bound in the conjecture of M. A. Henning, J. Pardey, D. Rautenbach, F. Werner, *Mostar index and
bounded maximum degree*, Discrete Optimization (2024), doi:10.1016/j.disopt.2024.100861 (arXiv:2306.09089):** for a connected graph
with n vertices and m edges,

  Mo(G) ≤ n·m − min_x σ(x)   (σ(x) = sum of distances from x),

hence for every graph of order n and maximum degree at most Δ (Δ ≥ 3), Mo(G) ≤ (Δ/2)·n² − (1 − o(1))·n·log_{Δ−1} n, for every n.
Together with their Theorem 1 (regular graphs of arbitrarily large order with Mo ≥ (Δ/2)n² − O(n log n)) the maximum is
(Δ/2)n² − Θ(n log n) at the orders their construction covers.

Author: Nathan Orlando Gowda (Universitas Padjadjaran). Paper: [paper/paper.pdf](paper/paper.pdf) (draft of 12 Dec 2026, not yet submitted).

| Statement | Status |
|---|---|
| Mo(G) ≤ nm − min σ for every connected G | **PROVEN** by hand (full proof in the paper, Section 2); every intermediate inequality tested on 15,000 random graphs (`code/check2.py`); the final inequality on ≈1.9·10⁶ graphs (`code/check.py`, 0 violations) |
| Algebraic core of the proof (pointwise inequality δ ≥ τ + τD/n and its sum) | **Lean 4 kernel check** (`lean/Mostar.lean`, axioms propext, Classical.choice, Quot.sound only; includes a failing control). The graph facts (BFS tree, subtree sizes, telescoping) are not formalised |
| Bounded degree corollary, all n, incl. disconnected graphs | **PROVEN** (paper, Section 3) |
| Θ(n log n) for infinitely many n | PROVEN from the above plus Theorem 1 of Henning et al. |
| Lower bound (Δ/2)n² − O(n log n) for **every** n | **OPEN** here (their construction only gives orders n_H) |
| Mo(G) ≤ nm − 2·min σ (equality for trees), would give constant 2 | **CONJECTURED**: true for all 273,192 connected graphs with ≤ 9 vertices (n = 8, 9 by `code/ex.py`, `data/ex.log`; n ≤ 7 by `code/check.py`, `data/check.log`), 60,000 random trials (`code/check3.py`), hill-climbing n ≤ 24 (`code/adv.py`); no proof |
| Their graphs G_H have (nm − Mo)/σ_min ≈ 8.7, 16.5, 27 for Δ = 3, 4, 5, so the sharp constant is unknown | COMPUTED (`code/gh.py`, `data/gh.log`) |

Run every script from inside `code/` (`python -I -X utf8 check2.py`; `ex.py` reads graph6 on stdin, e.g. `geng -c -q 9 | python ex.py`).
Logs are in `data/`.

Licence: code MIT; text and data CC BY 4.0. Computations and drafting were assisted by an AI system; all results were checked as
described above.
