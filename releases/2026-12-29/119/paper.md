---
abstract: |
  This paper gives a typed realization dictionary for the Modal Triplet Theory (MTT) program. In the canonical physical specialization,
  ``` math
  M_{10}=Y_4\times X_6,
  ```
  where $`Y_4`$ is the four-dimensional Lorentzian spacetime and $`X_6`$ is the compact Riemannian internal space. Coordinate factors of $`X_6`$, vector bundles over $`X_6`$, Hermitian line bundles, vertical operators, and spectral projectors are distinct objects and cannot be interchanged by notation. A modal lane is therefore represented by a typed triple $`(\mathcal E_i,A_i,P_i)`$, not by an additional coordinate manifold.

  We prove the conditional operator statements needed by this dictionary. Strongly commuting self-adjoint vertical operators have a well-defined joint spectral projector, while compact resolvent, not the mere presence of discrete labels, is what gives a discrete spectrum. We also record the exact local spatial-triplet decomposition
  ``` math
  \operatorname{Mat}(3,\mathbb R)
   =
   \mathfrak{so}(3)\oplus
   \mathbb RI_3\oplus\mathcal D_0\oplus\mathcal O,
   \qquad 9=3+(1+2+3),
  ```
  for a comparison field $`Q_{\mathrm{WW}}\in\Gamma(\operatorname{Hom}(TP,TI))`$. This is a component decomposition after a flag is chosen; it is not a multiplication of manifold dimensions.

  On the selected q=79 degree-three carrier, the global rank profile $`1+2+3`$ is realized by
  ``` math
  L_{\mathrm{shared}}\otimes
   (\mathcal O\oplus\mathcal A_0\oplus\mathcal A).
  ```
  The shared circle is line-bundle phase and holonomy data, counted once and not identified with physical time. Equality of the local and global rank profiles does not construct their connection-preserving intertwiner. The hidden projective rank-nine bundle and existential HYM connection are established; the selected visible bundle and common physical endpoint remain open. Projective-module compilers preserve a supplied connection, and the intrinsic nonlinear spectral-strain map has a shorted Hessian on its regular stratum with a precise support-stratified boundary. These results do not supply the continuum geometry-to-operator intertwiner, selected continuum Hessian, upper action or complete worldsheet contract. The canonical operational Born-source result is retained on its declared recorder domain, without asserting an extension to every apparatus.

  The resulting conclusion is deliberately typed: realizations can establish mathematical existence and compatibility, but nonuniqueness prevents physical prediction until a source law selects one realization and supplies its dynamics and observable map. An application follows a sheet amplitude through the distinct tests of strain rank, scalar variation, kinetic comparison and observation.
current_version: "v9"
date: 29 December 2026
generated_from_main_tex_sha256: 383075a834c113c414fc2b0c7b1bd699fe2ceabbb6dfe3780d626c4490033f88
paper_id: the-modal-triplet-theory-program-c-realizing-the-modal-d5fde77c
release_state: edition
title: "The Modal Triplet Theory Program C: A Typed Dictionary for Geometric, Bundle, and Operator Realizations"
author:
- Peter Nero
---

# The Modal Triplet Theory Program C: A Typed Dictionary for Geometric, Bundle, and Operator Realizations

Peter Nero. 29 December 2026

## Abstract

This paper gives a typed realization dictionary for the Modal Triplet Theory (MTT) program. In the canonical physical specialization,
``` math
M_{10}=Y_4\times X_6,
```
where $`Y_4`$ is the four-dimensional Lorentzian spacetime and $`X_6`$ is the compact Riemannian internal space. Coordinate factors of $`X_6`$, vector bundles over $`X_6`$, Hermitian line bundles, vertical operators, and spectral projectors are distinct objects and cannot be interchanged by notation. A modal lane is therefore represented by a typed triple $`(\mathcal E_i,A_i,P_i)`$, not by an additional coordinate manifold.

We prove the conditional operator statements needed by this dictionary. Strongly commuting self-adjoint vertical operators have a well-defined joint spectral projector, while compact resolvent, not the mere presence of discrete labels, is what gives a discrete spectrum. We also record the exact local spatial-triplet decomposition
``` math
\operatorname{Mat}(3,\mathbb R)
 =
 \mathfrak{so}(3)\oplus
 \mathbb RI_3\oplus\mathcal D_0\oplus\mathcal O,
 \qquad 9=3+(1+2+3),
```
for a comparison field $`Q_{\mathrm{WW}}\in\Gamma(\operatorname{Hom}(TP,TI))`$. This is a component decomposition after a flag is chosen; it is not a multiplication of manifold dimensions.

On the selected q=79 degree-three carrier, the global rank profile $`1+2+3`$ is realized by
``` math
L_{\mathrm{shared}}\otimes
 (\mathcal O\oplus\mathcal A_0\oplus\mathcal A).
```
The shared circle is line-bundle phase and holonomy data, counted once and not identified with physical time. Equality of the local and global rank profiles does not construct their connection-preserving intertwiner. The hidden projective rank-nine bundle and existential HYM connection are established; the selected visible bundle and common physical endpoint remain open. Projective-module compilers preserve a supplied connection, and the intrinsic nonlinear spectral-strain map has a shorted Hessian on its regular stratum with a precise support-stratified boundary. These results do not supply the continuum geometry-to-operator intertwiner, selected continuum Hessian, upper action or complete worldsheet contract. The canonical operational Born-source result is retained on its declared recorder domain, without asserting an extension to every apparatus.

The resulting conclusion is deliberately typed: realizations can establish mathematical existence and compatibility, but nonuniqueness prevents physical prediction until a source law selects one realization and supplies its dynamics and observable map. An application follows a sheet amplitude through the distinct tests of strain rank, scalar variation, kinetic comparison and observation.

# Revision note: Version 9

**Supersedes.** Version 8.

**Reason.** The geometric, kinetic and operational readings of a single matrix can have different ranks.

**Resolution.** Specify a check at each map from sheet amplitudes to observable geometry and particle transfer.

**Retained content.** The realization dictionary and its bundle types are retained.

**Remaining boundary.** The proposed physical identification must still pass the continuum and connection tests.

# How to Use Program C

Program C is a translation manual. It should be used whenever an abstract MTT role is assigned a geometric or operator-theoretic realization. The first question is not whether the proposed object has the right informal shape, but whether it has the right mathematical type and whether every required map is defined.

## A concrete modal lane

Take a compact internal space $`X_6`$, a Hermitian vector bundle $`\mathcal E\to X_6`$, and a compatible connection $`\nabla`$. The connection Laplacian
``` math
A=\nabla^*\nabla
```
is an operator on sections of $`\mathcal E`$, once its domain is declared. If an isolated spectral cluster lies in an interval $`I`$, functional calculus defines the projector
``` math
P=\mathbf 1_I(A).
```
These three objects play different roles:

- $`\mathcal E`$ says what kind of internal field is carried;

- $`A`$ tests or evolves sections according to geometric data; and

- $`P`$ selects the modes satisfying the declared spectral criterion.

Calling all three “the lens lane” would hide the composition laws needed to combine them. The typed notation $`(\mathcal E,A,P)`$ keeps the carrier, test, and selection operation visible.

## The realization pipeline

A complete use of the dictionary proceeds in five steps.

1.  Choose the physical base and internal coordinate space.

2.  Specify the bundles, transition functions, metrics, and connections.

3.  Define closed operators on stated domains and prove the spectral properties used by the projectors.

4.  Construct the maps that compare local MTT decompositions with the selected global carrier, preserving the structures actually used.

5.  Add source selection, dynamics, states, observables, and empirical conventions before making a physical prediction.

The first three steps give a mathematical representation. The fourth gives a same-object or same-source bridge. Only the fifth can turn that bridge into a physical completion.

## Argument map

Sections 2–4 fix the status hierarchy, physical carrier, and type dictionary. Section 5 develops the operator layer. Sections 6 and 7 compare the local $`3\times3`$ strain decomposition with the selected q=79 global rank profile and state the missing intertwiner. Section 8 keeps spacetime, gauge, and HYM connections distinct. Sections 9–12 explain selection, compare standard physical formalisms, quarantine invalid older realizations, and record the current frontier.

# Scope and Logical Status

Program C begins after the typed structural and intersection results of Programs A0–B5. Its task is not to prove that a familiar physical theory is inevitable. Its task is to answer a narrower question:

> What mathematical data must be supplied for an MTT constraint pattern to be realized by a spacetime, an internal geometry, bundles, line bundles, operators, and selected spectral sectors?

A *realization* in this paper means a typed map from declared abstract data into a mathematical model that preserves the specified relations. Calling two objects “circle-like,” “lens-like,” or “nil-like” is not such a map. A realization certificate must identify domains, codomains, equivalences, connections, equations, boundary conditions, and any source data used in its construction.

## Five statuses that must remain separate

We use the following hierarchy.

Representation.
Abstract data are mapped into mathematical objects with the required types.

Conditional reconstruction.
A known formalism is recovered after its additional hypotheses are supplied.

Selected source realization.
One candidate is selected by a declared source law independent of the target observable.

Physical completion.
The selected realization has a state space, dynamics, observables, probability rule where required, and a convention map.

Empirical adequacy.
Held-out observables agree within a declared uncertainty model.

No status follows merely from the one above it. In particular, an elegant representation is not yet a source theorem, and a source theorem is not yet a quantum or phenomenological completion.

# Canonical Physical Carrier

## Product specialization

<div id="def:product" class="definition">

**Definition 1** (Canonical product realization). The canonical physical product realization used in this paper is
``` math
M_{10}=Y_4\times X_6,
```
where $`Y_4`$ is a four-dimensional globally hyperbolic Lorentzian manifold and $`X_6`$ is a compact six-dimensional Riemannian manifold. Physical causal propagation is carried by $`Y_4`$. Positive elliptic internal operators act vertically on $`X_6`$.

</div>

A nontrivial bundle $`\pi:M_{10}\to Y_4`$ may replace the global product in a more general realization, with local trivializations $`\pi^{-1}(U)\simeq U\times X_6`$. Whenever the product notation is used below, however, it means Definition [3.1](#def:product); it never means three independent three-manifolds or a compact time circle.

## Coordinate factors

<div class="definition">

**Definition 2** (Coordinate factor). A *coordinate factor* $`F_i`$ is a manifold occurring in a proved product decomposition
``` math
X_6\simeq F_1\times\cdots\times F_r.
```
Its dimension contributes to $`\dim X_6`$.

</div>

<div id="prop:dimension" class="proposition">

**Proposition 3** (Dimension bookkeeping). *If $`X_6\simeq F_1\times F_2\times F_3`$, then
``` math
\dim F_1+\dim F_2+\dim F_3=6.
```
If the factors have equal dimension, each has dimension two.*

</div>

<div class="proof">

*Proof.* Dimension is additive under finite products of manifolds. The equal-factor statement follows from $`3\dim F_i=6`$. ◻

</div>

A principal $`U(1)`$ bundle or Hermitian line bundle over $`X_6`$ is not a fourth coordinate factor. Consequently
``` math
S^1_{\mathrm{shared}}\times F_1\times F_2\times F_3
```
is seven-dimensional when each $`F_i`$ is two-dimensional and cannot be used as $`X_6`$.

# The Authoritative Type Dictionary

## Objects and their roles

<div class="tabularx">

@P0.15P0.28Y@ Symbol & Type & Meaning and exclusion
$`Y_4`$ & Lorentzian manifold & Physical spacetime. It carries causal evolution; it is not a compact phase circle.
$`X_6`$ & Compact Riemannian manifold & Internal coordinate space in $`M_{10}=Y_4\times X_6`$.
$`F_i`$ & Manifold factor of $`X_6`$ & An actual coordinate factor only after a product decomposition is proved.
$`\mathcal E_i`$ & Hermitian vector bundle over $`X_6`$ & Internal representation or field carrier. Its rank is not a coordinate dimension.
$`L_{\mathrm{shared}}`$ & Hermitian line bundle with connection & Common phase or holonomy data. It is counted once and is not physical time.
$`A_i`$ & Self-adjoint vertical operator on sections of $`\mathcal E_i`$ & An operator with a stated domain; it is neither a coordinate nor a bundle.
$`P_i`$ & Spectral projector of $`A_i`$ & A bounded idempotent selecting a declared spectral cluster.
$`P_{\mathrm{coh}}`$ & Joint coherent projector & The product $`P_1P_2P_3`$ only under strong commutation, or a spectral projector of one total internal operator.
$`Q_{\mathrm{WW}}`$ & Section of $`\operatorname{Hom}(TP,TI)`$ & Local world-in-world comparison field between rank-three bundles; never a projector.
$`\mathcal O\oplus\mathcal A_0\oplus\mathcal A`$ & Rank $`1+2+3`$ q=79 carrier & Selected global trace-split representation. Matching ranks do not identify it with the local strain bundle.

</div>

<div id="prop:types" class="proposition">

**Proposition 4** (Type noninterchangeability). *A coordinate factor, a vector bundle, a line bundle, an unbounded operator, and a spectral projector cannot be identified solely because they are assigned the same modal label.*

</div>

<div class="proof">

*Proof.* A coordinate factor is an object in a manifold category. A vector or line bundle has a projection to a base and transition functions. An unbounded operator has a domain in a space of sections. A projector is a bounded idempotent endomorphism. These objects have different domains, codomains, composition laws, and invariants. An identification therefore requires explicit functors or intertwining maps preserving those structures. Formally, retain the role as a tag on each entry of the dictionary. If all five entries have label $`a`$, a decoder of the role from $`a`$ alone would have to return both the coordinate tag and the projector tag. This is impossible even if one underlying object can legitimately serve more than one role. ◻

</div>

Unqualified notation such as $`B_i`$ is deprecated when it could mean a base, bundle, factor, boundary, or filter. The symbols in Table [4.1](#tab:dictionary) are used throughout the corrected corpus.

<div class="example">

**Example 5** (Equal rank does not identify the object). The trivial complex line over $`S^2`$ and the Hopf line bundle both have rank one, but their first Chern classes differ, so they are not isomorphic. Even on one fixed trivial line bundle, two connections can have different holonomy and need not be related by a permitted gauge transformation. Consequently, rank agreement is only a bookkeeping prerequisite for an intertwiner; it is not evidence that transition functions, connections, or operators agree.

</div>

# Modal Lanes and Vertical Operators

## The typed modal triple

<div class="definition">

**Definition 6** (Vertical modal lane). A vertical modal lane on $`X_6`$ is a triple
``` math
(\mathcal E_i,A_i,P_i),\qquad i=1,2,3,
```
where $`\mathcal E_i\to X_6`$ is a Hermitian bundle, $`A_i`$ is a nonnegative self-adjoint operator on a declared dense domain in $`L^2(X_6;\mathcal E_i)`$, and
``` math
P_i=\mathbf 1_{I_i}(A_i)
```
is the spectral projector for a declared isolated Borel set $`I_i`$.

</div>

If the three bundles differ, a common Hilbert bundle or specified embeddings must be supplied before the operators can be multiplied. Writing three operator symbols side by side does not create a common domain.

## Joint spectral selection

<div id="ass:strong" class="assumption">

**Assumption 7** (Strong commutation). After transport to one Hilbert space, the spectral measures of $`A_1,A_2,A_3`$ commute. Equivalently, the operators admit a joint functional calculus. Their quadratic forms have a common dense domain.

</div>

<div id="thm:joint" class="theorem">

**Theorem 8** (Joint coherent projector). *Under Assumption [5.2](#ass:strong),
``` math
P_{\mathrm{coh}}=P_1P_2P_3
```
is an orthogonal projector independent of the order of the factors, and
``` math
\operatorname{Ran}P_{\mathrm{coh}}
 =
 \bigcap_{i=1}^3\operatorname{Ran}P_i.
```*

</div>

<div class="proof">

*Proof.* Strong commutation makes the spectral projectors pairwise commuting. Adjacent swaps therefore give the same product in all six orders. Reversal of the order under the adjoint leaves the product fixed. In its square bring equal factors together and use $`P_i^2=P_i`$. This gives a self-adjoint idempotent. Every output is fixed by each factor, since that factor can be moved to the front. Conversely a vector in all three ranges is fixed by all three and hence by the product. ◻

</div>

The theorem says that three tests can be imposed simultaneously without an order ambiguity. It does not say that the three tests are independent or that their common range is nonzero. Both properties must be checked in the selected realization. This is why strong commutation is a compatibility certificate rather than a physical selection rule.

<div id="cor:sum" class="corollary">

**Corollary 9** (Single total operator). *Suppose the nonnegative quadratic-form sum $`A_{\mathrm{int}}=A_1+A_2+A_3`$ is closed. Then
``` math
\ker A_{\mathrm{int}}=\bigcap_{i=1}^3\ker A_i.
```
Thus the zero spectral projector of $`A_{\mathrm{int}}`$ may be used as $`P_{\mathrm{coh}}`$ without separately multiplying the $`P_i`$.*

</div>

<div class="proof">

*Proof.* For $`u`$ in the common form domain,
``` math
\langle u,A_{\mathrm{int}}u\rangle
 =
 \sum_i\langle u,A_i u\rangle.
```
All summands are nonnegative, so the sum vanishes exactly when every summand vanishes. ◻

</div>

## When discreteness is valid

<div id="thm:compact" class="theorem">

**Theorem 10** (Compact-resolvent discreteness). *Let $`A`$ be self-adjoint, bounded below, and have compact resolvent on a separable Hilbert space. Then its spectrum consists of eigenvalues of finite multiplicity with no finite accumulation point, apart from the standard possibility of accumulation at infinity.*

</div>

<div class="proof">

*Proof.* Choose $`c`$ with compact resolvent $`R=(cI-A)^{-1}`$. On the original domain $`zI-A=[I-(c-z)R](cI-A)`$. Project the image of the unit ball under $`(c-z)R`$ onto the span of a finite $`1/4`$-net. The residual has norm below one, so the bracket has the form $`U-F`$ with $`U`$ invertible and $`F`$ of finite rank. Factoring out $`U`$ leaves $`I-U^{-1}F`$. Its kernel lies in $`V=\operatorname{ran}(U^{-1}F)`$, and if it is injective then its restriction to $`V`$ is surjective. Thus for any $`y`$ one can solve $`(I-U^{-1}F)v=U^{-1}Fy`$ in $`V`$, so $`y+v`$ maps to $`y`$. This proves finite multiplicity and excludes spectral points other than eigenvalues by the closed graph theorem.

A unit eigenvector with $`|\lambda|\le r`$ lies in the image under $`R`$ of the ball of radius $`|c|+r`$, since $`x=R((c-\lambda)x)`$. Different eigenvalues have orthogonal eigenspaces by symmetry. Total boundedness of that image precludes infinitely many such unit representatives. The lower bound adds that escape from bounded bands can only be towards positive infinity. ◻

</div>

The compact-resolvent hypothesis is essential. Multiplication by $`x`$ on $`L^2([0,1])`$ is bounded and self-adjoint with spectrum $`[0,1]`$. It is an operator realization with continuous spectrum. Therefore the version 1 claim that every admissible observable has purely discrete spectrum is withdrawn.

<a id="sec:canonical-measurement"></a>

## Measurement and probability boundary

A spectral projector supplies a mathematical event or selected subspace. It does not by itself supply a state, a probability measure, a detector model, or an objective history. Measurement itself is ordinary physical interaction, not an additional foundational primitive. The canonical q=79 binary one-anchor recorder now emits the stopped law from its selected normal state on the commuting Fock output algebra, with exact second-moment capture descent and no added stochastic primitive \[[12](#ref-OwnerQM)\]. This closes the canonical operational Born-source question at its declared tier. Generalizing beyond that recorder and output algebra is a separate problem, not evidence that the canonical result is missing. Nor is an objective-history interpretation required to call the operational measurement model physics.

# The Local Spatial-Triplet Representation

## World-in-world comparison field

Let $`TP`$ and $`TI`$ be oriented rank-three Euclidean vector bundles over a common base $`B`$. A local comparison field is
``` math
Q_{\mathrm{WW}}\in\Gamma\!\left(\operatorname{Hom}(TP,TI)\right).
```
After choosing local orthonormal frames, $`Q_{\mathrm{WW}}`$ is a $`3\times3`$ matrix. Its nine entries are components of one linear map, not nine coordinate dimensions.

<div id="thm:spatial" class="theorem">

**Theorem 11** (Orientation-strain and $`1+2+3`$ split). *In the selected orthonormal frames,
``` math
\operatorname{Mat}(3,\mathbb R)
 =
 \mathfrak{so}(3)\oplus\operatorname{Sym}(3,\mathbb R).
```
After an orthonormal flag is selected,
``` math
\operatorname{Sym}(3,\mathbb R)
 =
 \mathbb RI_3\oplus\mathcal D_0\oplus\mathcal O,
```
where $`\mathcal D_0`$ is the traceless diagonal subspace and $`\mathcal O`$ is the symmetric off-diagonal subspace. Their dimensions are
``` math
3,\qquad 1,\qquad 2,\qquad 3.
```*

</div>

<div class="proof">

*Proof.* Every real matrix has the unique orthogonal decomposition
``` math
Q=\tfrac12(Q-Q^\mathsf T)+\tfrac12(Q+Q^\mathsf T).
```
The first summand is antisymmetric and has dimension three. Relative to the selected flag, a symmetric matrix decomposes uniquely into its scalar trace, traceless diagonal part, and symmetric off-diagonal part. These spaces have dimensions one, two, and three and are mutually orthogonal for the Frobenius inner product. To see the full inverse in one matrix, use the three half-differences $`d_{ij}=(Q_{ij}-Q_{ji})/2`$ above the diagonal and the three corresponding half-sums $`c_{ij}`$. Write $`m=\operatorname{tr}Q/3`$, $`u=Q_{11}-m`$, $`v=Q_{22}-m`$. Then
``` math
Q=\begin{pmatrix}
 m+u&c_{12}+d_{12}&c_{13}+d_{13}\\
 c_{12}-d_{12}&m+v&c_{23}+d_{23}\\
 c_{13}-d_{13}&c_{23}-d_{23}&m-u-v
 \end{pmatrix}.
```
All nine parameters are free. Each off-diagonal pair contributes $`2c_{ij}^2+2d_{ij}^2`$ to the squared norm. The diagonal contributes $`3m^2+u^2+v^2+(u+v)^2`$. ◻

</div>

The algebraic splitting holds for every matrix. Calling its symmetric part an orientation quotient requires an additional local identification: at the identity comparison background the infinitesimal orthogonal orbit is the antisymmetric summand, while at a general nonsingular background one must use the corresponding polar or tangent identification. The displayed linear identity alone does not perform a nonlinear quotient.

With one separate ordering scalar, the exact component identity is
``` math
1+3\times3=(1+3)+(1+2+3)=4+6=10.
```
It does not prove $`TM_{10}\simeq TY_4\oplus TX_6`$, choose Lorentzian signature, or select the q=79 global topology. Those require transition functions, metrics, connections, and a physical source law.

<a id="sec:nonlinear-strain"></a>

## The nonlinear spectral-strain replacement

The local real comparison field must not be confused with the six real root directions in a Hermitian three-by-three spectral symbol. The quantum-mechanics owner shows that the proposed linear root-stack identification is excluded: its permutation character differs from the two permutation triples used for strain \[[12](#ref-OwnerQM),[18](#ref-ConsumerStrain)\]. The lawful replacement is nonlinear. It retains the three diagonal entries and the three squared edge magnitudes. Relative-phase reduction alone still leaves a triangle phase and a generically seven-dimensional quotient; passing to six strain coordinates forgets that phase. The shared central circle cannot remove it.

For derivative $`J`$ of the strain map and positive reduced source Green operator $`G_Q`$, constrained minimization gives
``` math
H_{\rm strain}=(JG_QJ^*)^{-1}
```
on the regular image. Further reduction projects this covariance before inverting, rather than restricting a guessed Hessian. The statement requires the same source metric, reduced domain and background throughout. It does not identify the flag-dependent local matrix split with the physical global operator.

The later owner refinement covers all edge-support strata \[[19](#ref-ConsumerSupportStrain)\]. An absent edge has zero first derivative and a nonnegative squared-amplitude second jet. Thus $`r=t^2`$ turns the positive source cost $`t^2/2`$ into $`r/2`$, not an ordinary quadratic boundary cost in $`r`$. Tangential shorting and the normal value function replace a full six-dimensional boundary Hessian. Rank-six surjectivity or the specified local quarter-turn lift forces the regular stratum; global regularity is therefore not an extra independent input once that stronger contract is met. The physical endpoint, Green operator and same-source symmetry lift are still not selected.

## Why the old no-global-chart theorem fails

Version 1 claimed that the absence of a global reduced description forbids a global coordinate chart. The implication is not valid without an additional faithfulness axiom equating reduced descriptions with coordinate charts. Coordinate coverage is a property of a manifold and its atlas; descriptive admissibility is extra model data. A manifold diffeomorphic to $`\mathbb R^n`$ has a global chart while one may still impose context-dependent or non-global reduced descriptions on fields over it. Conversely, $`S^n`$ lacks a single global chart for topological reasons unrelated to MTT admissibility. Atlas structure is therefore a permitted realization, not a derived necessity of reduced-description failure.

# The Selected q=79 Global Carrier

## Trace-split rank profile

Let $`\pi_C:C\to B`$ be the selected degree-three spectral cover and put
``` math
\mathcal A=(\pi_C)_*\mathcal O_C,\qquad
 \mathcal A_0=\ker\!\left(\operatorname{Tr}:\mathcal A\to\mathcal O_B\right).
```
Then
``` math
\operatorname{rank}\mathcal O_B=1,\qquad
 \operatorname{rank}\mathcal A_0=2,\qquad
 \operatorname{rank}\mathcal A=3.
```
The selected global carrier is
``` math
\mathcal H_{\mathrm{CLN}}
 =
 L_{\mathrm{shared}}\otimes
 \left(\mathcal O_B\oplus\mathcal A_0\oplus\mathcal A\right),
 \qquad
 \operatorname{rank}\mathcal H_{\mathrm{CLN}}=1+2+3=6.
```

The exact arithmetic selector on the declared finite branch is
``` math
q\equiv15\pmod{64},\qquad
 q\equiv2\pmod7,\qquad
 q\equiv79\pmod{448}.
```
This proves the selected finite residue class, not a spacetime dimension or a critical worldsheet dimension.

## The shared line

The corrected Foundation constructs one universal flat $`\mathbb Z_{64}`$ differential line whose declared pullbacks give the q=79 SpinC determinant sign line, the finite $`1+2+3`$ carrier phase, the root-plane complex structure, and the finite Reynolds-Hessian square. This is stronger than saying that several isomorphic circles happen to occur: the connection and holonomy are part of the comparison.

The result is finite and flat. It does not identify the nonzero-Chern physical HYM connection, and the compact phase circle is not the noncompact ordering variable of physical time.

## The missing local-to-global intertwiner

<div id="def:intertwiner" class="definition">

**Definition 12** (Continuum realization intertwiner). A continuum realization intertwiner is a bundle map
``` math
\mathfrak I:
 \mathbb RI_3\oplus\mathcal D_0\oplus\mathcal O
 \longrightarrow
 L_{\mathrm{shared}}\otimes
 \left(\mathcal O_B\oplus\mathcal A_0\oplus\mathcal A\right)
```
over a declared base map, together with:

1.  compatible transition functions and an isometric fiber map;

2.  preservation of the $`1+2+3`$ filtrations;

3.  equality or controlled conjugacy of the relevant connections;

4.  intertwining of covariant derivatives and vertical operators; and

5.  equality or a certified comparison of the physical Hessians.

</div>

<div class="proposition">

**Proposition 13** (Rank matching is insufficient). *The equality $`1+2+3=1+2+3`$ does not imply the existence of $`\mathfrak I`$.*

</div>

<div class="proof">

*Proof.* Equal-rank bundles can have different characteristic classes, holonomies, or connections and need not be isomorphic. Even isomorphic bundles can carry operators that are not conjugate. Each row in Definition [7.1](#def:intertwiner) is therefore independent of rank equality. ◻

</div>

Constructing this same-source map on the physical q=79 HYM complex is the current continuum geometry-to-operator blocker. It is not closed by the finite shared-line theorem.

The local theorem and the global carrier are therefore two verified ends of a proposed bridge. The local side supplies six symmetric components after the appropriate orientation-tangent identification for a $`3\times3`$ comparison field. The global side supplies a selected rank-six trace-split carrier with a shared line. Definition [7.1](#def:intertwiner) is the load-bearing middle: without it, equality of the two dimension lists remains a structural clue rather than a derivation of the global degrees of freedom from the local comparison field.

# Bundles, Line Bundles, and Connections

## Three connection types

The following connection data must be kept typed.

1.  A spacetime connection acts on $`TY_4`$, its frame bundle, or a spin bundle and participates in the Lorentzian field equations.

2.  A gauge connection acts on a principal or associated internal bundle over $`Y_4`$ or $`M_{10}`$.

3.  A vertical HYM connection acts on a holomorphic bundle over $`X_6`$ and satisfies the declared complex and stability equations.

These connections may interact in one action or anomaly equation. They are not equal merely because each admits parallel transport.

<div class="proposition">

**Proposition 14** (Typed connection comparison). *An identification of two connection realizations requires a bundle map $`U:E\to E'`$ satisfying
``` math
U\circ\nabla=\nabla'\circ U
```
on a common declared domain. Similar holonomy language alone does not give such an identification.*

</div>

<div class="proof">

*Proof.* A connection is a differential operator obeying a Leibniz rule on sections of a particular bundle. Preserving its action on the common domain requires the displayed intertwining identity, with the induced map on bundle-valued forms.

For example, consider two flat real lines over $`\mathbb R/\mathbb Z`$. On the cover both derivatives are ordinary differentiation. Sections of the first are periodic, while those of the second satisfy $`s(t+1)=-s(t)`$. A connection-preserving bundle isomorphism over the identity would send the constant unit section of the first to a nowhere-zero section of the second with zero derivative. Such a section would be constant and equal to its own negative. Hence it must vanish. The same local derivative law permits incompatible global return maps. ◻

</div>

## Curvature is not the whole circle story

Nonzero curvature can produce infinitesimal loop holonomy, but flat connections can also have nontrivial global holonomy on a non-simply-connected base. Thus a circle or loop response may be represented by curvature, flat monodromy, or both. Version 1’s identification of circle obstruction with nonzero curvature is replaced by this connection-and-holonomy contract.

<a id="sec:hidden-boundary"></a>

## Current physical bundle boundary

Reference Fu–Yau and Hull–Strominger geometries establish relevant mathematical existence results. More specifically, the selected hidden projective rank-nine locally free bundle and an existential HYM connection are established; they are not missing inputs to be restarted \[[15](#ref-OwnerHull)\]. What remains is the selected visible $`U_{\eta=9}`$ bundle, the common positive chamber and anomaly/Bianchi compatibility, with the connection data needed for the physical operator. The physical residual has five source sectors and the corrected twenty-five-block coupling mask \[[29](#ref-ConsumerPhysicalResidual)\]. A nineteen-block mask would silently drop allowed couplings. Reference examples and hidden existence alone do not select the common MTT compactification.

<a id="sec:projector-compiler"></a>

## Compiling a supplied bundle into a projector

The projective naturality and Cech compiler are owned by the quantum-mechanics paper, in its geometric-source interface \[[12](#ref-OwnerQM),[16](#ref-ConsumerNaturality),[17](#ref-ConsumerCech)\]. From supplied unitary transitions and Hermitian connection, a subordinate partition constructs an isometric module embedding $`U`$ with $`p=UU^*`$. The finite size of this smooth matrix over the base does not make its section space finite. Writing
``` math
A_0=U^*dU,\qquad
 \Gamma=U(A-A_0)U^*,\qquad D_p=p\,d+\Gamma
```
preserves the actual supplied connection. Using $`p\,d`$ alone would instead substitute the Grassmann connection. The hidden twist cancels in its adjoint, giving an ordinary deformation complex, not an ordinary hidden fundamental. The modal lane flag is external to an irreducible stable gauge factor.

This construction makes the dictionary executable once its inputs exist. It does not select them. A changed presentation must transport the intrinsic retained subspace, not reuse an unrelated Fourier window. Exact restriction of a self-adjoint $`H`$ requires $`(1-P)HP=0`$ on compatible domains; otherwise the complementary resolvent contributes a Feshbach term. Consequently an isometric chain embedding alone does not transport adjoints or a continuum Hessian.

<a id="sec:geometric-consumers"></a>

## Global support, local transport and candidate rejection

The Cohesive owner supplies ordinary Fitting ideal sheaves for the twisted benchmark’s cohomology \[[13](#ref-OwnerCohesive),[21](#ref-ConsumerFitting)\]. Invertible line twists change minor generators by units, so support descends even when the source itself remains twisted. Its divisor class $`3H+3D_0`$ is auxiliary, not the physical $`9H+3D_0`$; generic corank three does not construct a spectral line. Neither support descent nor rank agreement trivializes the gerbe or supplies connection overlaps.

The flux owner supplies the complementary transport distinctions \[[14](#ref-OwnerFlux)\]. The completed original-Jacobian campaign gives exact polynomial reduction identities for the selected source \[[22](#ref-ConsumerGateOne)\]. This finite algebraic completion does not produce the global path or its integral marking. The completed three-cycle subsystem is independent but its affine coefficients are rational coboundaries, so it is non-detecting for the global question \[[26](#ref-ConsumerThreeCycle)\]. Independence is therefore not the same as detecting a source obstruction, and rational coboundary membership is not integral membership.

The positive-width local source chart and correlated lift are certified local progress, not a complete physical readout \[[27](#ref-ConsumerTube)\]. Conversely, the same-source B89 affine detector rejects that particular candidate from $`\beta_C=0`$, without selecting a replacement or proving that its integral obstruction has order two \[[28](#ref-ConsumerB89)\]. These examples belong in a typed dictionary because global support, local transport, detection and physical selection are different kinds of evidence.

#### A typed use of a negative result.

There is an important direction to the comparison. If a physical realization on the marked member would supply a unit signed matching, and the geometric and period orbit hypotheses of the flux audit \[[14](#ref-OwnerFlux)\] (working version 10) hold, the realization is excluded: a nonzero annihilating integer would have to be divisible by four. A candidate that merely supplies a multiple does not meet the premise. No converse existence result or exact order follows. This argument uses the map from the object to its boundary, not a match of its rank or selected characteristic numbers.

The same distinction prevents a different type error in *The Q79 Construction in Modal Triplet Theory*, manuscript 10. An instantaneous matrix element tests a vertex. The subtracted two-step response on one line tests propagation outside the retained intermediate space. A time-ordered transfer reconstructed from calibrated early and late maps tests a whole history. The three observables have different inputs, even if all are evaluated using the same two finite matrices. In particular a nonzero complement response is not a second gauge vertex.

<a id="sec:cohesive-consumers"></a>

## What cohesive and finite transfer add to the dictionary

For a supplied twisted perfect complex the Cohesive owner constructs an ordinary endomorphism differential graded algebra and, after a Hermitian choice on a compact boundaryless base, its elliptic Hodge operator \[[13](#ref-OwnerCohesive),[20](#ref-ConsumerCohesive)\]. Compact resolvent belongs to this global operator; a fiberwise Green operator may still diverge at a rank jump. This is a realizable mathematical model, not a physical visible–hidden source selected by the abstract dictionary.

The exact finite response contraction has nonzero transferred $`m_3,m_4`$, so its compressed product must be read together with its higher operations \[[23](#ref-ConsumerMThree),[24](#ref-ConsumerMFour)\]. A product-preserving source map commuting with inclusion, projection and homotopy transports the entire hierarchy by the transfer-tree argument \[[25](#ref-ConsumerAllArity)\]. Finite identities establish that conditional transport rule. They do not supply continuum domains, a selected physical action or interacting quantum vertices.

# Realization Contracts and Physical Selection

<div id="def:contract" class="definition">

**Definition 15** (Realization contract). A realization contract is a tuple
``` math
\mathfrak R=
 \left(
 \mathcal S,\mathcal C,\sim,\Phi,
 \mathcal E_{\mathrm{eq}},
 \mathcal B_{\partial},
 \mathcal D_{\mathrm{dyn}},
 \mathcal O_{\mathrm{obs}}
 \right),
```
where $`\mathcal S`$ is the typed abstract source, $`\mathcal C`$ is the candidate category, $`\sim`$ is the declared equivalence, $`\Phi`$ is the realization map, $`\mathcal E_{\mathrm{eq}}`$ is the equation inventory, $`\mathcal B_{\partial}`$ is the boundary/domain inventory, $`\mathcal D_{\mathrm{dyn}}`$ is the dynamics, and $`\mathcal O_{\mathrm{obs}}`$ is the observable map.

</div>

A purely mathematical realization may omit the final two rows, but then it must not be called a physical completion.

<div id="thm:nonunique" class="theorem">

**Theorem 16** (Nonuniqueness limits prediction). *Suppose two inequivalent realizations $`R_1,R_2\in\mathcal C/{\sim}`$ satisfy the same structural source data and all declared mathematical equations, but an observable has different values,
``` math
\mathcal O(R_1)\ne\mathcal O(R_2).
```
Then the structural source data do not predict $`\mathcal O`$.*

</div>

<div class="proof">

*Proof.* Both values are compatible with all premises. If the premises determined a unique value, the two values would have to agree. A selector, probability measure on realizations, or stronger source law is therefore required. ◻

</div>

This theorem states the principal limitation of the C-layer. Demonstrating many compatible realizations is useful for consistency and model discovery, but increases, rather than removes, underdetermination unless an independent selection law is supplied.

## A minimum realization certificate

Every claimed physical realization should report:

1.  source objects and source hashes;

2.  candidate category and equivalence relation;

3.  base, fibers, bundles, ranks, and transition functions;

4.  connections, domains, operator closures, and spectral assumptions;

5.  equations, boundary conditions, and anomaly inventory;

6.  the selector and every continuous or discrete primitive;

7.  dynamics, state space, probability law, and observable map;

8.  approximation errors, uncertainty transport, and held-out tests.

Missing rows define the theorem boundary; they are not filled by analogy.

# Relations to Standard Physical Formalisms

<div class="tabularx">

@P0.14P0.33Y@ Framework & Realization data that MTT can organize & Data not supplied by the dictionary alone
General relativity & Lorentzian base, frame/spin bundles, connection, curvature, local comparison field & Einstein–Hilbert or alternative action, stress tensor, field equations, hyperbolicity, normalization, and empirical solution.
Gauge theory and SM & Principal and associated bundles, representations, connections, finite projectors, anomaly tables & Selected continuum action, couplings, masses, RG transport, quantum state, and no-knob source values.
Quantum mechanics & Hilbert spaces, self-adjoint operators, spectral projectors, finite recorder models & State preparation and detector dynamics outside the closed canonical recorder domain; no universal apparatus extension is asserted.
Quantum field theory & Field bundles, local operators, classical BV complexes, finite representations & Selected renormalized quantum measure, nonperturbative completion, positivity, RG matching, and scattering/observable comparison.
String theory & Internal complex geometry, bundles, extended-carrier candidates, anomaly and duality contracts & Complete worldsheet action, GSO and analytic data, IR SCFT, selected physical bundle pair, and all-scale completion.

</div>

The complete q=79 worldsheet contract remains open. A two-parameter sweep of a one-dimensional carrier is only a surface; it is not a quantum worldsheet until the missing target, action, gauge, boundary, anomaly, quantization, and observable data are supplied.

# Quarantined and Retired Realizations

## Old explicit Iwasawa construction

The Iwasawa manifold is a valid and useful complex non-Kahler manifold. What is withdrawn is the older MTT-specific construction that asserted a selected stable bundle, coefficient-level physical anomaly cancellation, and normalized Yukawa output without the required source, stability, and same-branch certificates. Those old values are not evidence for the selected q=79 physical branch. Iwasawa may be used as an auxiliary mathematical test geometry only when every theorem is restated and verified on its own hypotheses.

## Literal Circle–Lens–Nil products

The literal manifold $`S^1\times L(3,1)\times\mathrm{Nil}_3`$ is seven-dimensional. It is not the six-dimensional $`X_6`$ in Definition [3.1](#def:product). The six-manifold $`L(3,1)\times\mathrm{Nil}_3`$ is also not the selected q=79 Fu–Yau topology; their global invariants differ. Circle–Lens–Nil remains useful as a filtration, operator profile, or parallel bundle schema, not as an automatic literal nesting of manifolds.

## Claims withdrawn from version 1

The following implications are explicitly withdrawn:

1.  no global reduced description $`\Rightarrow`$ no global coordinate chart;

2.  discrete survivors $`\Rightarrow`$ every observable has discrete spectrum;

3.  nil selection $`\Rightarrow`$ Hilbert space, projection measurement, or Born probability;

4.  saturation $`\Rightarrow`$ point carriers fail;

5.  saturation $`\Rightarrow`$ a one-dimensional carrier or worldsheet is forced;

6.  equivalent explanatory purpose $`\Rightarrow`$ a physical duality;

7.  circle, lens, and nil labels $`\Rightarrow`$ GR, QFT, or string theory is explained or selected.

Programs B4 and B5 provide the correct typed intersection and contract-relative saturation replacements.

# Current Realization Ledger

<div class="tabularx">

@Y P0.19P0.35@ Object & Status & Exact boundary
Canonical $`M_{10}=Y_4\times X_6`$ notation & Declared physical specialization & Not derived by the abstract triplet or the $`3\times3`$ component count.
Coordinate/bundle/operator/projector dictionary & Closed in this paper & Types and required comparison maps are explicit.
Joint coherent projector & Conditional theorem & Requires a common Hilbert space and strong commutation, or one total operator.
Discrete vertical spectrum & Conditional theorem & Requires compact resolvent or another explicit discreteness theorem.
Local spatial $`3+(1+2+3)`$ split & Exact & Flag-dependent component theorem; not global geometry.
Selected q=79 rank-$`1+2+3`$ carrier & Exact on selected finite carrier & Does not identify the local strain bundle.
Universal flat shared line and finite Hessian square & Exact finite theorem & Does not produce the physical nonzero-Chern HYM connection.
Physical visible-hidden bundle pair & Open: B.HS.01 & Hidden existence retained; selected visible bundle, common chamber and anomaly/Bianchi certificate required.
Continuum local-to-q79 intertwiner & Open: B.GEO.01 & Transition, metric, connection, derivative, operator, and Hessian rows required.
Selected rank-102 continuum execution & Open: B.OP.01 & Twenty-five physical blocks, kernel removal, inverse and radii bounds required.
Upper action and automorphism transfer & Open: B.ACTION.01 & One selected upper differential/action must reproduce the lower structures.
Canonical operational Born source & Closed on its declared domain & The one-anchor recorder result does not assert every apparatus context.
Complete q=79 worldsheet contract & Open: B.QG.01 & Target, action, analytic and quantum consistency data still required.

</div>

# Following a single datum through the dictionary

For a proposed physical reading of a sheet matrix, four questions have to be answered in order.

1.  Which matrices and tangent vectors are available? On the literal matched Hermitian source the centered diagonal and edge readings can lose rank even with three nonzero edges \[[33](#ref-QStrain)\]. The unrestricted support count is therefore not a certificate for a restricted source.

2.  Which field is varied? A common weak orbit spans a doublet, but the action can be defined on a larger domain. The stability criterion in \[[31](#ref-QScalar)\] tests precisely this difference.

3.  Which connection carries that field? A connection on each endpoint acts by a difference on a map. A common line cancels from that difference. The mechanical momentum need not equal the canonical momentum coupled to the gauge constraint \[[32](#ref-QAction)\].

4.  Which count is retained? In the repeated encounters of \[[30](#ref-QMotion)\] a projection inserted between two interactions can erase a return present with final projection only.

These are failure tests for proposed identifications. The same number of coordinates on two sides of an arrow in the dictionary answers none of them. A physical implementation has to supply the maps in one family and compare their composition on the states that are actually prepared.

# Conclusion

Program C now has one precise job: to prevent category mistakes while turning abstract MTT data into mathematical models. The canonical physical specialization is $`M_{10}=Y_4\times X_6`$. Coordinate factors contribute to the dimension of $`X_6`$; bundles carry representations; line bundles carry phase and holonomy; vertical operators act on sections; spectral projectors select modes; and the local spatial triplet is a representation-theoretic $`1+2+3`$ split of strain components.

Several concrete advances survive this discipline. The local $`3+(1+2+3)`$ decomposition is exact. Joint projectors and discrete spectra follow under standard, explicit operator hypotheses. The selected q=79 carrier has an exact global $`1+2+3`$ rank profile, and one universal flat shared line controls several finite pullbacks with their connection and holonomy retained.

The remaining difficulty is no longer hidden by notation. The same-source continuum intertwiner, common physical HYM endpoint with its selected visible bundle, executed continuum operator, upper action and complete worldsheet theory are independent obligations. Hidden projective HYM existence and canonical operational Born closure remain established. Broader apparatus extensions must be stated separately. Until a source law selects one full realization, nonuniqueness is a limit on physical predictivity, not evidence that every realization is physically equivalent.

# References

<a id="ref-A0"></a>

\[1\] P. Nero, *The Modal Triplet Theory Program A0: Typed Reduction and Structural Scope*, revised edition, 2026.

<a id="ref-B4"></a>

\[2\] P. Nero, *The Modal Triplet Theory Program B4: Typed Encoding Intersections and Conditional Rigidity*, revised edition, 2026.

<a id="ref-B5"></a>

\[3\] P. Nero, *The Modal Triplet Theory Program B5: Relative Saturation, Conditional Extended Carriers, and String-Like Realizations*, version 2, 2026.

<a id="ref-Foundations"></a>

\[4\] P. Nero, *Modal Triplet Theory: Foundations*, version 8, 2026.

<a id="ref-WorldInWorld"></a>

\[5\] P. Nero, *World-in-World Genesis: Local Comparison Geometry and a Globalization Program*, corrected fifth edition, 2026.

<a id="ref-Q79"></a>

\[6\] P. Nero, *Consolidated Exact $`\mathbb Z_{64}`$-to-$`q=79`$ Closure Theorem*, current exact authority packet, 2026.

<a id="ref-Kato"></a>

\[7\] T. Kato, *Perturbation Theory for Linear Operators*, Springer, 1995.

<a id="ref-ReedSimon"></a>

\[8\] M. Reed and B. Simon, *Methods of Modern Mathematical Physics IV: Analysis of Operators*, Academic Press, 1978.

<a id="ref-Husemoller"></a>

\[9\] D. Husemoller, *Fibre Bundles*, Springer, third edition, 1994.

<a id="ref-KobayashiNomizu"></a>

\[10\] S. Kobayashi and K. Nomizu, *Foundations of Differential Geometry, Volume I*, Wiley, 1963.

<a id="ref-FuYau"></a>

\[11\] J.-X. Fu and S.-T. Yau, The theory of superstring with flux on non-Kahler manifolds and the complex Monge–Ampere equation, *Journal of Differential Geometry* 78 (2008), 369–428.

<a id="ref-OwnerQM"></a>

\[12\] P. Nero, *Modal Triplet Theory and Nonrelativistic Quantum Mechanics: A Coherent-Sector Reconstruction and the Born-Source Boundary*, current corpus, geometric-source and canonical-recorder owner, 2026.

<a id="ref-OwnerCohesive"></a>

\[13\] P. Nero, *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows: From Nonlinear Defects to Tangent Semigroups, with the Physical-Action Boundary*, current corpus; structural identities retained from version 14, 2026.

<a id="ref-OwnerFlux"></a>

\[14\] P. Nero, *Auditing Heterotic Flux Compactifications on Iwasawa and Lens–Nil Geometries: Bundle Obstructions and a q=79 Fu–Yau Completion Contract*, current corpus, selected eta9 transport owner, 2026.

<a id="ref-OwnerHull"></a>

\[15\] P. Nero, *Modal Triplet Theory and the Hull–Strominger System: A Conditional Fixed-Point Correspondence and the q=79 Completion Boundary*, version 3, 2026.

<a id="ref-ConsumerNaturality"></a>

\[16\] P. Nero, Projective-module HYM naturality, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_projective_hym_naturality/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerCech"></a>

\[17\] P. Nero, Cech projector and connection compiler, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_cech_projector_compiler/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerStrain"></a>

\[18\] P. Nero, Intrinsic nonlinear spectral strain and shorted Hessian, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_spectral_strain_hessian/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerSupportStrain"></a>

\[19\] P. Nero, Support-stratified spectral strain and boundary cost, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_support_stratified_strain/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerCohesive"></a>

\[20\] P. Nero, Twisted cohesive superconnection and stratified Hodge package, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_cohesive_superconnection/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerFitting"></a>

\[21\] P. Nero, Global Fitting-sheaf descent, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_global_fitting_descent/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerGateOne"></a>

\[22\] P. Nero, Completed original-Jacobian Gate-1 campaign, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/eta9_gate1_campaign/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerMThree"></a>

\[23\] P. Nero, Finite response retract and transferred cubic operation, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_symmetric_response_retraction_transferred_m3_packet/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerMFour"></a>

\[24\] P. Nero, Transferred quartic operation and arity-four identity, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_symmetric_response_transferred_m4_packet/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerAllArity"></a>

\[25\] P. Nero, All-arity source-map naturality, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_all_arity_source_promotion_packet/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerThreeCycle"></a>

\[26\] P. Nero, Three-cycle independence and rational nondetection, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/eta9_three_cycle_b96_nondetection/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerTube"></a>

\[27\] P. Nero, Certified local source tube: hash-bound consolidation, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_eta9_local_source_tube_consolidation/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerB89"></a>

\[28\] P. Nero, Same-source B89 candidate rejection, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_eta9_b89_same_source_rejection/artifact.json), manifest f141a20e, 2026.

<a id="ref-ConsumerPhysicalResidual"></a>

\[29\] P. Nero, Physical residual and corrected twenty-five-block transfer mask, [frozen source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/unified_source_physical_residual_transfer/artifact.json), manifest f141a20e, 2026.

<a id="ref-QMotion"></a>

\[30\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 11 (2026). <https://doi.org/10.5281/zenodo.25507468>

<a id="ref-QScalar"></a>

\[31\] P. Nero, *Closure Geometry and a Regime-Local Ten-Dimensional Action Ansatz*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.19535591>

<a id="ref-QAction"></a>

\[32\] P. Nero, *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows: From Nonlinear Defects to Tangent Semigroups, with the Physical-Action Boundary*, Zenodo, version 25 (2026). <https://doi.org/10.5281/zenodo.25507211>

<a id="ref-QStrain"></a>

\[33\] P. Nero, *Closure-Strain Geometry: Local Normal Forms and Conditional Matter Encodings*, Zenodo, version 11 (2026). <https://doi.org/10.5281/zenodo.19535510>

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The finite arithmetic claim used by this paper is archived in the [curated results repository at commit `f141a20ea23c`](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7). The mapped authority/result identifier is `A11/q79_exact_theorem`. It is exact on the selected finite arithmetic and charge branch. Matching its rank profile to the local $`1+2+3`$ decomposition does not construct the open connection-preserving intertwiner, common physical HYM endpoint, continuum Hessian, or upper action. The contextual consumer citations above are bound to frozen artifacts in the same manifest, with their exact tiers and current manuscript owners. The associated review reads the source explanations and checks the frozen hashes; it does not independently replay the large symbolic, arithmetic or interval certificates. Older open labels are not current authority when a later scoped result has closed that question.
<!-- END MTT MANAGED COMPUTATIONAL EVIDENCE -->
