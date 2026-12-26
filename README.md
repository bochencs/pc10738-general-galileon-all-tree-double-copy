# PC-10738 (Partial Result): All-Tree Substitution Double Copy for the General Four-Dimensional Galileon

**Author:** Bo Chen (University of Hong Kong)

## Scope and Credit to Prior Work

- **Prior work (`arXiv:2609.36604`):** J. Mangan, A. Martinez, and J. Thomas (*Color Relations and Off-Shell Double-Copy for Towers of Theories*, `arXiv:2609.36604`, 29 September 2026), Section 4.2 (Eqs. (34), (46), (53), and (54)), already give an all-multiplicity off-shell double copy with Levi-Civita vertices that at $D = 4$ yields the quintic Galileon together with its kinetic term. The quintic-only case is credited to that work.
- **What is new here:**
  1. **Simultaneous cubic, quartic, and quintic couplings (Sections 1–5):** A single local massless scalar single-copy action $\Phi(x,y)$ and derivative-free two-color bi-scalar theory $\Phi(x,y,z)$ with contact vertices of valences 3, 4, and 5 supporting arbitrary independent real couplings $(g_2, g_3, g_4)$, bilinear on-shell amplitude reconstruction $M = a_L^T G a_R$ ($mGm = m$), and exact off-shell equality with every general Galileon tree via Cauchy–Binet.
  2. **Separately Lorentz-invariant & discrete-color variant (Appendix A):** Using complementary Gram minors diagonalized via $B_{a,\pm} = (B_a \pm B_{\pi a})/\sqrt{2}$ (and optionally discrete integer colors $q \in \mathbb{Z}^4$ on a flat four-torus), the two identical single copies remain separately Lorentz invariant at fixed color labels.
- **Substitution property and narrowed claim:** In both the Jacobian-bracket construction and the diagonalized complementary-minor basis of Appendix A, the target amplitude equals the single-copy amplitude evaluated at equal color and momentum, $M(p) = A(p; p)$, so color–kinematics duality follows directly by polynomial substitution $q_j = p_j$. Because a substitution relabeling of this form can be arranged for polynomial scalar vertices more generally, we present this explicitly as a **partial result** rather than a complete resolution of PC-10738. Helset's geometric double-copy conjecture (`arXiv:2406.10955`) and standard trivalent adjoint BCJ representations remain separate.

## Repository Contents

- `paper.pdf` / `paper/main.pdf` / `paper.tex` — Compiled manuscript and LaTeX source.
- `PROOF.md` — Full proof including Appendix A in Markdown.
- `check.py` — Pure standard-library Python finite-field verification of the fundamental identities (275 tests), singular 4-point two-color kernel reconstruction (128 colors, rank 69), and all-tree factorization residues at 7, 8, and 9 legs (2,730 / 38,745 / 649,705 trees).
- `check_lorentz.py` — Pure standard-library Python exact rational verification of the separately Lorentz-invariant complementary-minor vertices (valences 3–5, all permutations, independent rational boosts) and 4-point bilinear reconstruction.
- `check_output.txt` — Recorded outputs of both verification scripts.
- `AI_TRAJECTORY.md` & `trace/session_trace.jsonl` — Sanitized AI-assisted derivation and independent-review trajectory (32 events).
- `CITATION.cff` & `SHA256SUMS` — Citation metadata and file checksums.

## References

- J. Mangan, A. Martinez, and J. Thomas, *Color Relations and Off-Shell Double-Copy for Towers of Theories*, `arXiv:2609.36604` (29 September 2026) — Section 4.2, Eqs. (34), (46), (53), and (54).
- A. Helset, *A Double Copy of Geometry*, `arXiv:2406.10955` (16 June 2024).
- T. Brauner, Y. Li, D. Roest, and T. Wang, *Geometric duality between effective field theories I: scattering amplitudes*, `arXiv:2505.15199` (21 May 2025).
- Q. Cao, Z. Han, and F. Zhu, *NLSM amplitudes from a quartic two-derivative theory*, `arXiv:2607.27345` (29 July 2026).
