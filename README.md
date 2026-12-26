# PC-10738: An All-Tree Generalized Double Copy of the General Four-Dimensional Galileon

**Author:** Bo Chen (University of Hong Kong)

Complete all-tree generalized double-copy construction for the general four-dimensional Galileon (cubic, quartic, and quintic couplings $g_2, g_3, g_4$ independent and arbitrary), resolving OpenPhysics Commons problem **PC-10738**.

## Main Result

1. **Main Jacobian-bracket construction (Sections 1--5):** A local single-copy massless field $\Phi(x,y)$ and a local two-color bi-scalar theory $\Phi(x,y,z)$ with contact vertices of valences 3, 4, and 5 yield polynomial color--kinematics duality across all linear and mixed color relations, an on-shell bilinear amplitude reconstruction $M = a_L^T G a_R$ ($mGm = m$), and exact off-shell equality with every general Galileon tree (including arbitrary multiple insertions of cubic and quintic vertices) via Cauchy--Binet.
2. **Separately Lorentz-invariant & discrete-color variant (Appendix A):** Using complementary Gram minors diagonalized via $B_{a,\pm} = (B_a \pm B_{\pi a})/\sqrt{2}$ (and optionally discrete integer colors $q \in \mathbb{Z}^4$ on a flat four-torus), the two identical single copies remain separately Lorentz invariant at fixed color labels.
3. **Scope note:** This resolves the generalized double-copy alternative of PC-10738; Helset's trivalent field-space curvature conjecture (`arXiv:2406.10955`) remains separate.

## Repository Contents

- `paper.pdf` / `paper/main.pdf` / `paper.tex` — Compiled manuscript and LaTeX source.
- `PROOF.md` — Full proof including Appendix A in Markdown.
- `check.py` — Pure standard-library Python finite-field verification of the fundamental identities (275 tests), singular 4-point two-color kernel reconstruction (128 colors, rank 69), and all-tree factorization residues at 7, 8, and 9 legs (2,730 / 38,745 / 649,705 trees).
- `check_lorentz.py` — Pure standard-library Python exact rational verification of the separately Lorentz-invariant complementary-minor vertices (valences 3--5, all permutations, independent rational boosts) and 4-point bilinear reconstruction.
- `check_output.txt` — Recorded outputs of both verification scripts.
- `AI_TRAJECTORY.md` & `trace/session_trace.jsonl` — Sanitized AI-assisted derivation and independent-review trajectory (32 events).
- `CITATION.cff` & `SHA256SUMS` — Citation metadata and file checksums.
