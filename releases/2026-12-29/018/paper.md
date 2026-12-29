---
abstract: |
  We extract the exact geometry of closure strain from earlier Standard-Model interpretations. For an invertible rank-three comparison field, polar or Iwasawa reduction removes three orientation directions and leaves six strain directions. With a selected orthonormal flag these split orthogonally into scalar, traceless-diagonal, and shear sectors of dimensions $`1+2+3`$. We give explicit projectors and a norm identity, explain the relation and distinction between symmetric shear and the Heisenberg nil algebra, and state precisely what a closure Hessian proves. In particular, Hessian positivity does not select a unique Higgs, three families, Standard Model charges, confinement, mixing, or CP violation. Those identifications require representation, connection, action, and source theorems. Current q79 and finite-algebra calculations are incorporated at their declared profile-equivalence tier, and the q79-side finite bridge is sharpened: one universal flat differential line commutes with the $`1+2+3`$ lane projectors and lifts the normalized Reynolds Hessian exactly. This closes connection/holonomy and Hessian naturality at finite-symbol tier. The same-source continuum intertwiner from the local strain normal form to the nonzero-Chern physical HYM carrier remains isolated and open. The selected internal TT co-shape support is explained separately: its helicity-two carrier and normalized internal eigenvalue are exact, while the physical stress-energy map and SI normalization are not supplied by them. The curved connection compiler and nonlinear spectral-strain shorting now replace the excluded linear root-space route, including the later support-stratified boundary law. Finite higher transfer is distinguished from both an analytic fixed-point theorem and a physical strain action. On a restricted Hermitian source the centered strain differential can lose rank at nonzero edges, and its right inverse becomes unbounded as the angular amplitude vanishes.
current_version: "v11"
date: 29 December 2026
generated_from_main_tex_sha256: 91bda360da7514080acf5f8af88a415fe6816f14cb9bcee53a0275acfedc9e0d
paper_id: closure-strain-geometry-local-normal-forms-and-conditio-b62ade60
release_state: edition
title: "Closure-Strain Geometry: Local Normal Forms and Conditional Matter Encodings"
author:
- Peter Nero
---

# Closure-Strain Geometry: Local Normal Forms and Conditional Matter Encodings

Peter Nero. 29 December 2026

## Abstract

We extract the exact geometry of closure strain from earlier Standard-Model interpretations. For an invertible rank-three comparison field, polar or Iwasawa reduction removes three orientation directions and leaves six strain directions. With a selected orthonormal flag these split orthogonally into scalar, traceless-diagonal, and shear sectors of dimensions $`1+2+3`$. We give explicit projectors and a norm identity, explain the relation and distinction between symmetric shear and the Heisenberg nil algebra, and state precisely what a closure Hessian proves. In particular, Hessian positivity does not select a unique Higgs, three families, Standard Model charges, confinement, mixing, or CP violation. Those identifications require representation, connection, action, and source theorems. Current q79 and finite-algebra calculations are incorporated at their declared profile-equivalence tier, and the q79-side finite bridge is sharpened: one universal flat differential line commutes with the $`1+2+3`$ lane projectors and lifts the normalized Reynolds Hessian exactly. This closes connection/holonomy and Hessian naturality at finite-symbol tier. The same-source continuum intertwiner from the local strain normal form to the nonzero-Chern physical HYM carrier remains isolated and open. The selected internal TT co-shape support is explained separately: its helicity-two carrier and normalized internal eigenvalue are exact, while the physical stress-energy map and SI normalization are not supplied by them. The curved connection compiler and nonlinear spectral-strain shorting now replace the excluded linear root-space route, including the later support-stratified boundary law. Finite higher transfer is distinguished from both an analytic fixed-point theorem and a physical strain action. On a restricted Hermitian source the centered strain differential can lose rank at nonzero edges, and its right inverse becomes unbounded as the angular amplitude vanishes.

# Revision note: Version 11

**Supersedes.** Version 10.

**Reason.** Full Hermitian rank counts do not directly apply to a matched subspace of variations.

**Resolution.** Calculate the differential of the centered diagonal and edge readings on the matched sheet source and bound the cost of inversion.

**Retained content.** The unrestricted symbol and its support strata are unchanged.

**Remaining boundary.** The obstruction concerns one pointwise identification, not all tensor sources or a spacetime metric.

# How to Read Closure Strain

Closure strain is best understood first as a local stiffness problem. The comparison field $`Q`$ measures how two rank-three frames differ. Polar decomposition removes the orientation part, and $`S=\log U`$ records the remaining deformation. A closure functional $`\mathcal J`$ then assigns a cost to perturbing that aligned state.

The paper has three distinct achievements:

1.  the local strain space has an exact flag-selected $`1+2+3`$ orthogonal normal form;

2.  the selected q79 target has an exact finite rank-$`1+2+3`$ carrier, shared line, and finite Hessian square; and

3.  the finite Standard Model construction realizes matter and scalar profiles at its declared profile tier.

These results are mutually compatible, but they become one derivation only after a same-source bundle, connection, metric, and operator intertwiner is constructed.

## Stiffness is not yet mass

For a finite model, write the quadratic action schematically as
``` math
\frac12\dot s^{T}K\dot s-\frac12s^{T}Hs.
```
The closure Hessian $`H`$ measures restoring cost. The physical squared frequencies or masses solve the generalized eigenvalue problem
``` math
Hv=m^2Kv.
```
Rescaling a field changes the matrix entries of both $`H`$ and $`K`$ while leaving the physical generalized eigenvalues unchanged. Consequently a positive entry of $`H`$, or even a positive eigenvalue computed with an arbitrary coordinate norm, is not yet a mass prediction.

The same distinction applies to particle names. A one-dimensional scalar strain block is a geometric representation. To call it the Higgs requires a complex weak doublet representation, a selected kinetic term and potential, symmetry breaking, and the renormalized pole map. The local dimension count only makes such an intertwiner possible.

## Argument map

Sections 2–6 establish the status, comparison, projector, Iwasawa, and Hessian geometry. Sections 7–10 state the independent Higgs, matter, family, Yukawa, mixing, and CP gates. Section 11 identifies what is already closed on the q79 target side and isolates the continuum source map still needed to join the local geometry to that target.

# Purpose and status

The paper proves a local normal form and organizes possible matter encodings. It does not derive the Standard Model from the normal form. We distinguish:

Local theorem.
Linear algebra and differential geometry following from the stated rank-three comparison field and selected flag.

Selected realization.
The q79 trace carrier and the finite $`\mathbb C\oplus\mathbb H\oplus M_3(\mathbb C)`$ branch supplied by independent packets.

Profile equivalence.
Reproduction of the embedded renormalized Standard Model using the declared one-shared-physical-primitive/profile standard.

Strict selection.
Derivation of the observed branch and numerical data without target-profile selection; this remains a stronger program.

# Comparison field and strain

Let $`TP,TI\to B`$ be oriented Euclidean rank-three bundles and let
``` math
Q=Q_{\rm WW}\in\Gamma(\operatorname{Hom}(TP,TI))
```
be invertible and orientation preserving on an admissible domain. In local orthonormal frames,
``` math
Q=RU,
 \qquad R\in SO(3),
 \qquad U=(Q^TQ)^{1/2}>0.
```

<div class="definition">

**Definition 1** (Logarithmic closure strain). The logarithmic strain is
``` math
S=\log U=\frac12\log(Q^TQ)
 \in\operatorname{Sym}(3,\mathbb R).
```
It is dimensionless. Any physical dimension assigned to a fluctuation of $`S`$ must come from a separately normalized action and field coordinate.

</div>

The nine local comparison components split as
``` math
\operatorname{Mat}(3,\mathbb R)
 =\mathfrak{so}(3)\oplus\operatorname{Sym}(3,\mathbb R),
 \qquad 9=3+6.
```
This is a local field-component decomposition, not a product decomposition of a manifold. Its orthogonality is the skew/symmetric split at the identity, not a claim that polar variations $`\Omega U`$ and $`\delta U`$ are orthogonal in the ambient Frobenius metric at an arbitrary $`U`$. The logarithmic strain has its own declared metric; transporting a cost to these coordinates requires its pullback, including the background-dependent derivative.

# Exact $`1+2+3`$ normal form

Choose an orthonormal flag. For $`S\in\operatorname{Sym}(3,\mathbb R)`$ write
``` math
\operatorname{Diag}(S)=\text{the diagonal matrix with the diagonal of }S
```
and define
``` math
P_{\rm sc}S=\frac{\operatorname{tr}S}{3}I_3,
 \qquad
 P_{\rm sh}S=\operatorname{Diag}(S)-P_{\rm sc}S,
 \qquad
 P_{\rm nil}S=S-\operatorname{Diag}(S).
```

<div class="theorem">

**Theorem 2** (Closure-strain projector theorem). *The three maps are self-adjoint orthogonal projectors for the Frobenius inner product. Their images have dimensions $`1,2,3`$, and
``` math
S=P_{\rm sc}S+P_{\rm sh}S+P_{\rm nil}S,
 \qquad
 \|S\|_F^2
 =\|P_{\rm sc}S\|_F^2
 +\|P_{\rm sh}S\|_F^2
 +\|P_{\rm nil}S\|_F^2.
```*

</div>

<div class="proof">

*Proof.* Record a symmetric matrix by $`(d,o)`$ with $`d=(S_{11},S_{22},S_{33})`$ and $`o=(S_{12},S_{13},S_{23})`$. Symmetry gives a unique inverse to this coordinate map. The Frobenius product of two such pairs is $`d\cdot d'+2o\cdot o'`$. Put $`m=(d_1+d_2+d_3)/3`$ and $`\mathbf u=(1,1,1)`$. The three outputs are
``` math
(m\mathbf u,0),\qquad (d-m\mathbf u,0),\qquad (0,o).
```
They add to the input. The first is fixed by taking the mean, the second has mean zero and the third has zero diagonal. Thus the three maps act as the identity on their own images and annihilate the others. The weighted product makes those images orthogonal, proving self-adjointness and the squared norm identity. The free coordinates for the three ranges are a scalar, a pair $`(a,b)`$ giving $`(a,b,-a-b)`$ on the diagonal, and an arbitrary off-diagonal triple. These parametrizations are injective and onto. ◻

</div>

<div class="remark">

*Remark 3* (Dependence on the flag). The trace line is canonical, but the split of the traceless five-dimensional sector into dimensions two and three depends on the selected flag. Under the full $`SO(3)`$ action the invariant decomposition is $`1+5`$. Therefore an MTT claim using $`1+2+3`$ must identify the operator or geometry selecting the flag.

</div>

# Iwasawa interpretation and the nil warning

For $`Q\in GL^+(3,\mathbb R)`$, QR/Iwasawa decomposition gives
``` math
Q=KAN,
 \qquad K\in SO(3),
```
where $`A`$ is positive diagonal and $`N`$ is upper unitriangular. Their dimensions are
``` math
\dim K=3,
 \qquad \dim A=3=1+2,
 \qquad \dim N=3.
```
The Lie algebra of $`N`$ consists of strictly upper-triangular matrices and is the three-dimensional Heisenberg nil algebra.

The symmetric off-diagonal space $`\operatorname{im}P_{\rm nil}`$ is also three-dimensional, but it is not itself that nil Lie algebra: symmetric off-diagonal matrices are not closed under commutators. The two spaces are linearly identified at a chosen background through the differential of the polar/Iwasawa coordinate change. A paper using the word “nil” must state whether it means the Heisenberg group, its Lie algebra, a symmetric shear coordinate, or a boundary/anchoring operator.

This resolves the valid core of the circle–lens–nil picture: it can describe a phase line, a finite/projective transport lane, and a triangular anchoring lane. It does not prove a literal nested or product topology.

# Closure cost and Hessian consequences

Let $`\mathcal J`$ be a $`C^3`$ gauge-invariant closure functional on a Sobolev neighborhood of an aligned configuration $`S_\ast`$, and suppose $`D\mathcal J(S_\ast)=0`$. Its quadratic variation on a gauge-fixed slice is
``` math
\mathcal J(S_\ast+s)
 =\mathcal J(S_\ast)
 +\frac12\langle s,Hs\rangle+R_3(s),
 \qquad |R_3(s)|\le C\|s\|^3.
```

<div class="theorem">

**Theorem 4** (What a positive strain Hessian proves). *If $`H`$ is self-adjoint and $`H\ge cI`$ on the six-dimensional strain slice for some $`c>0`$, then $`S_\ast`$ is a strict local minimum on that slice and all six quadratic strain directions have positive restoring cost. Positivity alone does not select one of the six directions as a physical scalar and does not identify any eigenvalue with a pole mass.*

</div>

<div class="proof">

*Proof.* Inside the Taylor neighborhood impose also $`C\|s\|<c/4`$. This holds near zero and yields
``` math
\mathcal J(S_\ast+s)-\mathcal J(S_\ast)
 \ge \bigl(c/2-C\|s\|\bigr)\|s\|^2
 \ge (c/4)\|s\|^2 .
```
This is strictly positive for every nonzero displacement in that neighborhood. The positive identity Hessian assigns equal cost to all unit directions, so positivity cannot select a unique one. Even for a fixed scalar stiffness $`c>0`$, any proposed $`m>0`$ can satisfy the generalized mass equation $`c=m^2 k`$ by taking the kinetic coefficient $`k=c/m^2`$. The kinetic and source data are independent requirements. ◻

</div>

If $`H`$ commutes with all three projectors, it has block form
``` math
H=H_{\rm sc}\oplus H_{\rm sh}\oplus H_{\rm nil}.
```
This block invariance is an additional theorem or symmetry assumption. A generic Hessian mixes the three selected sectors.

Even in the block-diagonal case, the spectrum answers a stability question before it answers a particle question. The eigenvectors must transform in the required gauge representations, survive the constraints, and be canonically normalized by the kinetic operator. Only then can an eigenvalue be transported to a pole observable.

# Conditional Higgs interpretation

The trace line $`\operatorname{im}P_{\rm sc}`$ supplies one local scalar coordinate. To identify it with a Higgs degree of freedom one must additionally prove:

1.  the selected finite representation is an $`SU(2)`$ complex doublet with the required hypercharge, rather than a real singlet strain coordinate;

2.  the alignment projector selects one rank-four real doublet module and removes or lifts all other scalar modules;

3.  the kinetic term is positive and canonically normalized;

4.  the potential has the required vacuum and symmetry-breaking orbit; and

5.  the renormalized pole observable follows after threshold and RG transport.

In the selected finite-algebra computation, the unrestricted real fluctuation space contains three rank-four scalar-doublet modules. The q79/proto-spinor alignment rule is represented by a rank-four projector that removes eight unwanted real scalar directions at the declared profile tier. This is a substantive downstream selection result. It is not implied by Hessian positivity, and its identification with the local trace line still needs the same-source intertwiner.

# Conditional matter and gauge encodings

The selected finite branch uses
``` math
\mathcal A_F=\mathbb C\oplus\mathbb H\oplus M_3(\mathbb C)
```
on an explicit three-family particle–antiparticle carrier. At the profile tier its finite Dirac operator satisfies the declared self-adjointness, grading, real-structure, order-zero, and order-one checks. The anomaly-free circle and the usual gauge quotient are recovered on that selected spectrum.

These results are downstream finite-algebra theorems. They do not follow from the dimensions $`1,2,3`$ alone. In particular:

- rank one does not by itself select hypercharge normalization;

- rank two does not by itself select weak chirality or a quaternionic real structure;

- rank three does not by itself select color representations or confinement; and

- three carrier lanes do not by themselves prove three fermion families.

The exact representation, bimodule, grading, real structure, and anomaly calculation must remain visible wherever Standard Model language is used.

# Families, quarks, and order of breakdown

The hypothesis that quarks represent a second-order closure breakdown can be encoded by assigning leptonic states to a first nontrivial quotient and quark states to an iterated or noncommuting response sector. To turn this into a theorem, one needs a filtration
``` math
0\subset F_1\subset F_2\subset\mathcal H_{\rm q79}
```
and a selected operator whose first response preserves $`F_1`$ while its second response reaches $`F_2/F_1`$. The construction must reproduce representation content and source values without using the observed quark/lepton distinction as the selector. The present normal form makes such a theorem well-typed but does not prove it.

Family multiplicity is similarly an index or monodromy problem, not a consequence of the number of strain blocks. The selected $`\mathbb Z_3`$ family/character factor and the gauge-rank flag must remain separate tensor factors.

# Yukawa magnitudes, mixing, and CP

A geometric Yukawa entry requires normalized zero modes and a trilinear functional, schematically
``` math
Y_{ijk}=\int_{X_6}
 \langle\psi_i,\mathcal K_H(\psi_j,h_k)\rangle\,\mathrm{vol}_{X_6}.
```
Its value depends on the selected connection, metrics, normalization, Higgs mode, and transport scheme. Complex phase can arise from common-circle holonomy, but the holonomy class and orientation branch must be selected before comparison with CKM or PMNS data.

The current repositories close charged Yukawa magnitudes, the finite matrix, CKM profile, electroweak rows, and precision transport at the adopted embedded renormalized-SM/one-shared-physical-primitive/profile standard. This means the constructed finite operator is capable of the required SM profile and passes its frozen certificates. It does not mean the six-dimensional strain normal form alone derives all measured values, nor does it close strict no-knob unique selection.

# The q79 connection problem

For the selected degree-three cover,
``` math
\mathcal H_{\rm q79}
 =L_{\rm shared}\otimes
 (\mathcal O\oplus\mathcal A_0\oplus\mathcal A),
 \qquad \operatorname{rank}=1+2+3.
```

On the q79 branch complement, the unique nontrivial map
``` math
h_{S_3}:S_3\to\mathbb Z_{64},
 \qquad h_{S_3}(\sigma)=32\,\epsilon(\sigma),
```
pulls the universal flat weight-one line over $`B_\nabla\mathbb Z_{64}`$ back to the SpinC determinant sign line for either admissible odd root. Denote this specified pullback by $`(L_{\rm sh},\nabla_{\rm sh})`$.

<div class="theorem">

**Theorem 5** (Closed q79 finite target square). *The same line $`L_{\rm sh}`$ tensors all three q79 lanes and its scalar holonomy commutes with their projectors. In the two-copy sheet/edge symbol take $`\kappa_{\rm fin}\ne 0`$ and use a two-plane with zero mean in each copy for the finite TT restriction. Then
``` math
P_{\rm Haar}=\frac1{6}\sum_{g\in S_3}\rho(g),
 \qquad
 H_{\rm fin}=\kappa_{\rm fin}(I-P_{\rm Haar})
```
satisfy
``` math
\operatorname{rank}P_{\rm Haar}=2,
 \qquad
 \operatorname{spec}(H_{\rm fin}/\kappa_{\rm fin})
 =\{0^{\times2},1^{\times4}\},
 \qquad H_{\rm TT}=\kappa_{\rm fin}I_2.
```
The lifted operator is exactly $`I_{L_{\rm sh}}\otimes H_{\rm fin}`$. Thus the q79 connection/holonomy line and finite Hessian square are closed without a dimensionless fit.*

</div>

<div class="proof">

*Proof.* At the parity value $`32\epsilon`$ the clock phase is $`(-1)^{r\epsilon}=(-1)^\epsilon`$. The same flat line acts by a scalar on every lane, and tensoring a sheet operator with the identity on the line commutes with this action. Label each edge by its opposite vertex. Averaging over the six permutations preserves the sum of each triple and equalizes its coordinates. This is the orthogonal projection onto two independent constants. Its complement acts as the identity on the four-dimensional mean-zero space. A proposed inclusion $`e`$ of the two polarization coordinates has $`H_{\rm fin} e=\kappa_{\rm fin} e`$ exactly when $`P_{\rm Haar} e=0`$, since the scale is nonzero. This test must be applied to the actual inclusion. The ranks alone leave many possible two-planes. ◻

</div>

This theorem closes the target-side finite square, not the physical bridge. The flat root-stack line cannot equal the nonzero-Chern physical HYM connection. Likewise, it supplies no map from the local world-in-world strain bundle.

What has been gained is a fixed codomain for the missing map. The target projectors, line action, and normalized finite Hessian no longer have to be guessed while constructing the intertwiner. The remaining task is to show that the physical continuum geometry emits those already fixed objects, not merely another rank-six model with a similar spectrum.

The local strain bundle has the same rank profile over a different scalar field. For a complex-linear identification, complexify the real strain bundle; alternatively supply a compatible real form of the q79 carrier. The candidate map in the first convention is
``` math
\mathfrak I:
 (\operatorname{im}P_{\rm sc}\oplus
 \operatorname{im}P_{\rm sh}\oplus
 \operatorname{im}P_{\rm nil})\otimes_{\mathbb R}\mathbb C
 \longrightarrow \mathcal H_{\rm q79}.
```

<div class="theorem">

**Theorem 6** (Requirements for a linear physical identification). *For the strong linear route compare locally invertible fiber maps over the same base, with regular local maps and inverses. Require consistency on overlaps and equality of all norms and polarized matrix elements of the declared operations against arbitrary test vectors. Require corresponding input domains for these operations. Then rank matching promotes to a same-source linear identification only if $`\mathfrak I`$ is a global bundle isomorphism and, on the selected domains,
``` math
\mathfrak I^*G_{\rm HYM}=G_{\rm strain},
 \qquad
 \mathfrak I\nabla^{\rm strain}=\nabla^{\rm HYM}\mathfrak I,
 \qquad
 \mathfrak I H_{\rm strain}=H_{\rm q79}\mathfrak I,
```
with analogous identities for the retarded and overlap kernels used to emit the finite source rows.*

</div>

<div class="proof">

*Proof.* Write the local comparisons in the actual fibers after the chart transitions have been applied. Equality on overlaps gives a single fiberwise linear bijection. The local inverses agree as well. The local maps and inverses give continuity on an open cover of each total space, and the same local argument gives smoothness when the charts are smooth.

Preservation of all norms gives equality of Hermitian products by polarization. For any operation with output $`a`$ and corresponding target output $`b`$, the test reads
``` math
\langle x,a\rangle=\langle\mathfrak I x,b\rangle
 \quad\text{for every }x.
```
It follows that $`\mathfrak I a-b`$ is orthogonal to the entire target fiber by surjectivity. Hence $`\mathfrak I a=b`$. For a connection take as inputs a section and tangent vector, comparing with the image section. For the Hessian, retarded operator and overlap maps take the declared admissible inputs. This gives the stated identities on those domains. Conversely the identities transport all these readings. A finite list of measured scalars need not separate vectors as the full test does. ◻

</div>

These conditions specify the strong linear route, not every possible effective reduction. In particular, the viable spectral-strain construction below is nonlinear and shorted. The closed finite target square survives; an excluded linear realization must not be revived merely to match it.

## A sharp cost for a linear strain comparison

Can parallelism fail by so little that a finite derivative term still identifies all six states at a branch? For the flat target there is an obstruction even if the ordinary strain frame is free to rotate. Throughout this test the Haar operator averages the permutation part. The total flat holonomy on the sign real form is the signed permutation on each of two triples. These are not the same operator.

<div class="theorem">

**Theorem 7** (Meridian cost). *Let $`\gamma`$ be a simple branch meridian of length $`\ell`$. Give the real source frame of rank three an arbitrary metric connection and its symmetric square the induced connection. On the target use the signed flat return just described. A single-valued absolutely continuous complex-linear isometry $`F`$ from the complexified symmetric source onto this target satisfies
``` math
\ell\int_\gamma\|\nabla_s F\|_{\rm HS}^2\,ds
 \ \ge\ 2[(\pi-\theta)^2+(\pi-2\theta)^2]
 =\frac{2\pi^2}{5}+10(\theta-3\pi/5)^2.
```
Here $`\theta\in[0,\pi]`$ is the rotation angle of the real source transport, negating an improper transport before taking the angle. The first inequality is sharp on a single loop for every $`\theta`$.*

</div>

<div class="proof">

*Proof.* Negation does not change the symmetric square $`A`$. In parallel frames $`F(\ell)=B^{-1}F(0)A`$, where $`B`$ has four negative and two positive directions. Compress $`(A+A^*)/2`$ to $`F(0)^{-1}\ker(B+I)`$. Choose an orthonormal basis $`x_i`$ of eigenvectors there with increasing eigenvalues $`\mu_i`$. The real parts of the endpoint inner products of $`F(s)x_i`$ are $`-\mu_i`$. The distance on the real unit sphere in the underlying Euclidean space is $`\arccos(-\mu_i)`$. Cauchy–Schwarz along the four columns gives
``` math
\ell\int_\gamma\|\nabla_s F\|_{\rm HS}^2\,ds
 \ge \sum_{i=1}^{4}\arccos(-\mu_i)^2 .
```
The six eigenvalues before compression are two each of $`1,\cos\theta,\cos 2\theta`$: the fixed axial and planar traces, the two axial cross terms and the traceless planar block. The lowest four bound the corresponding compressed eigenvalues from below by the minimum principle. Since $`\mu\mapsto\arccos(-\mu)^2`$ increases, this proves the formula. For equality, map the two fixed tensors to the positive target and the rotation planes to the negative target. On the latter planes follow the shortest constant-speed rotations required by the endpoint condition. ◻

</div>

For a source returning by the oriented sheet transposition the bound is $`2\pi^2`$. For a smoothly extending source $`\theta\to0`$ and it tends to $`4\pi^2`$. In either case, and even for arbitrary source rotations, the angular part of the unweighted derivative energy diverges near a smooth branch patch. Indeed a normal circle of radius $`r`$ has length $`2\pi r(1+O(r))`$. In a smooth positive metric, integrate the angular bound first and then integrate $`dr`$ and the area of a compact branch patch of positive area. The general lower coefficient of $`\log(r_0/r)`$ per unit area is at least $`\pi/5`$ with the norm displayed above.

#### An exact test of the relative phase.

Allow a single flat scalar character $`\chi`$ multiplying the source. Finite derivative energy now requires that $`\chi(\gamma)A`$ and $`B`$ can have identical spectra for some limiting rotation. Otherwise the continuous endpoint mismatch $`\|B^{-1}F(0)\chi(\gamma)A-F(0)\|_{\rm HS}`$ has a positive minimum over the compact unitary and rotation groups. The same logarithmic divergence follows from the endpoint distance. The two fixed tensors force $`\chi(\gamma)=\pm1`$. The positive choice was just excluded. The negative choice matches only for $`\theta=\pi`$, since $`A`$ must then have four positive and two negative eigenvalues. The meridian generates the abelianization $`\mathbb Z/54`$ on the marked complement, so the unique possible character is the existing sheet sign. It suffices in the matched permutation frame: take diagonal entries and $`\sqrt2`$ times the opposite off-diagonal entries and tensor this isometry by the sign. For a smooth extending source even this phase is insufficient.

The test uses the derivative of an actual isometry, not a pure curvature term or a cost on its induced conjugation action. It does not apply if only relations are compared, if rank or coercivity is lost at the branch, or if the target connection changes. It is not a derivation of the physical kinetic term.

## Curved geometry and the nonlinear strain shadow

The QM owner describes the physical continuum target using a covariant projective module, retaining its connection and domain data \[[1](#ref-QMGeometry),[4](#ref-FrozenProjective),[5](#ref-FrozenCech)\]. A smooth finite matrix projector $`p(x)`$ still has infinitely many possible base modes. Its explicit Čech realization carries a correction $`\Gamma`$ to the Grassmann connection; forgetting $`\Gamma`$ generally changes the supplied physical connection. Naturality transports the actual connection, curvature, metric and spectral windows together. It does not make a chosen raw Fourier window reducing. The CLN ranks describe a local, auxiliary or filtrational carrier, not $`S^1\times\mathrm{Lens}\times\mathrm{Nil}`$ as the global q79 topology. An external flag is not a parallel subbundle inserted into an irreducible physical HYM connection.

<span id="sec:consumer-strain" label="sec:consumer-strain"></span> The physical relative-phase action on $`\operatorname{Herm}(3)`$ excludes the old stable linear rank-six root-space identification: its $`S_3`$ character is $`(6,0,0)`$, whereas the diagonal/edge carrier has character $`(6,2,0)`$. The replacement is the nonlinear map
``` math
\Phi(X)=(d_0,d_1,d_2,|z_{12}|^2,|z_{20}|^2,|z_{01}|^2),
```
where $`d_i`$ are the diagonal entries and $`z_e`$ the cyclic off-diagonal entries. The full relative-phase quotient also retains $`t=z_{12}z_{20}z_{01}`$, with $`|t|^2=\prod_e|z_e|^2`$; it is generically seven-dimensional. Thus the six displayed coordinates are a strain shadow that discards the triangle phase, not the entire quotient \[[6](#ref-FrozenStrain)\].

If $`J=D\Phi`$ and $`G_Q`$ is the reduced Green of a positive source Hessian on its harmonic complement, minimizing source cost at fixed strain gives $`H_{\rm eff}=(JG_QJ^*)^{-1}`$ where the reduced covariance is invertible. For example, observing only TT strain means using $`J_{\rm TT}=P_{\rm TT}J`$ in this formula. Inverting the full covariance and then projecting generally gives a different operator. Under a supplied same-source $`S_3\times C_4`$ action preserving domains and $`G_Q`$, fixing or transporting the background, and intertwining $`J`$ with $`J_{DE}`$, the two equivalent TT copies acquire the scalar Reynolds shape. The symmetry lift and overall action scale are not selected by this conditional implication.

The later support-stratified theorem covers the global cone $`\mathbb R^3\times[0,\infty)^3`$ \[[7](#ref-FrozenSupport)\]. With support $`S`$, $`\operatorname{rank}D\Phi=3+|S|`$. A zero edge first appears as $`|\delta z_e|^2`$, so its source quadratic cost is degree one in the normal strain coordinate. Tangential shorting remains valid, but no ordinary full six-dimensional boundary Hessian exists; a pseudoinverse does not invent those missing normal directions. Rank-six surjectivity or the required local $`C_4`$ derivative forces the regular all-nonzero-edge stratum. Global regularity therefore is not an additional independent physical input once that contract holds. The selected endpoint, reduced Green and physical symmetry lift remain separate obligations. $`J_{DE}`$ is a tangent operation, not an automorphism of the entire orthant.

## Finite transfer is not a physical strain action

Cohesive Closure Repair owns the exact symmetric Weyl transfer \[[2](#ref-CohesiveCurrent),[8](#ref-FrozenMThree),[9](#ref-FrozenMFour),[10](#ref-FrozenHigher),[11](#ref-FrozenNaturality)\]. Its 144-dimensional DGA retracts to the old 36-dimensional complex together with a twelve-dimensional higher-jet harmonic ideal. The resulting 48-dimensional target is not a minimal model: its differential is nonzero, and its nonassociative binary product is accompanied by nonzero higher operations. The complete $`m_3`$ and $`m_4`$ results are refined by a proved nonzero family at every arity, not by a complete table from $`m_5`$ onward. Contraction-preserving source maps transport all arities by the tree formula; finite probes alone would not prove that conclusion. None of these operations is a physical interaction vertex without the selected action and continuum comparison. Fixed Points I remains the owner of the analytic existence and contraction gates: applying them here still requires a selected operator, invariant complete domain, and the relevant gap, derivative and resolvent bounds \[[3](#ref-FixedPointsCurrent)\]. The finite transfer supplies none of those physical inputs by itself.

## Cost pullback does not imply operator transport

The preceding conditions are stronger than agreement of a restricted quadratic cost. For an elementary example take
``` math
Ux=(x,0),\qquad
 H_c=\begin{pmatrix}1&1\\1&2\end{pmatrix},\qquad H_f=(1).
```
Here $`H_c`$ is positive definite and $`U^*H_cU=H_f`$, so the cost pulls back exactly. Nevertheless $`H_cUx=(x,x)`$ whereas $`UH_fx=(x,0)`$: the selected range is not invariant. Even exact intertwining on one invariant subspace does not exclude additional zero modes in an unrepresented orthogonal subspace. These are bounded linear-algebra illustrations of the interface, not new physical models.

The Proto-Spinor paper, version 8, explains the source-owned overlap-polar construction and its domain, scale, leakage and complement conditions \[[17](#ref-ProtoSpinorCurrent)\]. Those conditions are what allow finite Hessian information to be transported; agreement of dimensions or positive repair cost is insufficient. A positive repair functional also must not be substituted for a physical signed action.

## What the exact internal TT support supplies

The frozen GR/QG source addresses a different but compatible question: which internal directions can couple to the physical transverse-traceless (TT) quotient on the selected exact branch? That quotient is the real two-plane of plus and cross polarizations. A rotation of the transverse frame acts with twice its angle. In the central-circle regular carrier $`\mathbb C[\mathbb Z_{64}]`$, the corresponding real plane is spanned by the cosine and sine modes $`c_2,s_2`$, equivalently the conjugate characters $`k=2,62`$. Selecting the exact $`d_*`$ branch fixes the internal carrier; it does not select an SI length or an arbitrary direction inside the strain flag \[[16](#ref-FrozenTT)\].

The source’s proof chain first accepts the selected core co-shape as $`B_0^*P_{\rm TT}=U_{\rm TT}C`$, where $`C`$ is an invertible change of TT basis and inner-product normalization. Its canonical value is $`I_2`$, not a physical fit parameter. The finite support calculation supplies rank two, zero leakage and same-angle central-shift intertwining. The selected proper-time factorization then transports this core support to the dressed map. With these premises the exact conclusion is
``` math
\Pi_{\rm exact64}B^*P_{\rm TT}=B^*P_{\rm TT},\qquad
 \operatorname{supp}(J_{\rm TT})
 =|d_*\rangle\otimes\operatorname{span}_{\mathbb R}\{c_2,s_2\}.
```
The branch tower supplies $`\lambda_{{\rm GR},{\rm TT}}=15`$ in normalized internal units. This is the accepted scoped source theorem, not an independent verification inferred from boolean certificate fields.

There are two important type distinctions. First, this helicity-two support is not the whole six-dimensional closure-strain space or its selected three-dimensional shear sector. A relation requires the physical source map, not matching ranks. Second, the value $`15`$ is not automatically the $`\kappa`$ in the finite q79 repair Hessian, a graviton mass, Newton’s constant, or a Planck scale. The full physical stress-energy response and dimensionful normalization remain separate. Globally the external helicity bundle over momentum directions must also remain distinct from the internal flat shared line. The internal support result is retained exactly; these qualifications identify its consumers rather than downgrading it.

## Three different uses of a pair of directions

The two phase probes in the positive Hermitian comparison of *Closure Geometry*, working version 11, are transverse to a common diagonal trajectory. In that calculation their shared Hessian entry is
``` math
6\kappa+3a/8+c/4-\rho,\qquad
 \rho=\langle v,Gv\rangle ,
```
where $`G`$ is the real energy Hessian and $`a,c`$ weight the phase and shift terms. This is a curvature of a constrained energy at a specified preparation. It changes along the trajectory. It is not the fixed branch eigenvalue $`15`$ above.

Likewise the two fast coordinates in *Resonant Transfer* are tested with a kinetic form at a displaced equilibrium. The transfer fraction is an energy ratio in that model. It does not specify which stress a metric variation would see. Identifying either pair with a plane of the local strain carrier requires a map preserving the declared transformations and kinetic units. Identifying its image with a physical transverse-traceless response also requires that variation to survive the gauge quotient. A two-dimensional match of vector spaces alone meets neither requirement.

# Status ledger

<div class="center">

| Object | Status | Meaning |
|:---|:---|:---|
| $`9=3+6`$ comparison split | proved | local orientation/strain decomposition |
| $`6=1+2+3`$ strain split | proved with flag | exact orthogonal projectors |
| Iwasawa $`SO(3)AN`$ dimensions | proved | local/group normal form |
| q79 trace-split rank carrier | selected theorem | global rank $`1+2+3`$ carrier |
| q79 shared line and finite Hessian | proved at finite-symbol tier | connection, holonomy, projector, and Hessian square |
| Internal TT co-shape support | exact on selected branch | helicity-two support; internal eigenvalue $`15`$, not SI normalization |
| Finite SM algebra and profile operator | closed at declared profile tier | embedded renormalized-SM equivalence |
| Unique Higgs from Hessian | not a theorem | requires representation and alignment source |
| Three families from three lanes | not a theorem | requires index/monodromy source |
| Local strain–q79 identification | conditional/open | nonlinear shadow exact; physical endpoint, Green and symmetry lift required |
| Strict no-knob value selection | stronger upgrade | not claimed here |

</div>

# A loss of rank on a restricted sheet source

The full Hermitian symbol allows independent variations that a particular physical source might not supply. Test the literal sheet assignment in the rotating comparison of \[[18](#ref-QMotion)\]. Write $`e=(1,1,1)^t`$, $`Q=I-ee^t/3`$, $`d_i=X_{ii}`$ and $`X_{jk}=r_i+i s_i`$ for the cyclic opposite edges. The restricted real source has $`D=Qd,\ r=he+D,\ Qs=s`$, with $`h`$ real. The edge intensities are $`E_i=r_i^2+s_i^2`$. Products of triples below are componentwise. On this source
``` math
QE-2hD-Q(D^2)=Q(s^2),\qquad
      \|2Q(s\,\delta s)\|^2
       =\tfrac23\|s\|^2\|\delta s\|^2 .
```
The second identity follows by replacing the last coordinates of both centered triples by the negatives of the sums of the other two. The residual calibrated with $`h`$ cannot tell $`s`$ from $`-s`$.

The differential $`J`$ of the centered pair $`(D,QE)`$ sends a variation to
``` math
\big(\delta D,\ K\delta D+2D\,\delta h+2Q(s\,\delta s)\big),
 \qquad K=2hI+2Q\operatorname{diag}(D)|_{e^\perp}.
```
It has rank four when $`s\ne0`$, three when $`s=0,D\ne0`$, and two when both vanish. The diagonal mean is free to correct the tangent norm constraint when $`\operatorname{tr}X>0`$. All three edges can be nonzero at either deficient rank.

There is a quantitative obstruction even before a zero is reached. Choose a centered unit vector $`\xi\perp D`$. The target covector $`(-K^*\xi,\xi)`$ has norm at least one. Its pullback sees only the last term. Using $`2\|\delta s\|^2\le\|\delta X\|_{\rm HS}^2`$ and $`|w|^2=2\|s\|^2`$, the pullback norm is at most $`|w|/\sqrt6`$. Hence every right inverse at a regular point has norm at least $`\sqrt6/|w|`$. Near a transverse zero of a complex amplitude the square of this bound is not locally integrable in the two normal coordinates with a smooth positive volume. A different relative phase reference can change this particular rank test. It has to be justified as a different source comparison, not presented as a simultaneous change of coordinates on the old one. This calculation does not test a derivative observable or a different Sobolev norm.

# Conclusion

Closure-strain geometry supplies a useful and exact six-dimensional local normal form. Its real achievement is the explicit $`1+2+3`$ decomposition and its compatibility target with the selected q79 carrier. The target is now stronger than a rank match: its common flat differential line and normalized finite Hessian square are exact. Standard Model organization becomes credible only when the finite representation and source packets are cited at their actual tier. The paper therefore replaces broad inevitability claims with one concrete bridge theorem capable of promoting the local geometry into the already executed numerical branch.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The following earlier capsule is retained as provenance, not as a current count of open obligations. New contextual imports use the immutable frozen citations in the bibliography and the boundaries stated in this revision. The local closure-strain decomposition is proved in the paper. The selected q=79, finite-matrix, anomaly, HYM, and internal TT rows provide concrete realizations or compatibility checks; they do not turn the conditional matter interpretation into a source theorem. The remaining Standard Model packets are corpus-state context.

The referenced rows are frozen to the curated results repository state identified below. Hashes are grouped in eight-character blocks for line breaking.

> **Repository:** <https://github.com/PeterNero/mtt-results-repro>
> **Commit:** `31247ebb 5c22f3fb b5443024 365433c6 ee0bff4a`
> **Manifest:**
> **Manifest SHA-256:**
> `fb399689 60b00584 631dbf53 1a708e18`
> `ef928d6b 6d935119 c185d7f6 32b1e7cd`

Tier labels are quoted verbatim from that manifest. A row used directly supports only the specific computational statement identified above; a corpus-state cross-check does not prove this paper’s local theorems; and an open row is evidence of an unresolved obligation, never of closure.
<!-- END MTT MANAGED COMPUTATIONAL EVIDENCE -->

#### Rows used directly in this paper.

- (*derived exact*).

  E6 Qpsi matter/exotic QCD anomaly cancellation audit.

- (*derived exact*).

  Exact-branch internal TT support certificate; physical normalization remains open.

- (*numeric certified*).

  Weighted-theta Fourier-tail and Wiener contraction certificate.

- (*derived exact*).

  Executable q=79 exact-branch audit.

- (*derived exact*).

  CRT q=79 theorem on the selected exact branch.

- (*derived exact*).

  Sparse 27x27 qutrit-Weyl left-action realization.

#### Corpus-state cross-checks.

- (*profile replay*).

  Versioned Yu, Yd, Ye and lambda_H profile packet.

- (*numeric certified*).

  Three selected CKM profile rows and uncertainty comparison.

- (*profile replay*).

  Current non-looping global status and source-certificate map.

- (*derived exact*).

  Promoted direct K_threshold.Omega_H.lambda row.

- (*profile replay*).

  Twelve-obligation embedded renormalized-SM equivalence audit.

- (*profile replay*).

  Measured two-splitting neutrino profile, masses and Dirac Yukawa rows.

- (*profile replay*).

  Fifteen measured source coordinates, Jacobian and covariance transport.

- (*profile replay*).

  Eight-coordinate SMDR output with positive-definite 8x8 covariance.

- (*derived exact*).

  Promoted P_EW source row at the declared one-shared-primitive standard.

#### Open boundary (not evidence of closure).

- (*open*).

  Current 2/9 strict no-knob upgrade ledger.

No imported row changes theorem ownership or promotes a neighboring claim: all local statements retain their stated hypotheses, domains, and limitations.

# References

<a id="ref-QMGeometry"></a>

\[1\] P. Nero, *Modal Triplet Theory: From MTT to Quantum Mechanics*, projective HYM, Čech compiler, spectral-strain and support-stratification sections, current owner manuscript, 2026.

<a id="ref-CohesiveCurrent"></a>

\[2\] P. Nero, *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows*, version 14, response-retract and all-arity source-map sections, 2026. The structural results are retained in the additive successor.

<a id="ref-FixedPointsCurrent"></a>

\[3\] P. Nero, *Fixed Points I: Projected Fixed Points, Equilibria, and Noncompact Domains in Modal Triplet Theory*, current analytic owner manuscript, 2026.

<a id="ref-FrozenProjective"></a>

\[4\] P. Nero, [Covariant projective-module HYM naturality](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_projective_hym_naturality/artifact.json), frozen result, 2026.

<a id="ref-FrozenCech"></a>

\[5\] P. Nero, [Explicit curved connection compiler](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_cech_projector_compiler/artifact.json), frozen result, 2026.

<a id="ref-FrozenStrain"></a>

\[6\] P. Nero, [Intrinsic spectral-strain quotient and shorted Hessian](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_spectral_strain_hessian/artifact.json), frozen result, 2026.

<a id="ref-FrozenSupport"></a>

\[7\] P. Nero, [Global support-stratified strain and boundary-Hessian exclusion](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_support_stratified_strain/artifact.json), frozen result, 2026.

<a id="ref-FrozenMThree"></a>

\[8\] P. Nero, [Symmetric response retract and transferred ternary operation](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_symmetric_response_retraction_transferred_m3_packet/artifact.json), frozen result, 2026.

<a id="ref-FrozenMFour"></a>

\[9\] P. Nero, [Transferred quaternary operation and arity-four coherence](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_symmetric_response_transferred_m4_packet/artifact.json), frozen result, 2026.

<a id="ref-FrozenHigher"></a>

\[10\] P. Nero, [Higher-jet support and all-arity nontruncation](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_higher_transfer_jet_filtration_and_m5_feasibility_packet/artifact.json), frozen result, 2026.

<a id="ref-FrozenNaturality"></a>

\[11\] P. Nero, [All-arity contraction-morphism naturality](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_all_arity_source_promotion_packet/artifact.json), frozen result, 2026.

<a id="ref-Helgason"></a>

\[12\] S. Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces*, Academic Press, 1978.

<a id="ref-Connes"></a>

\[13\] A. Connes, *Noncommutative Geometry*, Academic Press, 1994.

<a id="ref-MTTSM"></a>

\[14\] P. Nero, *MTT Current True SM Closure Consolidated Ledger*, internal theorem and verification packet, 2026.

<a id="ref-SharedLine"></a>

\[15\] P. Nero, *q79 Universal Shared Differential Line and Finite-Operator Intertwiner*, executable theorem packet, 2026.

<a id="ref-FrozenTT"></a>

\[16\] P. Nero, [GR TT Support Final Theorem](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/gr_tt_support/artifact.json), frozen exact-branch result, 2026. The version 8 contextual import uses this immutable snapshot; the older managed evidence snapshot above remains an earlier reference.

<a id="ref-ProtoSpinorCurrent"></a>

\[17\] P. Nero, *The Proto-Spinor: Conditional Spinorial Closure and the q79 Interface*, version 8, 2026, sections on finite operators and the continuum construction. Owner exposition of the frozen FSB.03a–e results.

<a id="ref-QMotion"></a>

\[18\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 11 (2026). <https://doi.org/10.5281/zenodo.25507468>
