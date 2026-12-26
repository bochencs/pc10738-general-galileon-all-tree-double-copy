# PC-010738. Partial Result: All-Tree Generalized Double Copy for the General 4D Galileon via Substitution

## Result and scope

**Relation to prior work and scope.** J. Mangan, A. Martinez, and J. Thomas (*Color Relations and Off-Shell Double-Copy for Towers of Theories*, `arXiv:2609.36604`, 29 September 2026), Section 4.2 (Eqs. (34), (46), (53), and (54)), already give an all-multiplicity off-shell double copy with Levi-Civita vertices that at $D = 4$ yields the quintic Galileon together with its kinetic term. Accordingly, the quintic-only case is credited to `arXiv:2609.36604`. What is added here is: (i) the simultaneous inclusion of arbitrary independent real cubic and quartic couplings alongside the quintic coupling ($g_2, g_3, g_4$) in a single local metric-algebra single-copy action and derivative-free two-color theory with bilinear on-shell amplitude reconstruction $M = a_L^T G a_R$, and (ii) the separately Lorentz-invariant complementary-minor variant and discrete integer-color $\mathbb{Z}^4$ torus variant in Appendix A, where spacetime Lorentz transformations act trivially on every color label.

**Elementary substitution mechanism ($M(p) = A(p; p)$).** In the Jacobian-bracket construction below (and in the diagonalized complementary-minor basis of Appendix A), the target Galileon amplitude $M(p)$ equals the single-copy amplitude $A(p; q)$ evaluated at $q = p$, and color–kinematics duality follows directly by polynomial substitution $q_j = p_j$. Because a substitution construction of this form can be arranged for polynomial scalar vertices more generally, we present this explicitly as a **partial result** rather than a complete resolution of PC-10738.

Use a metric algebra of functions with binary, ternary and quaternary
Jacobian brackets. There is one independent conserved color label per
external leg, subject only to total color conservation. A real massless
field valued in this algebra supplies the single copy. Its spacetime
interaction vertices have respectively two, three and four derivatives.
Replacing every color bracket by its kinematic counterpart gives the
cubic, quartic and quintic Galileon with arbitrary real coefficients.

The graphs have genuine contact vertices of
valences three through five. Their decorations and sewing rules are fixed
once for all multiplicities. The two copies can both be supplied as
on-shell color-dressed amplitudes. Section 4 gives a bilinear formula
using a local two-color theory. Section 5 proves equality even for
off-shell trees, so the construction includes every multiple insertion
of the odd vertices.

The choice of algebra matters. It is infinite dimensional. With all
three interactions present, spacetime Lorentz transformations act also
on the continuous color labels of the single copy (resolved in the separately Lorentz-invariant variant of Appendix A). With just the quintic
interaction, independent proper Lorentz transformations of spacetime
are a symmetry even at fixed colors. The target always has ordinary
Lorentz invariance and one real scalar. This construction makes no
claim about the geometric double-copy conjecture of Helset,
`arXiv:2406.10955`, or about a trivalent adjoint BCJ representation.

## 1. One algebra on two independent sets of labels

Use an orthonormal basis with metric
\(\eta=\operatorname{diag}(1,-1,-1,-1)\).
For each ordered subset \(A=(\mu_1<\dots<\mu_r)\) of the four axes,
\(r=2,3,4\), set
\[
 b_A(k_1,\ldots,k_r)=
       \det[(k_j)_{\mu_i}]_{i,j=1}^r,\qquad
 e_A=\prod_{\mu\in A}\eta^{\mu\mu}.
\]
The color space consists of functions of an auxiliary real four-vector
\(y\), with pairing \(\int d^4y\, fg\). Use Schwartz test functions
and Fourier modes in the distributional sense. Factors of \(2\pi\)
in Fourier delta functions are understood. Define
\[
 [f_1,\ldots,f_r]_A=\det[\partial_{y^{\mu_i}} f_j]_{i,j=1}^r.
\]
On plane waves \(E_q=\exp(iq\cdot y)\) in dual coordinates this is
\(i^r b_A(q_1,\ldots,q_r) E_{\sum q_i}\).
We strip \(i^r\) when specifying the real polynomial structure constants.
The lowered tensor has the additional delta function of the sum of
all \(r+1\) labels. In particular, on that hyperplane the function
\(b_A(q_1,\ldots,q_r)\) is alternating in **all** \(r+1\) slots.
Interchanging the omitted slot with a displayed one negates the
determinant by multilinearity.

For each fixed \(A\) the bracket is a derivation in each entry and obeys
the fundamental identity
\[
  D[f_1,\ldots,f_r]_A=\sum_i[f_1,\ldots,Df_i,\ldots,f_r]_A,
  \qquad Df=[h_1,\ldots,h_{r-1},f]_A .
\]
Indeed \(D\) is a vector field tangent to the \(A\)-planes. Its divergence
within them vanishes by antisymmetry and commutation of derivatives.
It therefore preserves the coordinate volume tensor on each plane.
Applying this to the determinant proves the identity, including ordinary
Jacobi for \(r=2\). Integration by parts also gives invariance of the pairing.

For different decorations, including different arities, use their
actual compositions on this **same** function space. Explicitly, the
product of two lowered brackets sharing a contracted leg is evaluated by
sending the sum of labels from the first bracket into the second, up
to the sign fixed by the slot order. Iterating gives a polynomial rule
deciding all mixed identities at every finite multiplicity. We impose
no extra assumption that arbitrary different brackets act as derivations
of each other. Section 3 proves duality for *all* relations among the
resulting color tensors, including any mixed ones.

## 2. Local single and two-color actions

For a matrix \(Z\) write
\[
  E_r(Z)=\sum_{|A|=r}\det Z_{A,A},\qquad
  Z^\mu{}_{\nu}(u,v;\Phi)=
    \eta^{\mu\alpha}\partial_{u^\alpha}\partial_{v^\nu}\Phi.
\]
Here \(u,v\) can be spacetime \(x\) or any of two auxiliary color coordinates
\(y,z\). Define the local interactions
\[
 \mathcal L_{\mathrm{int}}(u,v;\Phi)=
  \sum_{r=2}^4 \frac{(-1)^r g_r}{r+1}\,
               \Phi E_r\big(Z(u,v;\Phi)\big).
 \tag{1}
\]
Use \(\tfrac12\partial_x\Phi\cdot\partial_x\Phi\) for the free term.
Integrate over spacetime and all color coordinates present.

* The single copy uses \(\Phi(x,y)\) and \((u,v)=(x,y)\).
* The two-color theory uses \(\Phi(x,y,z)\) and \((u,v)=(y,z)\).
  It has no spacetime derivatives in its vertices.

Both actions are real. The free operator propagates only in \(x\).
The color labels are independent continuous species labels with
the ordinary massless pole for each species. Simultaneous Lorentz
transformations of \(u,v\) conjugate \(Z\) and preserve (1). When only
\(r=4\) occurs, the determinant is invariant even under separate proper
Lorentz transformations. All formulas below strip the single overall
conservation delta function for each coordinate space **before** any
color replacement.

For momenta \(k_i,l_i\) conjugate to \(u,v\), respectively, the
\((r+1)\)-leg interaction rule, omitting the common factor \(i\), is
\[
 V_r(k,l)=g_r\sum_{|A|=r} e_A b_A(k_1,\ldots,k_r)b_A(l_1,\ldots,l_r).
 \tag{2}
\]
To check the normalization, give each wave a separate coefficient
\(t_j\). For the first \(r\) waves in a principal minor, the matrix is
the product of the restricted \(-\eta k\) column matrix, the diagonal
matrix of \(t_j\) times the waves, and the transpose of the restricted
\(l\) column matrix. Taking its determinant extracts the multilinear
coefficient with precisely the factor \((-1)^re_A\). Each choice of
the undifferentiated wave gives the same result by the two alternating
tensors. This cancels the denominator \(r+1\) in (1). No leg needs
to be null in this computation.

## 3. Dual representations and replacement

Take all connected trees with labeled external legs and vertices of
valence \(r+1\) as above. Decorate every vertex independently by a
set \(A\) of size \(r\). Fix any slot order at each vertex. Write
\(i\) for a decorated tree and set
\[
  d_i=\prod_{a\ \mathrm{internal}}(-P_a^2),\qquad
  w_i=\prod_{v}g_{r_v}e_{A_v}.
\]
Here \(P_a\) is the momentum sum on one side of the cut.
The minus signs follow from stripping the overall \(i\) from a tree with
vertices \(iV\) and propagators \(i/P^2\).
Let \(C_i(q)\) be the product of \(b_{A_v}\) with incoming color labels
at each vertex, omitting the last slot. A tree has unique internal
colors fixed by conservation, in exactly the same way as internal
momenta. Let \(N_i(p)\) be the product with physical momenta in those
same slots. These are independent factors. For a second set of colors
\(q'\), the two-color and single-copy amplitudes are
\[
 m(q,q')=\sum_i\frac{w_i}{d_i} C_i(q) C_i(q'),\qquad
 A(p;q)=\sum_i\frac{w_i}{d_i} C_i(q)N_i(p).
 \tag{3}
\]
Neither the weight nor the denominator depends on either set of colors.
There are no internal color integrals left after stripping the deltas.
Orientation choices cancel pairwise.

**Duality.** At fixed generic momenta, suppose
\(\sum_i u_i C_i(q)=0\) for all external colors with sum zero.
This is a polynomial identity on a linear subspace. Substituting
\(q_j=p_j\) proves \(\sum_i u_i N_i(p)=0\), including for complex momenta
by polynomial continuation. The coefficients may depend on momenta.
This proves duality under every linear color relation, without having
to assume a generating list of identities. The same substitution
respects composition because it respects all cut sums. For instance,
it sends two binary color brackets related by Jacobi to the
corresponding kinematic relation before any propagators are inserted.
The variables can be compared in fixed units for their two spaces.

The copy rule and its result are
\[
             M(p)=\sum_i\frac{w_i}{d_i} N_i(p)N_i(p)=A(p;p).              \tag{4}
\]
Explicitly, $M(p)$ is the single-copy amplitude $A(p; q)$ evaluated at $q = p$, so both color–kinematics duality and the replacement rule follow directly by polynomial substitution $q_j = p_j$ (a structural feature shared by polynomial-substitution constructions for general scalar vertices). Thus the two kinematic factors use the metric \(e_A\) of the exterior
power at each vertex and a common vertex coupling. A shift
\(N_i\mapsto N_i+\Delta_i\) leaving the single-copy amplitude unchanged
for all colors pairs to zero against the other dual copy, by applying
duality with \(u_i=w_i\Delta_i/d_i\). Both representations may change
if they remain dual. In particular, the result is invariant under
changes of representatives in the stated graph algebra.

## 4. Bilinear reconstruction from on-shell amplitudes

For fixed multiplicity let \(f_1,\ldots,f_b\) be a basis of the span of
the color polynomials, after eliminating the last external color by
conservation. This is a finite space computed by expanding determinants
and performing linear elimination. Write
\[
 m(q,q')=f(q)^T m f(q'),\qquad A(p;q)=f(q)^T a .
\]
The entries of the matrix \(m\) here come from the local two-color
theory alone. They use only the tree denominators and constant weights
and color coefficients. If desired the arrays can be recovered from
amplitudes at finitely many colors. For example the total degree of
every color tree is \(\sum_v r_v=n-2+|V|\le 2n-4\) for \(n\) external
legs, so a rectangular interpolation grid with \(2n-3\) distinct
values per independent color component suffices.

Equation (3) gives \(a=m f(p)\), and (4) gives \(M=f(p)^T m f(p)\).
Consequently two single-copy coefficient vectors and a kernel entirely
from the two-color theory suffice,
\[
                     M=a_L^T G a_R,\qquad mGm=m.                   \tag{5}
\]
Use the same single-copy theory on both sides. The transpose is
bilinear. The matrix \(m\) is symmetric and can be singular.
A generalized inverse exists over the rational function field by
ordinary row and column elimination, inverting only the nonzero block.
Equation (5) is independent of that choice. The graph formula continues
it through any spurious singularity introduced by elimination. Thus
the replacement is a double copy of amplitudes as well as a vertex rule.

## 5. Equality and all channels

For a fixed tree in (4) the sums over vertex decorations separate.
Cauchy–Binet gives, for the \(4\times r\) matrix \(P\) of incoming
momenta at a vertex omitting the last slot,
\[
  \sum_{|A|=r} e_A(\det P_{A,:})^2
                 =\det(P^T\eta P)
                 =\det[p_i\cdot p_j]_{i,j=1}^r.                    \tag{6}
\]
By the wave computation in Section 2 these are precisely the
interactions of
\[
 \mathcal L_{\rm target}=
 \tfrac12\partial\phi\cdot\partial\phi+
 \sum_{r=2}^4 \frac{(-1)^r g_r}{r+1}\,
       \phi E_r(\partial^\mu\partial_\nu\phi).
\]
These are the conventional Hessian elementary symmetric polynomials
of the four-dimensional general Galileon, in the normalization (2).
In particular the highest term is proportional to
\(\phi\det(\partial^\mu\partial_\nu\phi)\).
All three coefficients are independent. Equation (6) holds even with
several off-shell legs at the same vertex. Hence every tree agrees,
including contact contributions from cancellations of propagators.
The proof requires no special soft-limit bootstrap.

For example let \(D_r(k_1,\ldots,k_r)\) denote the determinant in (6).
At seven external legs the tree joining a quintic and a quartic has
contribution
\[
  g_4g_3\,D_4(p_1,p_2,p_3,p_4)D_3(p_5,p_6,p_7)/(-P_{1234}^2).
\]
At eight legs the two-quintic graph has
\[
  g_4^2\,D_4(p_1,p_2,p_3,p_4)D_4(p_5,p_6,p_7,p_8)/(-P_{1234}^2).
\]
The same argument applies to an arbitrary subtree in any slot,
including trees with any number of cubic and quintic vertices.
There are no field-space curvature variables in this alternative
algebra and no restriction on repeated brackets.

The only possible poles are the ordinary internal scalar poles.
At a generic point of a channel \(P_S^2=0\), trees containing this
cut are in bijection with pairs of trees with an extra shared leg,
carrying opposite momenta. All remaining weights, numerators and
denominators split over the pair. Multiplication by \(-P_S^2\) and
restriction to the pole therefore gives the product of the two
lower amplitudes in the conventions above. This includes zero residues
when a lower amplitude vanishes. Compatible cuts iterate in any order.
The same reasoning applies before copying, with the unique conserved
internal color in each auxiliary space. This proves locality and
factorization at every multiplicity. The construction is at tree level.


## Appendix A: Separately Lorentz-Invariant and Discrete-Color Variant

The graph construction in Sections 1--5 above permits spacetime Lorentz transformations to rotate auxiliary colors. Here is an alternative if all colors must label ordinary four-dimensional scalars. The signature is \(+---\). The two single copies are identical and separately Lorentz invariant at fixed color labels. The price is allowing both two and four spacetime derivatives at the quartic interaction. No new asymptotic states are needed besides the continuous species of massless scalars already in that construction.

### A.1. Independent metric algebras

In each label space take Schwartz functions with the pointwise product, commuting derivations \(D_\mu=-i\partial_\mu\), and the bilinear pairing \(\int fg\). Fourier modes are understood distributionally. For \(r=2,3\) and nonempty proper subsets \(I,J\subset\{1,\ldots,r\}\) of equal cardinality, define
\[
 \mathcal B^{(r)}_{I,J}(f_1,\ldots,f_r)
 =\left.
 \det[(D_i\cdot D_j)_{i\in I,j\in J}]
       \prod_{a=1}^r f_a(y_a)\right|_{y_1=\cdots=y_r=y}.
\]
Here \(D_i\) acts on argument \(i\) and the determinant has commuting entries. A repeated leg across \(I,J\) is differentiated twice. All coefficients of the resulting operators are real. Lower the remaining output against \(f_{r+1}\). The lowered tensor on Fourier modes is the conservation delta times
\[
 B_{I,J}(k)=\det G_k[I,J],\qquad (G_k)_{ij}=k_i\cdot k_j,\quad 1\le i,j\le r .
\]
For \(r=4\) use the single alternating bracket \(\det[\partial_{\mu}f_j]\) of the main proof. Its symbol is \(B_4(k)=\det[k_1\ \cdots\ k_4]\), with the four vectors as columns.

This is a fixed differential algebra at every multiplicity. For example the binary form \(\Gamma(f,g)=D_\mu fD^\mu g\) is a symmetric biderivation and equals \(\frac12(\Box_D(fg)-f\Box_Dg-g\Box_D f)\), \(\Box_D=D\cdot D\). Integration by parts and the product rule give the lowered-slot identities. The four-bracket satisfies the fundamental identity by the divergence-free vector-field argument. General mixed products are evaluated using the same commuting derivations and pairing. For trees these operations give a complete identity test by expanding the resulting polynomials on the conservation hyperplane. There is no assumption that all of these operations are Lie brackets.

### A.2. Vertex and local action

For the two incoming sets of conserved labels \(k,l\), take the vertex, without its common coupling,
\[
 W_2(k,l)=\tfrac12[t]\det(G_k+tG_l),\qquad
 W_3(k,l)=\tfrac16([t]+[t^2])\det(G_k+tG_l),\qquad
 W_4(k,l)=-B_4(k)B_4(l).                                          \tag{A1}
\]
The notation \([t^a]\) means coefficient extraction. A permutation of the \(r+1\) legs induces the same unimodular basis change on both lists of the first \(r\) vectors, by conservation. Both Gram matrices change by congruence and the determinant is unchanged, including when the omitted slot changes. Hence these vertices are symmetric. They are also symmetric under exchanging the two copies, even at \(r=3\). Separate proper Lorentz groups preserve every vertex. For full parity invariance in each space one can instead use \(W_4=[t^2]\det(G_k+tG_l)/6\) with the same minor construction at \(r=4\).

For \(r=2,3\) the Laplace expansion of the determinant gives
\[
 W_r(k,l)=c_r
   \sum_{0<|I|=|J|<r} (-1)^{\sum I+\sum J}
        B_{I,J}(k)\, B_{I^c,J^c}(l),\qquad c_2=\tfrac12,\quad c_3=\tfrac16 .   \tag{A2}
\]
Indeed the row and column sets of the entries taken from \(G_k\) determine complementary minors of \(G_l\). For the parity-even \(r=4\) alternative sum only over \(|I|=|J|=2\) with \(c_4=1/6\).

Use the real scalar \(\Phi(x,y)\) or \(\Phi(x,y,z)\) with ordinary kinetic density \(\partial_x\Phi\cdot\partial_x\Phi/2\), integrated over all coordinates. For the single copy take \((u,v)=(x,y)\), and for the two-color theory \((u,v)=(y,z)\). The interaction action is the integral of
\[
 \sum_{r=2}^4\frac{g_r}{(r+1)!}
 \left. W_r(D_{u_1},\ldots,D_{u_r};D_{v_1},\ldots,D_{v_r})
          \prod_{a=1}^{r+1}\Phi_a\right|_{\rm coincident}.
\]
Each \(\Phi_a\) has its own arguments before evaluation at the common point. All total derivative orders are even. Symmetry on the conservation hyperplane makes the vertex exactly \(g_r W_r(k,l)\) after stripping the common delta functions and the factor \(i\). The two-color theory has no spacetime derivatives in its interactions. No vertex in either single copy contains the full eight spacetime derivatives of the target quintic.

### A.3. Graph duality and amplitude reconstruction

Use the labeled contact trees and denominators \(d_i\) of the main proof. At each vertex choose one pair \(I,J\) in (2), or the sole decoration for the alternating four-bracket. Complementing every pair gives an involution \(\pi\) of decorated trees. The local signs and the coefficient \(c_r\) are unchanged by complementation since the exponent changes by an even integer. The four-bracket carries sign \(-1\). Put these constants and the couplings in \(w_i\), so \(w_i=w_{\pi i}\), \(d_i=d_{\pi i}\).

Let \(C_i(q)\) be the product of the first factors of the chosen decorations joined by conserved color sums and \(N_i(p)\) the same operations on physical momenta. The two-color theory, single copy and output obey respectively
\[
 \mathcal M(q,l)=\sum_i\frac{w_i}{d_i} C_i(q)C_{\pi i}(l),\qquad
 A(p;q)=\sum_i\frac{w_i}{d_i} C_i(q)N_{\pi i}(p),\qquad
 M(p)=\sum_i\frac{w_i}{d_i}N_i(p)N_{\pi i}(p).
\]
To put the duality in its ordinary diagonal form **before testing any relations**, use one representative \(a=(I,J)\) from every two-element complementary pair. Define \(B_{a,\pm}=(B_a\pm B_{\pi a})/\sqrt 2\), by taking the same linear combinations of the differential operators. The pair contributes
\[
 c_r(-1)^{\sum I+\sum J}
 \big[B_{a,+}(k)B_{a,+}(l)-B_{a,-}(k)B_{a,-}(l)\big].
\]
There are no fixed pairs, and the sole alternating four-bracket already has a diagonal pairing. Color and momentum operations are now indexed identically, with the signs absorbed into the common weights. The same units can be used for the auxiliary coordinates and spacetime. Equivalently insert reciprocal powers of a fixed reference scale on complementary minors of unequal degree before adding and subtracting. The products are unchanged.

In this diagonal basis each linear relation \(\sum u_i C_i(q)=0\) for all conserved colors implies \(\sum u_i N_i(p)=0\) by substitution, including mixed relations among graphs. The coefficient functions may depend on physical momenta. A shift annihilating the color-dressed amplitude for all colors therefore annihilates its pairing with the opposite numerators. This basis change avoids having to assume that complementation itself preserves every linear identity among the minors.

In particular the construction supplies a symmetric two-color matrix \(m\) in any basis \(f(q)\) of the color polynomials. The vector of independent single-copy coefficients is \(a=m f(p)\) and
\[
 M=a^T G a,\qquad mGm=m .
\]
This is the on-shell bilinear formula of the main proof. The zero-copy matrix is constructed before evaluating either copy on physical momenta. In this variant a color polynomial has degree at most four per vertex, hence at most \(4n-8\) in an \(n\)-leg tree. A grid of \(4n-7\) distinct values per independent color component suffices if using interpolation.

Finally \(W_r(p,p)=\det G_p\) by \(\det((1+t)G_p)=(1+t)^r\det G_p\) and the signature of the metric at four arguments. This identity holds for arbitrary off-shell momenta. Thus every undecorated tree agrees with the corresponding general Galileon tree. The usual cut bijection gives all simple-pole residues and iterated compatible residues. Multiple odd vertices require no new operation.

### A.4. A nontriviality check

Choose incoming momenta \((1,1,0,0),(1,-1,0,0),(-1,0,1,0),(-1,0,-1,0)\) and let the first three independent colors be the unit spatial vectors, with the fourth fixed by conservation. With only \(g_3=1\), the physical Gram determinant is \(4\). The single-copy contact is \(1\) since \(G_q=-{\rm Id}\) and \(\det(G_p-t{\rm Id})=4+6t-t^3\). Scaling these colors by \(s\) changes the single-copy contact to \(s^2\), leaving the physical target unchanged. The independent-color amplitude is therefore a genuinely different local model. The fully diagonal substitution remains elementary. It cannot on its own establish a stronger interpretation such as standard adjoint BCJ duality or Helset's curvature duality.


### A.5. Discrete Integer Colors

In the separately Lorentz-invariant construction above, both auxiliary spaces may be taken as flat four-tori with normalized Haar measure, keeping all four commuting derivatives and constant contraction matrix. The species then carry discrete integer four-vector labels $q \in \mathbb{Z}^4$ with reality condition $\Phi_{-q} = \overline{\Phi_q}$ and Kronecker-delta pairing at zero sum, giving a countable family of ordinary four-dimensional massless scalars fixed under spacetime Lorentz transformations. Since $\mathbb{Z}^4$ is closed under addition and negation, internal tree labels remain unique; a polynomial vanishing on the full integer lattice vanishes identically (by univariate root counting coordinate by coordinate), preserving full duality and bilinear amplitude reconstruction over integer color grids.


## References

- J. Mangan, A. Martinez, and J. Thomas, *Color Relations and Off-Shell Double-Copy for Towers of Theories*, [arXiv:2609.36604](https://arxiv.org/abs/2609.36604) (29 September 2026) — Section 4.2, Eqs. (34), (46), (53), and (54).
- A. Helset, *A Double Copy of Geometry*, [arXiv:2406.10955](https://arxiv.org/abs/2406.10955) (16 June 2024).
- T. Brauner, Y. Li, D. Roest, and T. Wang, *Geometric duality between effective field theories I: scattering amplitudes*, [arXiv:2505.15199](https://arxiv.org/abs/2505.15199) (21 May 2025).
- Q. Cao, Z. Han, and F. Zhu, *NLSM amplitudes from a quartic two-derivative theory*, [arXiv:2607.27345](https://arxiv.org/abs/2607.27345) (29 July 2026).
