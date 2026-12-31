---
abstract: |
  The current Modal Triplet Theory corpus supports a precise but limited curved-spacetime quantum-field-theory result. On the selected globally hyperbolic framed q79 representative, a global coframe and parallel rank-six carrier define a zero-order-free twisted massless Dirac operator. Standard algebraic QFT then yields an even CAR observable net with locality, covariance, the time-slice property, and a nonempty positive Hadamard state space, together with the exact finite coherent/complement component map. These conclusions use independent QFT theorems; they are not derived from projection alone. At nonzero interaction, the selected carrier has a classical BV master-action and formal perturbative QME/equicausal construction, while a physical nonperturbative gauge-BRST C-star net, selected state, renormalization-group matching, and observable uncertainty packet remain open. The paper also separates Hadamard regularity from unitary implementability, and treats the semiclassical Einstein equation and FRW particle production as conditional applications. This establishes a selected free local QFT source and a formal interacting bridge, not a first-principles derivation of full interacting QFT from finite projection. For Dirac evolution in smooth external fields on a flat slab we show that a local isometric comparison matching the indicated two-point singularities must intertwine the odd mass and spatial connection.
current_version: "v8"
date: 31 December 2026
generated_from_main_tex_sha256: c6107495315892c3b2dd38ddbdd7a60cc112cb369a63031afd806e15cb283bc0
paper_id: modal-triplet-theory-from-mtt-to-quantum-field-theory-o-fd17e8ba
release_state: edition
title: "Modal Triplet Theory and Quantum Field Theory on Curved Spacetime: A Selected Free CAR Net and the Interacting Reconstruction Boundary"
author:
- Peter Nero
---

# Modal Triplet Theory and Quantum Field Theory on Curved Spacetime: A Selected Free CAR Net and the Interacting Reconstruction Boundary

Peter Nero. 31 December 2026

## Abstract

The current Modal Triplet Theory corpus supports a precise but limited curved-spacetime quantum-field-theory result. On the selected globally hyperbolic framed q79 representative, a global coframe and parallel rank-six carrier define a zero-order-free twisted massless Dirac operator. Standard algebraic QFT then yields an even CAR observable net with locality, covariance, the time-slice property, and a nonempty positive Hadamard state space, together with the exact finite coherent/complement component map. These conclusions use independent QFT theorems; they are not derived from projection alone. At nonzero interaction, the selected carrier has a classical BV master-action and formal perturbative QME/equicausal construction, while a physical nonperturbative gauge-BRST C-star net, selected state, renormalization-group matching, and observable uncertainty packet remain open. The paper also separates Hadamard regularity from unitary implementability, and treats the semiclassical Einstein equation and FRW particle production as conditional applications. This establishes a selected free local QFT source and a formal interacting bridge, not a first-principles derivation of full interacting QFT from finite projection. For Dirac evolution in smooth external fields on a flat slab we show that a local isometric comparison matching the indicated two-point singularities must intertwine the odd mass and spatial connection.

# Revision note: Version 8

**Supersedes.** Version 7.

**Reason.** The known parallel free projection does not determine the comparison for an odd interaction.

**Resolution.** Test the leading two opposite-frequency coefficients of local Cauchy fields on a flat slab.

**Retained content.** The selected massless CAR net and the conditional interacting bridge keep their respective scopes.

**Remaining boundary.** A smooth pointwise field isometry matching the specified local singularities is an additional physical hypothesis.

# What is being constructed

Quantum field theory on curved spacetime is not one Hilbert space with a preferred vacuum. Its local formulation assigns algebras of observables to spacetime regions and controls states by microlocal singularity conditions \[[7](#ref-Wald),[8](#ref-Radzikowski),[9](#ref-BFV)\].

The MTT construction must therefore provide a typed chain:
``` math
\begin{gathered}
\text{selected geometry and bundle}
\longrightarrow
\text{Green-hyperbolic field operator}\\
\downarrow\\
\text{classical solution/propagator space}
\longrightarrow
\text{CCR or CAR algebra and local net}\\
\downarrow\\
\text{physical states and observables}.
\end{gathered}
```
Projection can enter several arrows, but it does not replace any of them.

## Four plus six dimensions

The physical Lorentzian spacetime is denoted $`(Y_4,g)`$, assumed globally hyperbolic. The internal compactification candidate is denoted $`X_6`$, on the selected q79 Fu–Yau branch. At a simple reduction tier one may use $`Y_4\times X_6`$; a nontrivial fibration requires additional gluing data.

The shared circle is phase-bundle data within the selected geometry. It is not a fifth spacetime coordinate and is not Lorentzian time. Internal projectors act on internal or finite carrier factors unless a proved intertwiner transports them to a spacetime operator.

# Independent QFT ingredients

Let $`E\to Y_4`$ be a vector bundle and
``` math
P:\Gamma(E)\to\Gamma(E)
```
a normally hyperbolic or Green-hyperbolic field operator. Advanced and retarded Green operators $`G^\pm`$ satisfy
``` math
PG^\pm f=f=G^\pm Pf,
 \qquad
 \operatorname{supp}(G^\pm f)\subseteq J^\pm(\operatorname{supp}f).
```
Their difference $`G=G^- -G^+`$ determines the classical causal commutator or anticommutator form.

For bosons, canonical commutation relations require a symplectic solution space. For fermions, canonical anticommutation relations require the appropriate Hermitian form and charge conjugation structure. These quantization functors are standard mathematical inputs, not consequences of a Gaussian expansion or of choosing a coherent subspace.

## Local net axioms

For each suitable open region $`O\subset Y_4`$, an algebraic QFT net assigns $`\mathcal A(O)`$. The principal properties used here are:

**Isotony** $`O_1\subset O_2`$ implies $`\A(O_1)\subset\A(O_2)`$.

**Einstein causality** Spacelike separated observable algebras commute (or graded-commute before taking the even observable subalgebra).

**Time slice** A region containing a Cauchy surface generates the full algebra.

**Local covariance** Causal isometric embeddings induce compatible algebra morphisms.

These properties follow from the support and covariance structure of the chosen operator and quantization functor under standard hypotheses \[[9](#ref-BFV),[12](#ref-BarGinouxPfaeffle)\]. They are not automatic for an arbitrary nonlocal filter.

# The selected free MTT source

The current q79 research ledger closes the following source statement on a selected globally hyperbolic framed representative:

- the global coframe and parallel rank-six carrier define a zero-order-free twisted massless Dirac operator $`\mathcal D_{\mathrm{q79}}`$;

- the corresponding even CAR observable net satisfies locality, covariance, and the time-slice property;

- its positive Hadamard state space is nonempty;

- the finite $`P_{\mathrm{Haar}}/Q`$ component map is exact.

This result is imported from the selected QFT source certificate; the present paper explains its meaning and boundaries.

<div id="thm:car" class="theorem">

**Theorem 1** (Conditional free CAR reconstruction). *Let $`(Y_4,g)`$ be globally hyperbolic and spin, let $`E\to Y_4`$ carry the required Hermitian and charge-conjugation data, and let $`\mathcal D`$ be a formally self-adjoint Green-hyperbolic Dirac-type operator. Use admissible spin embeddings preserving this data. Assume the standard Dirac test-space hypotheses, including a positive one-particle form after quotienting, functorial isometric injections, orthogonality at spacelike separation and surjectivity for Cauchy embeddings. Then the CAR construction defines a locally covariant graded field net. Its even observable subnet obeys Einstein causality and the time-slice property. A quasifree Hadamard covariance of positive type satisfying the CAR compatibility conditions defines a positive Hadamard state. With the standard microlocal hypotheses one obtains locally covariant Wick polynomials and stress-tensor renormalization up to the usual finite curvature ambiguities.*

</div>

<div class="proof">

*Proof.* Use the Dirac causal propagator and the Cauchy exact sequence for the test-space assertions \[[11](#ref-Dimock),[12](#ref-BarGinouxPfaeffle)\]. On the real Majorana space take $`q(x)=-\|x\|^2`$ and use the complexified real Clifford algebra with skew generators $`\iota(x)`$. Then $`\psi(x)=i\iota(x)`$ is self-adjoint, $`\psi(x)^2=\|x\|^2`$, and polarization gives the anticommutator. Thus orthogonal generators anticommute. Moving $`m`$ generators past $`n`$ spacelike generators gives $`(-1)^{mn}`$. The same sign holds on finite homogeneous sums. Even fields commute.

An isometry induces a map on products and adjoints, and these maps compose since they agree on generators. For injectivity, take a linear retraction $`g`$ of the one-particle inclusion. Change the target quadratic form to $`q\circ g`$ by the Clifford change-of-form map on vector spaces. Its contraction corrections on words in the image vanish since the polar forms agree there. The Clifford map induced by $`g`$ for the changed form now recovers every source word. Complexification preserves this argument. A surjective one-particle map lifts each word with its parity intact. The standard CAR norm completion carries the same inclusions and commutation laws.

For positivity let $`k`$ be the two-point covariance and use the normalized quasifree Wick functional. Its ordered words $`W_n`$ span the polynomial algebra by the one-field insertion rule, starting at $`W_0=1`$. Distinct degrees are orthogonal and
``` math
\omega(W_n(x)^* W_n(y))=\det[k(x_i,y_j)]_{i,j=1}^n .
```
For a finite family of tuples $`x^a`$, the matrix on pairs $`(a,\sigma)`$, with entries $`\prod_i k(x^a_{\sigma(i)},x^b_{\tau(i)})`$, is positive semidefinite by the Schur product theorem. Testing against $`c_a\operatorname{sgn}(\sigma)`$ gives $`n!`$ times the quadratic form of the determinant matrix. Hence that matrix is positive, including the empty determinant. Summing by degree gives $`\omega(A^*A)\ge0`$. The quasifree construction supplies the compatible Wick rules and the state extends to the CAR completion. The wavefront condition and the renormalization assertion use the separate microlocal theory \[[8](#ref-Radzikowski),[10](#ref-HollandsWald)\]. ◻

</div>

Applied to $`\mathcal D_{\mathrm{q79}}`$, the hypotheses have been certified at the declared free tier. This is stronger than a general proposal: it is a selected local QFT source. It does not yet select masses, interactions, or a preferred global state.

#### A common line can disappear from the wrong test.

If the same unitary line tensors two coefficient spaces, the line and its dual contract in the space of maps between them. The common connection term also cancels from the induced connection on these maps. That cancellation does not identify the individual one-particle operators. On a circle of length $`2\pi`$, the operator $`-i\,d/ds`$ with boundary condition $`f(2\pi)=e^{2\pi i\alpha} f(0)`$ has eigenvalues $`n+\alpha`$, $`n\in\mathbb Z`$, by direct integration. Twisting two periodic factors by the same sign leaves their relative boundary condition periodic but moves each factor to the half-integer spectrum.

Thus even an exact equality on fibrewise relative maps is not a substitute for a map on the solution spaces that preserves the one-particle form, the differential equation and its support or causal prescription. This example tests a proposed identification of sources; it does not change the boundary conditions in the selected free construction.

# Hadamard states are not selected by phase transport alone

A two-point distribution $`W`$ is Hadamard when its wavefront set has the universal positive-frequency null-geodesic structure \[[8](#ref-Radzikowski)\]. Locally matching the leading Minkowski singularity is not, by itself, a global state construction: positivity, the field equation, commutation relations, and global consistency must all hold.

The current free q79 certificate establishes a nonempty positive Hadamard state space. It does not yet choose a unique state from shared-circle phases. Selecting one state requires additional physical data such as a stationary KMS condition, an asymptotic prescription, a cosmological initial-state condition, or another same-source rule.

## Hadamard regularity versus unitarity

Hadamard regularity controls ultraviolet singularities and local renormalization. Unitary implementability of a classical evolution between two Fock representations is a separate global question.

For bosons, the Shale criterion requires the antilinear Bogoliubov coefficient $`\beta`$ to be Hilbert–Schmidt. The CAR analogue imposes the corresponding restricted-unitary condition \[[13](#ref-Shale)\]. Adiabatic regularity can improve high-frequency behavior, but it does not guarantee global Hilbert–Schmidt implementability on every noncompact spacetime or for every pair of states.

# Interacting and gauge sectors

For gauge theories, a physical construction must preserve the BV/BRST complex, the quantum master equation, causal factorization, and positivity on physical observables. A projector on a finite carrier does not establish these identities.

The current MTT interacting status is:

1.  the selected carrier composes with a classical BV master action;

2.  a gauge-fixed Green-hyperbolic equicausal algebra is available at the formal perturbative tier;

3.  an anomaly-free formal all-orders QME and formal positive physical state-space functor have been constructed;

4.  a literal physical C-star reference net and declared locally quasiequivalent Hadamard folia are closed at zero coupling.

These are substantial structural results. The formal coupling expansion
``` math
\mathcal A_\lambda=\mathcal A_0[[\lambda]]
```
does not select a unique theory at a fixed nonzero $`\lambda`$. The current flat-deformation no-go result makes this precise: a formal jet can have multiple inequivalent nonperturbative completions. A physical interacting theory therefore still requires a selected gauge-BRST C-star bridge or a regulator/continuum limit.

<a id="sec:physical-family"></a>

## A physical family is not selected by its finite shadow

The frozen family-source theorem supplies a precise dependency reduction \[[1](#ref-FrozenFamily)\]. A finite-rank projection on a smooth connection space has a kernel. Two connections differing in that kernel have the same retained source coefficients but can have different twisted Dirac operators and positive normals. Its rational eight-coordinate witness illustrates this loss of information; it is not a physical HYM solution. Finite projection therefore cannot replace a same-source HYM, Bianchi, and action selection.

The positive result is conditional analytic completion. Given the physical HYM endpoint, its unitary operator intertwiner, and the selected action with smooth common domains and the required ellipticity, the internal family admits Riesz projectors on every common-gap chart, Kato transport, and the analytic determinant line. These are canonical after the source and chart are fixed. They do not extend a spectral projector through a gap closing or choose a transverse chiral-measure current. Full quotient-moduli locality, crossing and disconnected-sector gluing, and cutoff-uniform fixed-coupling norm control remain distinct requirements.

This dependency statement is owned in the companion quantum-mechanics source account; here it specifies the interacting QFT input. The older packet’s hidden-source status does not override the later hidden projective and existential HYM theorem. The still-missing source is the common physical visible–hidden realization, not a proof that any hidden HYM bundle exists.

<a id="sec:endpoint-consumer"></a>

## Three same-source packets, not seven free choices

The cohesive Maurer–Cartan repair result supplies a useful internal comparison \[[3](#ref-FrozenCohesiveMC),[4](#ref-Cohesive14)\]: after metric and gauge-row choice, its squared integrability residual has Hodge Hessian at the exact background, so its linearized repair flow is a heat semigroup. This is a tangent statement, not nonlinear interacting time evolution. Formal derived deformation equivalence does not alone identify Hilbert adjoints or spectra; those require compatible metrics and reducing operator domains. In particular, a positive repair normal is not the signed action Hessian used by the QFT construction.

Cohesive’s endpoint discussion and the frozen CBF.T12 theorem organize seven physical acceptance rows through three structured inputs \[[2](#ref-FrozenEndpoint),[4](#ref-Cohesive14)\]: geometry and signed action (GAS), spectral synthesis with domains and contraction identities (SYN), and BV-compatible four-dimensional compactification (BV4). Symmetry transport and the Galerkin/Feshbach operator then use the same GAS and SYN objects; no fourth independent source is needed. Three packets are not three scalar parameters.

The distinction has observable mathematical content. The two block Hessians $`K_a=\left(\begin{smallmatrix}2I&I\\I&aI\end{smallmatrix}\right)`$, with $`a=5`$ or $`6`$, have the same retained block $`2I`$, but eliminating the complement gives $`(2-1/a)I`$. A lower retained action therefore does not determine the missing upper dynamics. An internal cotangent action also vanishes on its zero section and cannot by itself select the charged four-dimensional field action. The frozen record accepts none of the three complete physical packets or seven endpoint rows. This is an exact dependency contract, not a downgrade of free CAR or a construction of the nonperturbative interacting net.

# Standard-Model profile results

The selected MTT Standard-Model program has closed its declared 12-of-12 embedded renormalized-SM equivalence at the adopted one-shared-physical- primitive/profile tier. This means that, once the accepted Standard-Model data and convention map are supplied, the finite carrier and transport pipeline reproduce the targeted perturbative observable profile.

It does not mean that all gauge, Yukawa, mixing, and Higgs values have been derived from q79 geometry without observed construction inputs. Those source-value and precision obligations remain separate from the existence of the free CAR net.

# Renormalized stress tensor and semiclassical gravity

Given a Hadamard state and a locally covariant renormalization prescription, point splitting defines
``` math
\langle T_{\mu\nu}\rangle_{\mathrm{ren}}
 =
 \lim_{x'\to x}
 D_{\mu\nu}(x,x')
 \bigl(W(x,x')-H(x,x')\bigr)
 +C_{\mu\nu}(g),
```
where $`H`$ is a Hadamard parametrix and $`C_{\mu\nu}`$ records the allowed local curvature counterterms. Conservation and trace anomaly statements depend on the field, state, and renormalization conditions \[[7](#ref-Wald),[10](#ref-HollandsWald)\].

The semiclassical Einstein equation
``` math
G_{\mu\nu}+\Lambda g_{\mu\nu}
 =
 8\pi G\,\langle T_{\mu\nu}\rangle_{\mathrm{ren}}
```
is a coupled semiclassical model. MTT does not currently derive it from the free CAR net. The revised GR paper supplies a conditional four-dimensional Einstein reduction; a same-source matter/gravity response and backreaction theorem remains additional work.

# FRG and curved spacetime

An FRG flow can organize effective couplings, but its use on curved Lorentzian spacetime requires a declared background split, gauge fixing, regulator, state or contour, and continuation prescription. Not every globally hyperbolic spacetime admits a useful Euclidean continuation.

The revised asymptotic-safety papers provide conditional endpoint, conjugacy, truncation-error, and essential-spectrum theorems. They do not currently emit the q79-to-FRG coupling chart. FRG-improved masses or curvature couplings should therefore be treated as external or conditional inputs in a curved-spacetime example.

# Illustrative FRW benchmark

On a spatially flat FRW spacetime
``` math
ds^2=-dt^2+a(t)^2d\mathbf x^2,
```
a scalar benchmark with specified mass $`m`$ and curvature coupling $`\xi`$ has rescaled modes satisfying an equation of the form
``` math
\ddot u_{\mathbf k}
 +\Omega_{\mathbf k}(t)^2u_{\mathbf k}=0,
```
where $`\Omega_{\mathbf k}`$ is determined by $`|\mathbf k|^2/a^2`$, $`m^2`$, $`\xi R`$, and the chosen rescaling. Finite adiabatic order controls only a corresponding finite regularity level; no fixed high order alone implies the full Hadamard condition. For this example, use an infinite-order adiabatic construction under its smoothness hypotheses, or independently verify the microlocal Hadamard condition \[[5](#ref-Pirk1993),[6](#ref-JunkerSchrohe)\]. This correction does not alter the separate existence theorem for the selected free CAR state space.

This is a test bed for the QFT machinery, not a numerical MTT prediction. To promote it, one must derive $`a(t)`$, the state, masses, couplings, and matching scale from the same selected branch and compare renormalized observables with an uncertainty budget.

# Status ledger

<div class="center">

| Object | Status | Meaning |
|:---|:---|:---|
| Selected twisted massless Dirac source | Closed | Globally hyperbolic framed q79 representative. |
| Even free CAR observable net | Closed | Locality, covariance, time slice, and positive Hadamard states. |
| Unique state from MTT phase data | Open | Nonempty state space is not a selection rule. |
| Interacting BV/QME construction | Formal all orders | Perturbative algebra and anomaly control, not fixed-coupling completion. |
| Physical nonperturbative C-star net | Open | Requires gauge-BRST bridge or regulator/continuum limit. |
| Embedded renormalized-SM equivalence | Closed at profile tier | Uses accepted profile inputs; not zero-knob source derivation. |
| Semiclassical backreaction | Conditional | Requires selected state, stress tensor, gravity source, and solution. |
| MTT-to-FRG curved-spacetime map | Open | Regulator, coupling chart, and continuation are not selected. |

</div>

# Discussion

The important advance is that the curved-spacetime QFT program no longer starts from an unspecified projection. It starts from a selected geometric Dirac operator and composes it with a well-developed local QFT functor. This gives a real free-theory result with correct locality and state-space properties.

The remaining difficulty is concentrated in the interaction. Formal perturbative control can establish powerful algebraic identities, but it cannot choose a unique fixed-coupling C-star completion. The correct next target is therefore a geometry-selected interacting regulator or renormalized BV pushforward that preserves the QME, positivity, local covariance, and the selected state through a continuum limit.

# When must a local component carry the mass interaction?

The selected free construction above uses a parallel rank-six factor and a massless operator on 24 components. Its parallel projectors are not the ordinary 96 columns in the finite 864-dimensional comparison. To test a possible extension, consider linear propagation in prescribed smooth classical backgrounds. We do not assume that a two-point function of an interacting quantum theory satisfies a free field equation.

#### A constant-coefficient check.

In one helicity block put $`H=k\Gamma+D`$, with $`k>0`$, $`\Gamma^2=I`$ the grading, and $`D=D^*`$ odd. For a graded isometry $`F`$ let $`P=FF^*`$ and
``` math
C=\tfrac12\big[I+(k\Gamma+D)(k^2+D^2)^{-1/2}\big],
  \qquad C_F=F^* C F .
```
Then $`C_F-C_F^2=F^*C(I-P)CF`$, so
``` math
\lim_{k\to\infty} k^2\operatorname{Tr}(C_F-C_F^2)
      =\tfrac14\|(I-P)DF\|_{\rm HS}^2 .
```
In fact $`C_F`$ is a projection for one such $`k`$ precisely when $`[P,D]=0`$. If it is, then $`P`$ commutes with $`C`$. The anticommutator of $`2C-I`$ with $`\Gamma`$ recovers $`2k(k^2+D^2)^{-1/2}`$. Inverting on its range and using the grading gives the claim, with the converse immediate. Mixed states need not be projections. A local statement should therefore address their short-distance data directly.

#### Local comparison.

Use a flat time slab with spatial three-torus and two unitary evolutions of the form
``` math
i\partial_t\psi=H\psi,\qquad
 H=\sum_j\alpha^j(-i\partial_j+A_j)+A_0+M,\qquad
 \alpha^j=\operatorname{diag}(\sigma_j,-\sigma_j),
```
and its hatted counterpart with possibly different internal ranks. Here the $`\sigma_j`$ are Pauli matrices, $`A_\mu`$ are even Hermitian and spin scalar, $`M`$ is odd Hermitian and spin scalar, and all coefficients are smooth. Take positive complementary Cauchy covariances $`C_++C_-=I`$ transported by the corresponding evolutions. Assume the spacetime kernels have the respective Hadamard frequency signs in the first variable and opposite signs in the second, counting $`e^{ik(n\cdot x-t)}`$ as positive. For the Cauchy setting and background fields see \[[19](#ref-RecordedDirac),[20](#ref-RecordedZahn)\].

Let $`F`$ be a smooth pointwise isometry from the hatted fields to the original fields. At each cut suppose that for one pair of such states $`F^*C_+F-\widehat C_+`$ has smooth spatial kernel. The analogous condition for the other sign follows by complementarity. This is stronger than existence of Hadamard states separately. With $`\nabla_\mu Z=\partial_\mu Z+iA_\mu Z-iZ\widehat A_\mu`$, every $`Z=F,\nabla_0F,\nabla_0^2F,\ldots`$ obeys
``` math
\alpha^jZ=Z\widehat\alpha^j,\qquad
        MZ=Z\widehat M,\qquad \nabla_jZ=0\quad(j=1,2,3).
```
In particular a change of time frame alone cannot compensate an odd mass term leaving the selected components.

#### Proof.

For a coordinate direction $`n`$, either sign $`\epsilon`$ and positive integer frequencies on the torus, use packets
``` math
e^{ik(n\cdot x-\epsilon t)}
                 \sum_{j=0}^N k^{-j}a_j(t,x),\qquad
 P_\epsilon=(I+\epsilon\alpha\cdot n)/2 .
```
Choose leading data freely in $`P_\epsilon`$ at the cut. The recursion
``` math
(\alpha\cdot n-\epsilon)a_{j+1}=(i\partial_t-H)a_j,\qquad
 P_\epsilon(i\partial_t-H)a_j=0
```
is algebraic on the opposite block and transport along velocity $`\epsilon n`$ on the other, since $`P_\epsilon\alpha^jP_\epsilon=\epsilon n_jP_\epsilon`$. In particular $`P_{-\epsilon}a_1=(2\epsilon)^{-1}
P_{-\epsilon}Ha_0`$. The error in spatial norm relative to the exact solution with these cut data is $`O(k^{-N})`$ on compact time intervals, by integrating the residual with the unitary propagator. Keep the earlier coefficients fixed when increasing $`N`$.

The wrong-sign covariance on these packet data is smaller than any prescribed inverse power for sufficiently high truncation. Indeed smear its spacetime kernel on both sides with these packets times a compact smooth time weight of integral one. Exact solutions give the cut form by covariance transport. The residual changes it by $`O(k^{-N})`$. For the displayed packets the frequency sign is excluded by the wavefront hypothesis, giving rapid Fourier decay after a finite local partition. This argument uses no instantaneous vacuum choice.

For an original positive packet $`w`$ and a hatted negative one $`u`$ of the same $`n,k`$, positivity gives
``` math
|\langle w,Fu\rangle|
 \le\langle w,C_-w\rangle^{1/2}\|u\|
     +\|w\|\langle u,F^*C_+Fu\rangle^{1/2}.
```
The right side has the required decay by the previous estimate and the smooth discrepancy. Exchange the signs for the reverse pairing. After removal of the time oscillation every coefficient therefore vanishes.

Now let $`Z`$ be any multiplier with these vanishing coefficients. Order zero for arbitrary profiles and both signs forces intertwining of each $`\alpha^j`$. Their triple product distinguishes the chiralities, and the Pauli matrices generate the full spin algebra within each. Thus $`Z`$ is even and spin scalar. At the next order the same-sign corrections drop out. Spatial self-adjointness and the formula for $`a_1`$ give the pairing of the leading profiles with $`(HZ-Z\widehat H)/2`$ up to sign. This is now a multiplier:
``` math
HZ-Z\widehat H=-i\sum_j\alpha^j\nabla_j Z+
        (MZ-Z\widehat M)+A_0Z-Z\widehat A_0 .
```
It too must intertwine the spin matrices. Its odd part and the three independent traceless spin coefficients must vanish. This proves the claimed relations for $`F`$.

At successive cuts differentiate the identically vanishing coefficients of the packet pairing. The resulting multiplier is $`\dot Z+iHZ-iZ\widehat H=\nabla_0 Z`$ by the relations just proved. Differentiating the temporal oscillation loses one order, harmless because the packet order was arbitrary. This differentiates identities of smooth coefficients, not an uncontrolled estimate on states. Induction proves the claim.

The conclusion does not force $`\nabla_0 F=0`$. A nonlocal momentum-dependent identification need not obey the argument. Nor does a bound on finite excitation energy by itself match the two-point singularities. For the particle comparisons in \[[17](#ref-QMotion),[18](#ref-QDomain)\], the physical question is whether such a local identification on the profiled sector exists at all.

# Conclusion

MTT now reaches QFT on curved spacetime at two distinct tiers. The free twisted-Dirac CAR net is selected and closed on the declared q79 representative. The interacting gauge theory is formally reconstructed but not nonperturbatively selected.

This is a meaningful bridge, not a derivation of quantum theory from projection. CCR/CAR quantization, Hadamard microlocal structure, local covariance, time-slice behavior, and positivity enter through independent QFT theorems whose hypotheses the selected source must satisfy. Keeping those roles explicit makes the remaining interacting and backreaction problems sharply testable.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The selected free CAR net and its curved-spacetime properties are established independently of the embedded Standard Model profile audit. That audit is contextual evidence for a lower effective target, while the open strict-upgrade row supplies no interacting QFT construction.

The referenced rows are frozen to the curated results repository state identified below. Hashes are grouped in eight-character blocks for line breaking.

> **Repository:** <https://github.com/PeterNero/mtt-results-repro>
> **Commit:** `31247ebb 5c22f3fb b5443024 365433c6 ee0bff4a`
> **Manifest:**
> **Manifest SHA-256:**
> `fb399689 60b00584 631dbf53 1a708e18`
> `ef928d6b 6d935119 c185d7f6 32b1e7cd`

Tier labels are quoted verbatim from that manifest. A row used directly supports only the specific computational statement identified above; a corpus-state cross-check does not prove this paper’s local theorems; and an open row is evidence of an unresolved obligation, never of closure.

= by -
<!-- END MTT MANAGED COMPUTATIONAL EVIDENCE -->

#### Corpus-state cross-checks.

- (*profile replay*).

  Twelve-obligation embedded renormalized-SM equivalence audit.

= by -

#### Open boundary (not evidence of closure).

- (*open*).

  Current 2/9 strict no-knob upgrade ledger.

No imported row changes theorem ownership or promotes a neighboring claim: all local statements retain their stated hypotheses, domains, and limitations.

# References

<a id="ref-FrozenFamily"></a>

\[1\] P. Nero, *Physical-Family Source Dependency, Analytic Completion, and Finite-Projection Nonpromotion*, frozen source record, 2026. <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_family_source_cutset/artifact.json>. Contextual owner: *Modal Triplet Theory and Nonrelativistic Quantum Mechanics*, source-family discussion.

<a id="ref-FrozenEndpoint"></a>

\[2\] P. Nero, *Seven-Row Endpoint Factorization and Minimal-Source Theorem*, CBF.T12, frozen source record, 2026. <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_seven_row_endpoint_factorization_packet/artifact.json>.

<a id="ref-FrozenCohesiveMC"></a>

\[3\] P. Nero, *Cohesive Maurer–Cartan Repair and Derived-Transform Intertwiner*, frozen structural/conditional source record, 2026. <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_maurer_cartan_repair/artifact.json>.

<a id="ref-Cohesive14"></a>

\[4\] P. Nero, *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows: From Nonlinear Defects to Tangent Semigroups, with the Physical-Action Boundary*, version 14 structural identities, 2026.

<a id="ref-Pirk1993"></a>

\[5\] K.-T. Pirk, “Hadamard states and adiabatic vacua,” *Physical Review D* **48** (1993), 3779. <https://doi.org/10.1103/PhysRevD.48.3779>.

<a id="ref-JunkerSchrohe"></a>

\[6\] W. Junker and E. Schrohe, “Adiabatic vacuum states on general spacetime manifolds: Definition, construction, and physical properties,” *Annales Henri Poincare* **3** (2002), 1113–1182. <https://arxiv.org/abs/math-ph/0109010>.

<a id="ref-Wald"></a>

\[7\] R. M. Wald, *Quantum Field Theory in Curved Spacetime and Black Hole Thermodynamics*, University of Chicago Press, 1994.

<a id="ref-Radzikowski"></a>

\[8\] M. J. Radzikowski, “Micro-local approach to the Hadamard condition in quantum field theory on curved space-time,” *Communications in Mathematical Physics* **179** (1996), 529–553.

<a id="ref-BFV"></a>

\[9\] R. Brunetti, K. Fredenhagen, and R. Verch, “The generally covariant locality principle: A new paradigm for local quantum field theory,” *Communications in Mathematical Physics* **237** (2003), 31–68.

<a id="ref-HollandsWald"></a>

\[10\] S. Hollands and R. M. Wald, “Local Wick polynomials and time ordered products of quantum fields in curved spacetime,” *Communications in Mathematical Physics* **223** (2001), 289–326.

<a id="ref-Dimock"></a>

\[11\] J. Dimock, “Dirac quantum fields on a manifold,” *Transactions of the American Mathematical Society* **269** (1982), 133–147.

<a id="ref-BarGinouxPfaeffle"></a>

\[12\] C. Bär, N. Ginoux, and F. Pfäffle, *Wave Equations on Lorentzian Manifolds and Quantization*, European Mathematical Society, 2007.

<a id="ref-Shale"></a>

\[13\] D. Shale, “Linear symmetries of free boson fields,” *Transactions of the American Mathematical Society* **103** (1962), 149–167.

<a id="ref-MTTFoundation"></a>

\[14\] P. Nero, *Modal Triplet Theory: Foundations*, current revised MTT paper corpus, 2026.

<a id="ref-MTTGR"></a>

\[15\] P. Nero, *Controlled Coherent Reduction to Four-Dimensional Einstein Gravity*, current revised MTT paper corpus, 2026.

<a id="ref-MTTQG"></a>

\[16\] P. Nero, *Modal Triplet Theory: Perturbative Coherent-Sector Quantum Gravity and the Heterotic UV-Completion Boundary*, current revised MTT paper corpus, 2026.

<a id="ref-QMotion"></a>

\[17\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468>

<a id="ref-QDomain"></a>

\[18\] P. Nero, *From Modal Triplet Theory to Noncommutative Geometry: A Typed Almost-Commutative Encoding and Its Current Finite-Triple Frontier*, Zenodo, version 15 (2026). <https://doi.org/10.5281/zenodo.17162075>

<a id="ref-RecordedDirac"></a>

\[19\] C. Gérard and T. Stoskopf, *Hadamard states for quantized Dirac fields on Lorentzian manifolds of bounded geometry*, Rev. Math. Phys. (2022). <https://doi.org/10.1142/S0129055X22500088>

<a id="ref-RecordedZahn"></a>

\[20\] J. Zahn, *The renormalized locally covariant Dirac field*, arXiv:1210.4031. <https://doi.org/10.48550/arXiv.1210.4031>
