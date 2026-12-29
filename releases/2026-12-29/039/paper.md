---
abstract: |
  Algebraic quantum field theory (AQFT) separates locality of observable algebras from factorization of states: spacelike algebras may commute while a state on their joint algebra remains entangled. We formulate the precise MTT-compatible version of this distinction. Given an upper local net indexed over a globally hyperbolic four-dimensional base, a decomposable coherent projector, and the coherent-preserving local subalgebra, the fixed-point locality-descent theorem transports isotony and microcausality to the compressed net. Nonfactorizing states may restrict to that net, but admissibility and locality alone neither force entanglement nor select a Bell-violating state. With a specified joint action on the Full Q79 matrices, a product input and local successes announced before settings, one pair suffices for both CHSH and Leggett violations with the geometry unread. We derive the scores and prove sharp short-time success powers for these tests. The action and instruments are additional inputs. Measurement is treated as an ordinary localized completely positive instrument. Such instruments obey operational no-signaling under the standard locality assumptions; they cannot increase an entanglement monotone on average, although an individually postselected branch need not lose entanglement. Common-ancestor protocols and finite-speed correlation spreading remain standard local mechanisms. The result is a conditional AQFT-compatible MTT encoding, not a derivation of all physical states or measurement probabilities from admissibility alone. A delayed charge reading illustrates why a failure of separate state descriptions alone is not evidence of Bell nonlocality.
current_version: "v7"
date: 29 December 2026
generated_from_main_tex_sha256: 2dfd379cae9dc725798800c1f162403e5622ae7a7b719305109095ae81161d48
paper_id: entanglement-locality-and-measurement-from-coherent-sec-110e8cbe
release_state: edition
title: "Entanglement, Locality, and Measurement from Coherent Sector Dynamics"
author:
- Peter Nero
---

# Revision note: Version 7

**Supersedes.** Version 6.

**Reason.** A failure of separate descriptions might be mistaken for an entanglement witness.

**Resolution.** Compare a delayed joint effect with the different hypotheses of a Bell experiment.

**Retained content.** The locality descent argument and the conditional preparation and filtering tests are unchanged.

**Remaining boundary.** Accessibility of a joint effect does not establish a physical spacelike instrument or a selected quantum state.

# Introduction

Quantum entanglement is often presented as a tension between locality and correlation. Relativistic quantum field theory resolves this tension formally in the algebraic framework (AQFT), which enforces strict locality at the level of observable algebras while allowing highly entangled global states . AQFT thereby explains why entanglement does not permit superluminal signaling, but it does not select one physical state merely from the locality axioms. State preparation, interactions, and measurement instruments are additional physical data.

In Modal Triplet Theory (MTT), one candidate physical sector is a restricted class of states on the AQFT net induced by coherent configurations satisfying bounded geometry, a spectral gap, a bounded coherent projector, and declared stability margins . Measurement can then be represented by an ordinary localized quantum instrument, with disturbance and subsequent stabilization providing an MTT interpretation of that instrument . The companion Bell paper explains how upper-local dynamics can coexist with nonfactorizing states, but retains state and instrument selection as explicit obligations .

This paper provides a unified, AQFT-compatible formulation:

- We do *not* modify AQFT axioms (locality, isotony, time-slice).

- We define a candidate admissible class $`\mathcal{S}_{\mathrm{coh}}\subset\mathcal{S}(\mathcal{A})`$ induced by coherent-sector dynamics.

- We derive locality of the compressed observable net from the coherent-preserving upper algebra; restricting states alone is not the locality proof.

- We allow, but do not force, nonfactorizing states on commuting local algebras.

- We treat measurement by standard local completely positive instruments and separate their exact operational consequences from the MTT stabilization interpretation.

- We treat common-ancestor generation and Lieb–Robinson propagation as standard local mechanisms whenever their Hamiltonian hypotheses are supplied.

- We construct a finite common preparation and bound its cost under local filtering in Section <a href="#sec:unread" data-reference-type="ref" data-reference="sec:unread">9</a>.

#### Concrete two-laboratory picture.

Let Alice’s observables lie in $`\mathcal A_4(O_A)`$ and Bob’s in $`\mathcal A_4(O_B)`$, with $`O_A`$ spacelike to $`O_B`$. Locality says $`[A,B]=0`$; it does not say $`\omega(AB)=\omega(A)\omega(B)`$. A singlet state is the familiar example: the operators commute across the laboratories, the joint state does not factorize, and local choices cannot signal. The MTT question is therefore not whether such algebraic data are consistent. It is whether one selected upper state and one selected descent produce the required lower state and detector instruments. This paper establishes the conditional framework for that question.

# AQFT preliminaries: locality and states

Let $`(Y^4,g)`$ be a globally hyperbolic spacetime. AQFT assigns to each suitable region $`\mathcal{O}\subset Y^4`$ a C$`^\ast`$-algebra $`\mathcal{A}(\mathcal{O})`$ such that:

#### Isotony.

If $`\mathcal{O}_1\subset\mathcal{O}_2`$, then $`\mathcal{A}(\mathcal{O}_1)\subset\mathcal{A}(\mathcal{O}_2)`$.

#### Microcausality (local commutativity).

If $`\mathcal{O}_1`$ and $`\mathcal{O}_2`$ are spacelike separated, then
``` math
\begin{equation}
\label{eq:microcausality}
[\mathcal{A}(\mathcal{O}_1),\mathcal{A}(\mathcal{O}_2)]=0.
\end{equation}
```

#### Time-slice axiom.

If $`\mathcal{O}`$ contains a Cauchy surface for its domain of dependence, then $`\mathcal{A}(\mathcal{O})`$ generates the algebra in the domain of dependence.

A *state* is a positive normalized linear functional
``` math
\omega:\mathcal{A}\to\mathbb{C},\qquad \omega(\mathbf{1})=1,\quad \omega(A^\ast A)\ge 0.
```
States need not factorize over commuting subalgebras, and AQFT explicitly permits entangled states .

# Entanglement in AQFT and the factorization gap

Let $`\mathcal{A}_1:=\mathcal{A}(\mathcal{O}_1)`$ and $`\mathcal{A}_2:=\mathcal{A}(\mathcal{O}_2)`$ for spacelike-separated regions. Microcausality implies $`[A,B]=0`$ for $`A\in\mathcal{A}_1`$ and $`B\in\mathcal{A}_2`$, but it does *not* imply state factorization.

A state is *separable* when it belongs to the closed convex hull of product states, with the closure topology specified. In the ordinary bipartite density-operator setting we use trace-norm closure. In the $`C^*`$-algebraic discussion here we use weak-\* closure in the state space of $`\mathcal{A}_1\vee\mathcal{A}_2`$, and require the product functionals to extend to states on that joint algebra. Explicitly,
``` math
\begin{equation}
\label{eq:separable}
 \omega\in\overline{\operatorname{conv}}^{\,\mathcal T}
 \{\omega_1\otimes\omega_2\},
 \qquad (\omega_1\otimes\omega_2)(AB)=\omega_1(A)\omega_2(B).
\end{equation}
```
Here $`\mathcal T`$ denotes the chosen topology. Finite or countable convex sums are examples, not a complete definition in infinite dimension. A normal-state or split-property specialization must state its own topology and tensor-product identification; commutation alone does not supply them. Otherwise it is entangled. Thus entanglement is compatible with AQFT locality: non-factorization is a property of the state, not of commutators.

AQFT therefore answers the compatibility question, “How can entanglement exist without signaling?” It does not by itself select a particular nonfactorizing preparation.

# Coherent-sector admissibility as a state-selection principle

## Locality descent before state selection

Let $`\pi:M_{10}\to Y^4`$ be a bundle over the globally hyperbolic base and let
``` math
O\longmapsto\mathcal A_{10}(\pi^{-1}O)
```
be an upper net indexed by base regions. Let the coherent projector be decomposable over the base,
``` math
P=\int_{Y^4}^{\oplus}P_x\,d\mu(x).
```
The algebra that can be compressed without leaving the coherent sector is not the whole upper algebra. It is
``` math
\mathcal A_{10}^{P}(O)
 =\{A\in\mathcal A_{10}(\pi^{-1}O):[A,P]=0\}.
```
Define the compressed net on $`\operatorname{Ran}P`$ by
``` math
\mathcal A_4(O)
 =\{PAP|_{\operatorname{Ran}P}:A\in\mathcal A_{10}^{P}(O)\}.
```
The Fixed-Point Locality-Descent Theorem, proved in the Foundation paper, states that isotony descends and that upper commutation for spacelike separated base regions implies commutation of the compressed observables . The elementary identity is
``` math
[PAP,PBP]|_{\operatorname{Ran}P}
 =P[A,B]P|_{\operatorname{Ran}P},
```
which is valid because both observables commute with $`P`$. This is the locality proof used below. It transports an existing upper local relation; it does not create locality from an arbitrary nonlocal projector.

## Admissible state class

<div id="def:Scoh" class="definition">

**Definition 1** (Admissible (coherent) state class). Let $`\mathcal{S}(\mathcal{A}_4)`$ denote the space of states on the compressed net. Define $`\mathcal{S}_{\mathrm{coh}}\subset\mathcal{S}(\mathcal{A}_4)`$ to be the candidate subclass induced by coherent configurations for which:

1.  bounded geometry on time slabs;

2.  persistence of a uniform spectral gap separating coherent from noncoherent modes;

3.  boundedness of the coherent projector on Sobolev scales;

4.  local disturbance–damping stability margins (FCC) on the relevant invariant sets.

</div>

This definition is a domain restriction, not an existence or uniqueness theorem. For a physical application one must construct at least one upper state whose restriction gives a member of this class and show that the preparation dynamics selects it.

<div id="prop:locality-preserved" class="corollary">

**Corollary 2** (State restriction does not alter locality). *For every $`\omega\in\mathcal{S}_{\mathrm{coh}}`$, the commutation relations of the descended net remain those established by locality descent.*

</div>

<div class="proof">

*Proof.* Microcausality is a property of the algebra, independent of which positive normalized functional is evaluated on it. Restricting the state class cannot change an operator commutator. ◻

</div>

## Nonfactorization as an allowed coherence constraint

<div id="prop:entanglement-coherence" class="proposition">

**Proposition 3** (Conditional nonfactorization). *Suppose an admissible upper state restricts to $`\omega\in\mathcal S_{\mathrm{coh}}`$ and the restriction of $`\omega`$ to $`\mathcal A_4(O_1)\vee\mathcal A_4(O_2)`$ is not separable in the sense of <a href="#eq:separable" data-reference-type="eqref" data-reference="eq:separable">[eq:separable]</a>. Then the descended state is entangled across $`O_1,O_2`$, while the local algebras still commute when the regions are spacelike separated.*

</div>

<div class="proof">

*Proof.* Entanglement is the failure of the separable representation <a href="#eq:separable" data-reference-type="eqref" data-reference="eq:separable">[eq:separable]</a>. Commutation follows independently from the locality-descent theorem. Neither statement supplies a signal from one region to the other. ◻

</div>

<div class="remark">

*Remark 4*. The proposition does not say that every admissible state is entangled. Calling nonfactorization a “global coherence constraint” is an MTT interpretation of a state already shown to be nonseparable; it is not a substitute for constructing that state.

</div>

# Bell/CHSH violations without nonlocal influence

Let $`A_0,A_1\in\mathcal{A}(\mathcal{O}_A)`$ and $`B_0,B_1\in\mathcal{A}(\mathcal{O}_B)`$ be observables with spectra in $`[-1,1]`$, with $`\mathcal{O}_A`$ spacelike to $`\mathcal{O}_B`$. Define the CHSH expression
``` math
\begin{equation}
\label{eq:CHSH}
S:=\omega(A_0B_0)+\omega(A_0B_1)+\omega(A_1B_0)-\omega(A_1B_1).
\end{equation}
```

Classical local hidden-variable models yield $`|S|\le 2`$ . Quantum theory permits $`|S|\le 2\sqrt{2}`$ (Tsirelson bound) .

<div id="prop:bell" class="proposition">

**Proposition 5** (Conditional Bell compatibility). *Let $`\omega\in\mathcal{S}_{\mathrm{coh}}`$ and suppose selected observables $`A_i,B_j`$ give $`|S|>2`$. Then that violation is compatible with the microcausality of the descended net. It excludes the corresponding factorizable hidden-variable representation; it does not by itself exclude upper algebraic locality.*

</div>

<div class="proof">

*Proof.* Microcausality ensures $`[A_i,B_j]=0`$ but does not imply <a href="#eq:separable" data-reference-type="eqref" data-reference="eq:separable">[eq:separable]</a>. The CHSH bound $`2`$ follows from the additional factorization assumptions. Hence its violation conflicts with those assumptions, not with the operator commutators. Operational no-signaling requires the local-instrument hypotheses stated below. ◻

</div>

This is the status of the companion MTT Bell analysis: upper-local dynamics can coexist with lower nonfactorization, but a physical MTT realization must still emit the singlet state and detector instruments from one selected upper source .

# Temporal Bell (Leggett–Garg) violations from disturbance + stabilization

Use three ordered times $`t_1<t_2<t_3`$. For each pair $`(i,j)`$ run the specified instruments on a fresh copy from the same preparation, omitting the remaining measurement. With joint sign law $`p_{ij}`$ set $`C_{ij}=\sum_{s,t=\pm1} st\,p_{ij}(s,t)`$. This operational mean need not equal the expectation of the ordered operator product. A standard Leggett–Garg inequality is
``` math
\begin{equation}
\label{eq:LG}
K := C_{12}+C_{23}-C_{13}\le 1
\end{equation}
```
under macrorealism and noninvasive measurability.

<div id="prop:temporal" class="proposition">

**Proposition 6** (Conditional temporal witness). *For a specified sequential instrument, an observed value $`K>1`$ excludes the conjunction of macrorealism and noninvasive measurability used to derive <a href="#eq:LG" data-reference-type="eqref" data-reference="eq:LG">[eq:LG]</a>. If the instrument changes the later joint statistics, it supplies an explicit failure of the noninvasiveness premise. Coherent-sector admissibility alone does not determine the value of $`K`$.*

</div>

<div class="proof">

*Proof.* A common triple of signs $`x,y,z`$ has $`xy+yz-xz\leq1`$. For $`x=z`$ the expression is $`2xy-1`$, and otherwise it is $`1`$. Averaging proves the bound for any joint law reproducing the three pairs. If inserting an unrecorded measurement changes a pair law, the two protocols cannot be marginals of this same undisturbed triple.

For an explicit comparison use a fresh state $`I/2`$ on the same two-dimensional space for each pair, identity propagation and projective measurements in the $`zx`$ plane. For a unit vector $`u=(a,b)`$ write $`P_u=(I+a\sigma_z+b\sigma_x)/2`$. The branch of sign $`s`$ sends $`\rho`$ to $`P_{su}\rho P_{su}`$. The projectors sum to $`I`$, and their products give
``` math
p_{uv}(s,t)=\tfrac12\operatorname{tr}(P_{tv}P_{su})
      =\tfrac14(1+st\,u\cdot v),\qquad C_{uv}=u\cdot v .
```
Repeating the $`z`$ setting gives $`K=1`$. Instead choose, in time order,
``` math
u=(1,0),\qquad v=(1/2,\sqrt3/2),\qquad w=(-1/2,\sqrt3/2).
```
The three pair means are $`1/2,1/2,-1/2`$ in the order of <a href="#eq:LG" data-reference-type="eqref" data-reference="eq:LG">[eq:LG]</a>, giving $`K=3/2`$. Inserting the middle measurement and summing out its sign gives $`(u\cdot v)(v\cdot w)=1/4`$ for the first and last mean, in place of $`-1/2`$. Indeed each rank-one projector satisfies $`PXP=\operatorname{tr}(XP)P`$, so the three-sign law is the first pair law times the last conditional probability. The space and preparation are common to both examples. ◻

</div>

<div class="remark">

*Remark 7*. This comparison uses independently selectable axes. A physical MTT realization still has to specify the preparation, time evolution, measurement controls and their admissibility .

</div>

# Local measurement instruments and entanglement

Measurement is an ordinary localized physical interaction represented by a completely positive instrument $`\{\mathcal M_m\}`$, where each map is trace-nonincreasing and $`\sum_m\mathcal M_m`$ is trace preserving. In density-operator language, for an outcome with $`p_m>0`$,
``` math
\begin{equation}
\label{eq:instrument}
\rho \mapsto \rho_m'=\frac{\mathcal{M}_m(\rho)}{p_m},
\qquad p_m=\operatorname{Tr}(\mathcal M_m(\rho)),
\qquad
\mathcal{M}_m(\rho)=\sum_\alpha K_{m,\alpha}\rho K_{m,\alpha}^\ast.
\end{equation}
```
In an MTT realization, the Kraus operators and outcome maps must be derived from the localized interaction and stabilization dynamics; naming those stages does not determine the instrument .

<div id="prop:nosignal" class="proposition">

**Proposition 8** (Nonselective local no-signaling). *Let $`\Lambda_A=\sum_m\mathcal M_m`$ be trace preserving. For every bipartite state $`\rho_{AB}`$,
``` math
\operatorname{Tr}_A\!\left[(\Lambda_A\otimes I_B)(\rho_{AB})\right]
=\operatorname{Tr}_A\rho_{AB}.
```
Thus Bob’s unconditioned state is unchanged by Alice’s local instrument.*

</div>

<div class="proof">

*Proof.* The dual map $`\Lambda_A^\ast`$ is unital. For every Bob observable $`B`$,
``` math
\operatorname{Tr}\!\left[(\Lambda_A\otimes I)(\rho_{AB})(I\otimes B)\right]
 =\operatorname{Tr}\!\left[\rho_{AB}(\Lambda_A^\ast(I)\otimes B)\right]
 =\operatorname{Tr}\!\left[\rho_{AB}(I\otimes B)\right].
```
 ◻

</div>

<div id="prop:partial" class="proposition">

**Proposition 9** (Average entanglement monotonicity). *Let $`E`$ be an entanglement monotone satisfying strong monotonicity under local operations. For a local instrument define the unnormalized outputs and their probabilities by
``` math
X_m=(\mathcal M_m\otimes I)(\rho_{AB}),\qquad p_m=\operatorname{Tr}X_m .
```
For $`m`$ in $`S=\{m:p_m>0\}`$, set $`\rho_{AB,m}=X_m/p_m`$. Then
``` math
\sum_{m\in S} p_m E(\rho_{AB,m})\le E(\rho_{AB}).
```
An individual postselected branch can have larger entanglement than the input.*

</div>

<div class="proof">

*Proof.* Each $`X_m`$ is positive. If $`p_m=0`$, a positive trace-class operator of trace zero is zero, so this outcome has no conditional state to normalize. Trace preservation gives $`\sum_{m\in S}p_m=1`$. Applying strong monotonicity to the resulting ensemble gives the inequality . The bound controls the weighted average. For example, a branch of probability $`1/4`$ can have twice the input value while the other branches have value zero without violating the bound. ◻

</div>

The current q79 binary one-anchor recorder supplies one selected operational output law and exact second-moment capture descent on its declared commuting output algebra. That result does not yet construct arbitrary bipartite instruments or a general entanglement-decay law.

# Entanglement propagation: common ancestors and causal spreading

Entanglement can be created between subsystems that never directly interacted by local interactions with a third system.

## Mediated entanglement and entanglement swapping

Let $`A,B,C`$ be three subsystems. Suppose $`A`$ interacts locally with $`C`$ and later $`B`$ interacts locally with $`C`$. After tracing out $`C`$, $`\rho_{AB}`$ can become entangled even if $`A`$ and $`B`$ had no shared creation history.

In MTT language, $`C`$ may be called a *common coherence ancestor*. The mathematical mechanism is still the supplied sequence of local interaction channels; the label adds no nonlocal dynamics.

## Finite-speed spreading

In many-body and lattice models, locality of interactions implies Lieb–Robinson bounds : for observables $`A`$ and $`B`$ supported at distance $`d`$,
``` math
\begin{equation}
\label{eq:LR}
\|[A(t),B]\|\le C\,e^{-\mu(d-vt)}.
\end{equation}
```
This expresses a finite propagation cone for the stated lattice Hamiltonian. An MTT model inherits such a bound only after its local generator satisfies the corresponding Lieb–Robinson hypotheses. In a relativistic AQFT model, the relevant exact input is instead microcausality and, where supplied, hyperbolic propagation.

<div class="remark">

*Remark 10*. Equation <a href="#eq:LR" data-reference-type="eqref" data-reference="eq:LR">[eq:LR]</a> is a standard theorem under model-specific hypotheses, not a consequence of bounded geometry alone. It illustrates how correlations can spread through local interactions without superluminal signaling.

</div>

# One shared matrix before separation

Can one prepare the correlations without inserting an entangled state? We give a finite example with a product input, one common interaction region and a final trace over the entire mediator. We use the matrices of Full Q79 , not a claim that its one-particle data uniquely specify a two-particle action. The probability rule and the local coherent instruments are hypotheses. The correlators are outputs.

<div id="prop:unread" class="proposition">

**Proposition 11** (One pair, unread geometry). *In the preparation below, local successes announced jointly before independent choices of settings give the following limits:
``` math
S=\frac{154586526193}{64684796401}>2.389,\qquad
  L_3=\frac{124522643953\sqrt3}{129369592802}>5/3+0.00049 .
```
The first is a CHSH score. The second tests a specified class of nonlocal models with definite local polarizations, not the temporal inequality of the preceding discussion. Both violations hold for sufficiently short positive durations. The raw success is of order $`\tau^{16}`$. Its smallness matters.*

</div>

## Preparation and family directions

Take distinguishable right-handed down and charged-lepton modes with fixed quark colour, each in family vector $`(1,1,1)^t/\sqrt3`$. Take the shared matrix $`I/\sqrt3`$ with the Hilbert–Schmidt inner product. On the lower weak components the right-to-left flips in the finite Hermitian generator are
``` math
\eta_d Y_d\otimes T_D,\qquad \eta_e Y_e\otimes T_E,\qquad
 T_M(W)=(MW+WM)/2,
```
``` math
D=3\operatorname{diag}(0,e^{i\pi/3},e^{-i\pi/3}),\qquad
 E=\tfrac32\begin{pmatrix}0&0&1\\1&1&0\\0&0&1\end{pmatrix}.
```
Each acts trivially on the other family. Use the adjoints for reverse flips, fixed positive rates $`\eta_d,\eta_e`$ and, optionally, a bounded scalar on each chirality sector. There is no measurement of the order of the flips. The preparation uses coherent evolution $`e^{-i\tau H}`$ on *one* matrix, not two copies subjected to the same rule. Restrict both outgoing modes to their left components. We do not model asymptotically free quark detectors.

For either family matrix write $`z=Y(1,1,1)^t/\sqrt3`$, $`C=YY^\dagger`$. Use ordered Gram–Schmidt on $`z,Cz,C^2z`$ and divide each residual length by $`\|z\|`$ to obtain $`\sigma_i`$, $`\sigma_0=1`$. The argument requires that the indicated residuals be nonzero. On the archived first-pass down and lepton matrices, respectively, the squared ratios $`(\sigma_1^2,\sigma_2^2)`$ are approximately $`(1.9763\,10^{-10},4.8260\,10^{-26})`$ and $`(3.6850\,10^{-11},1.1510\,10^{-28})`$. All leading Gram minors are positive over the exact stored decimals. These numbers verify the choice of input; they are not derived masses. Put
``` math
c_i=(-1)^i(\eta\tau)^{2i}\sigma_i/(2i+1)!,\qquad w=\|z_d\|\|z_e\|.
```
Let $`F_{mn}`$ be the average matrix after all shuffles of $`m`$ down and $`n`$ lepton flips, each species alternating forward and adjoint from its own first forward flip. Start at $`F_{00}=I/\sqrt3`$. For reproduction, with $`D_m=D`$ for odd $`m`$ and $`D^\dagger`$ for even $`m`$, and similarly for $`E_n`$, the last letter gives
``` math
(m+n)F_{mn}=mT_{D_m}F_{m-1,n}+nT_{E_n}F_{m,n-1}.
```
Omit a term with zero prefactor. The vector on local axes $`(i,j)`$ is
``` math
-w\eta_d\eta_e\tau^2 c_i^d c_j^e
 \bigl(F_{2i+1,2j+1}+O(\tau)\bigr).
```
Indeed the first $`i`$ odd family words have no component along axis $`i`$. At minimum length there is no scalar insertion. The shuffle count cancels the full factorial except for the two individual factorials. This expansion is before the local success maps.

## The cancelled column

For $`g=F_{11}`$ write $`g_0`$ for its diagonal and $`g_1`$ for the off-diagonal part. On the single-lepton-flip column,
``` math
F_{2i+1,1}=9^i\bigl(g_0+g_1/(i+1)\bigr),\qquad
 27F_{11}-12F_{31}+F_{51}=0 .
```
On a nonzero diagonal entry the insertion commutes with the down multipliers. Each off-diagonal entry joins a zero to one nonzero entry of $`D`$. After removing the common down phase and magnitude, placing the lepton first has coefficient $`2^{-m}`$ for $`m=2i+1`$; placing it after $`k=1,\ldots,m`$ down letters gives $`2^{-(m-k+1)}`$. The sum is one before division by $`m+1`$. The same cancellation fails in the three-lepton-flip column.

Apply the local successes
``` math
\frac12\begin{pmatrix}27&-12&1\\-1&0&0\end{pmatrix}
 \operatorname{diag}(c_2^d,c_2^d/c_1^d,1),\qquad
 \frac12\begin{pmatrix}-18/5&1\\r&0\end{pmatrix}
 \begin{pmatrix}c_1^e&0&0\\0&1&0\end{pmatrix}.
```
Each *composite* has norm tending to $`1/2`$, so a failure effect completes it. No path, setting, later outcome or geometry coordinate is selected. Apart from a common scalar $`-w\eta_d\eta_e\tau^2 c_2^d c_1^e/4`$, the leading vectors in order $`00,01,10,11`$ are
``` math
(h,0,-l,-rg),\quad h=27F_{13}-12F_{33}+F_{53},\quad
 l=F_{13}-(18/5)g .
```
The recurrence gives $`\langle g,F_{13}\rangle/\langle g,g\rangle=18/5`$; thus $`l\perp g`$. In the same normalization,
``` math
\begin{aligned}
 G&=\|g\|^2=135/8, & H_0&=\|h\|^2=7879809098691/8220835840,\\
 J&=\|l\|^2=702027/163840, & R&=-\langle g,h\rangle=16986429/143360 .
 \end{aligned}
```
Choose $`r=\sqrt{H_0/G}`$ to balance the corner populations or $`r=15/2`$ for the rational test in Proposition <a href="#prop:unread" data-reference-type="ref" data-reference="prop:unread">11</a>. The unread geometry contributes inner products, not products of scalar means. With $`N=H_0+J+r^2G`$ the limiting Pauli correlations before a final Pauli $`Y`$ on Bob are
``` math
C_{XX}=2rR/N,\qquad C_{ZZ}=1-2J/N,\qquad C_{ZX}=0 .
```
In the rational case the first two have common denominator $`64684796401`$ and numerators $`60127764480`$ and $`64394879473`$. The success probability is
``` math
\frac{w^2(\eta_d\eta_e)^2\tau^4|c_2^d c_1^e|^2}{16}
 \bigl(N+O(\tau)\bigr).
```
For the cited family inputs this is asymptotic to $`2.975\,10^{-48}(\eta_d\tau)^{10}(\eta_e\tau)^6`$ to the precision shown. The scores are not event rates.

## Two tests on the same heralded ensemble

On the two local output qubits put
``` math
T_j=Z\cos(2\pi j/3)+X\sin(2\pi j/3),\quad
 N_j=\sqrt{2/3}(-iYT_j)+Y/\sqrt3,\quad j=0,1,2 .
```
The three $`N_j`$ are orthonormal in the Pauli inner product $`\operatorname{Tr}(AB)/2`$, each perpendicular to $`T_j`$. Write $`E(A,B)`$ for the correlation after Bob’s fixed $`Y`$, and $`E_{jk}=E(T_j,T_k)`$. As $`Y`$ reverses $`X,Z`$,
``` math
S=E_{01}+E_{02}+E_{21}-E_{22}
   =C_{ZZ}+\tfrac32 C_{XX}+\tfrac{\sqrt3}2 C_{ZX}
```
in the limit. The setting-independent, Bell-factorizing bound is $`2`$ . For the distinct test of Branciard et al.  take $`B_j^\pm=(\sqrt3 T_j\pm N_j)/2`$. The full complex directions are required. Substitution of the four vectors gives negative paired sums for each $`j`$ and therefore
``` math
L_3=\tfrac13\sum_j|E(T_j,B_j^+)+E(T_j,B_j^-)|
     =\tfrac{\sqrt3}2(C_{XX}+C_{ZZ})
```
in the limit. Indeed $`\sum_j T_j\otimes T_j`$ is $`\tfrac32(X\otimes X+Z\otimes Z)`$. No singlet symmetry is used.

For comparison, assume a setting-independent mixture with definite unit polarization vectors and local Malus means in each subensemble. Dichotomic positivity implies $`-1+|m_A+m_B|\le E\le1-|m_A-m_B|`$. Hence the absolute sum of two correlations at a common Alice setting is at most $`2-|m_B^+-m_B^-|`$. The three differences are components of one unit vector in the $`N_j`$ frame. The sum of their absolute values is at least one. Averaging proves $`L_3\le5/3`$. This is a restriction on that model class, not on all nonlocal theories. Inserting the rational correlations proves Proposition <a href="#prop:unread" data-reference-type="ref" data-reference="prop:unread">11</a>; the balanced choice gives $`S\simeq2.389897`$, $`L_3\simeq1.667195`$. Strict margins give the assertion for small positive times.

#### A conservative finite interval.

Use the rational choice, unit rates and a constant generator with chirality diagonal bounded by $`\Delta`$ in operator norm. In the Gram–Schmidt basis $`C`$ is tridiagonal. To bound its $`r'`$-th power from the first axis to $`i`$, mark the first visits to $`1,\ldots,i`$. The corresponding subdiagonals multiply to $`\sigma_i`$; between marks, powers compressed to the already visited interval, and after the last mark unrestricted powers, are bounded by powers of $`\|C\|`$. The resulting bound is $`\sigma_i\binom{r'}i\|C\|^{r'-i}`$. The geometry norms are at most $`3`$. Including the exponential factorial, successive majorants on one leg have ratio at most
``` math
\frac{9\|C\|\tau^2}{2(2r'+3)(r'+1-i)}.
```
Both $`\|C\|<10^{-3}`$ by the archived Frobenius norms. The multinomial identity for interleavings and scalar insertions therefore bounds the excess over the minimal terms by a relative series factor $`e^u-1`$, $`u=\Delta\tau+3\tau^2/1000`$, on the absolute majorants. After equalization the weighted column sums give at most $`(28\cdot3+12\cdot27+243)(9\cdot3+27)<36000`$ before the common scaling. Since $`\sqrt N>43`$, the relative vector error is at most $`36000u/(43(1-u))`$ for $`u<1`$. This is less than $`1/40000`$ throughout $`0<\tau\le10^{-7}`$ if $`\Delta\le1/4`$, or $`0<\tau\le10^{-3}`$ if $`\Delta=0`$. Both composites are contractions there by their squared column sums. Normalization costs at most twice the relative error in vector norm; each correlation costs at most twice that. Multiplying by four or two for the respective scores protects both margins. These intervals use a dimensionless clock, not a laboratory time.

## How much selection is necessary?

<div id="thm:success" class="theorem">

**Theorem 12** (Short-time cost for a single pair). *Fix the above product input, generator and family-resolved left-left output. Allow time-dependent local contractions to two qubits, including success branches of a separable trace-nonincreasing instrument. For the trine and paired settings above, even $`L_3\ge5/3`$ requires raw success $`O(\tau^{16})`$. Any CHSH excess bounded below by a fixed positive number requires success $`O(\tau^{12})`$. Both exponents are attainable. This is not a bound for joint readout, sheet access or multiple copies.*

</div>

<div class="proof">

*Proof.* First consider the unread Gram matrix $`G_4`$ on the first two axes of each side, ordered $`00,01,10,11`$. From the recurrence its four leading minors are
``` math
135/8,\quad 18954729/262144,\quad 129140163/32768,\quad
 2015880074338708359/109951162777600 .
```
In particular it is positive definite. For a two-qubit state $`\rho=LL^\dagger`$ use the decreasing singular values $`s_i`$ of $`L^t J_s L`$, where $`L`$ is square and $`J_s=Y\otimes Y`$. This spin flip is standard . A unitary change of factor preserves the singular values. Their squares are the eigenvalues of $`\rho J_s\bar\rho J_s`$. Under invertible local filtering they all scale together by $`A^tYA=(\det A)Y`$ on each leg. A singular local filter yields a separable success. For $`G_4`$ the invariant is
``` math
\frac{\sum_{i<j}s_i^2s_j^2}{(\sum_i s_i^2)^2}
 =\frac{13896010489}{257489264356}>\frac1{20}.
```
Thus $`s_1<5\sum_i s_i/6`$: otherwise the other three sum to at most $`s_1/5`$, making the ratio at most $`1/25+1/1250`$. On a normalized output $`\sum_i s_i\le\|L\|_{HS}^2=1`$ by the trace-norm product inequality.

For any maximally entangled vector $`\beta`$ let $`p=\langle\beta,\rho\beta\rangle>0`$, $`y=\rho\beta/\sqrt p`$. Then $`y`$ is $`L`$ on a unit vector, $`yy^\dagger\le\rho`$ and $`y=\sqrt p\,\beta+u`$ with $`u\perp\beta`$, $`\|u\|^2\le1-p`$. Since $`J_s\beta`$ is a phase times $`\bar\beta`$, the cross term vanishes, giving $`2p-1\le|y^t J_s y|\le s_1`$. Hence $`p<11/12`$. When the three paired signs agree, the operator $`(X\otimes X+Z\otimes Z)/2`$ is the difference of two Bell projectors, so $`L_3\le11\sqrt3/12`$. For mixed signs the signed sum of the three real planar axis projectors has singular values $`3/2,1/2`$. This gives $`L_3\le2/\sqrt3`$. Both ceilings are strictly below $`5/3`$. Even $`\sqrt3/2`$ bounds separable states, by applying Cauchy–Schwarz to the planar trine on a product and using convexity.

For a single branch with contractions $`A,B`$ on the family bases $`x_i,y_j`$, let
``` math
U=\max_i\tau^{2i}\|Ax_i\|,\qquad V=\max_j\tau^{2j}\|By_j\|
```
and let $`v`$ be the norm of the successful vector before tracing the matrix. Its leading expansion above has uniform error $`O(\tau^3UV)`$. Keeping just Alice’s zeroth input column gives a product across Alice versus Bob and the matrix, with discarded norm $`O(\tau^4V)`$. The other discard costs $`O(\tau^4U)`$. At a fixed gap above the separable bound, $`v=O(\tau^4\min(U,V))`$: otherwise on a subsequence one normalized approximation is product up to vanishing norm.

If $`v/\tau^8\to\infty`$ then both $`U/\tau^4,V/\tau^4\to\infty`$. Divide the weighted columns by $`U,V`$ and take compact subsequential limits. The two third columns vanish, with at least one unit column remaining on each side. After division by $`\tau^2UV`$ the leading vector cannot vanish by positivity of $`G_4`$. The normalized limit is a local filtering of that matrix, contradicting the ceiling. For CHSH, $`v/\tau^6\to\infty`$ similarly leaves only $`00`$, contradicting a fixed violation. Probabilities are squared norms.

For several success flags choose an intermediate fixed threshold strictly between the corresponding ceiling and the tested value. Convexity and the bounded scores force a positive fraction of success probability above it. The bounds for these branches are uniform by the same compactness argument after normalizing each operator to norm one. Restore their norms: the sum of products of squared norms is at most nine by taking the trace of the instrument inequality on the two three-dimensional families. This uses pre-setting flags with no subsequent selection.

Proposition <a href="#prop:unread" data-reference-type="ref" data-reference="prop:unread">11</a> attains the first power. For the other, use just the first two axes on both sides, equalize with the respective $`\operatorname{diag}(c_1,1)`$, then apply
``` math
\frac1{\sqrt{41}}\begin{pmatrix}2&0\\-6&1\end{pmatrix},
 \qquad
 \frac1{\sqrt{11}}\begin{pmatrix}1&0\\-3&1\end{pmatrix}.
```
With no final $`Y`$, Alice uses $`Z,X`$ and Bob $`(4X\pm3Z)/5`$. Direct multiplication with $`G_4`$ gives $`(C_{ZX},C_{XZ})=(46860288,38585616)/59727785`$, hence CHSH $`24255840/11945557>2`$. The leading vector is nonzero and of order $`\tau^6`$. ◻

</div>

A common classical control acting only by a mixture of local products cannot give these scores on the product input. This excludes neither other joint interactions nor contextual theories in general. It does not identify the shared matrix as the unique preparation. The physical requirements include coherent family access, transport to separated laboratories, the herald and the survival of the complex analyzers. The trine is a choice on the output qubits, not a proof that they are photon polarizations.

# What is explained and what is not

Under its declared hypotheses this framework:

- derives locality of the compressed coherent-preserving net;

- permits nonfactorizing states without confusing them with noncommuting spacelike observables;

- proves nonselective local no-signaling and average entanglement monotonicity for standard local instruments;

- makes Bell and temporal-Bell compatibility conditional on the supplied states, channels, and observables; and

- keeps common-ancestor and finite-speed propagation within standard local dynamics.

The finite construction selects one preparation by explicit choices. It does not prove that admissibility selects those choices, derive every measurement instrument, or produce a unique global history. Where asymptotic flatness fails, local algebras and states remain the appropriate framework.

# A later joint reading is not a Bell test

Two states can have the same marginals and different joint statistics even when neither is entangled. For instance, mix the classical pairs $`00,11`$ with equal weights and compare with an equal mixture of $`01,10`$. The individual bits are fair in both cases; an equality test separates them perfectly. A later interaction can implement such a test without enabling either component to signal to a spacelike separated laboratory.

The fixed charged example in is sensitive also to phases. On its specified space of histories a later charge measurement can recover distinctions lost when the particle and geometric states are retained separately. The detector acts after a new interaction. Its effect, transported back through that interaction, need not belong to either single-system algebra. This is a test of the sufficiency of the reduced description, not an entanglement criterion.

For the Bell comparison one must instead identify two laboratories, the settings available in each, the prepared state and the fate of every trial after settings are chosen. A success declared before the settings and a later conditioning on the measured outcomes are different operations. The geometric history calculation does not replace any of these requirements.

# Conclusion

AQFT reconciles entanglement with locality by separating algebraic commutation from state factorization. MTT adds a candidate coherent-sector restriction and, through the already-proved locality-descent theorem, a precise route from an upper local net to a compressed local net. The result supports the intended upper-world reading of Bell correlations: local dynamics and global nonseparability can coexist. Our product-input example gives a finite source conditional on a common mediator and local coherent filters; their physical realization remains to be established. Measurement remains an ordinary local physical process, governed by completely positive maps and their standard no-signaling and entanglement-monotonicity properties.

# Upper-Bundle Formulation and Interface Obligations

## The upper net is indexed by the causal base

The notation $`M_{10}`$ does not require six additional time directions. Let $`\pi:M_{10}\to Y^4`$ be the upper bundle over the causal base. Locality is assigned to base regions:
``` math
O\longmapsto\mathcal A_{10}(\pi^{-1}O).
```
If $`O_1,O_2\subset Y^4`$ are spacelike separated, the upper locality hypothesis is
``` math
[\mathcal A_{10}(\pi^{-1}O_1),
   \mathcal A_{10}(\pi^{-1}O_2)]=0.
```
Together with the decomposable projector and the algebra $`\mathcal A_{10}^P`$ defined in the main text, the Foundation locality theorem then gives the compressed local net. This paper uses that theorem; it does not reproduce or rename it.

## Upper states and lower nonfactorization

Let $`\omega_{10}`$ be a positive normalized functional on the upper algebra with support in the coherent sector. Its restriction to compressed observables defines
``` math
\omega_4(PAP|_{\operatorname{Ran}P})
 :=\omega_{10}(PAP),
 \qquad A\in\mathcal A_{10}^{P}(O),
```
provided this assignment is representation independent. Alternatively, a declared conditional expectation onto the compressed algebra may be used. These are the required state-descent data; an unspecified “natural lift” is not enough.

Neither a nonproduct invariant set nor a spectral gap proves that $`\omega_4`$ is entangled. Entanglement is established only after the restricted functional is shown to violate a separability criterion or an entanglement witness. Once that is done, the commutation calculation and the state nonfactorization remain logically independent.

## Why fixed-point contraction is not an entanglement theorem

An upper disturbance-and-relaxation model may have the schematic form
``` math
\begin{equation}
\label{eq:FP-measure}
 \Psi\longmapsto T_\tau(\Psi+\delta\Psi),
 \qquad T_\tau=P\Phi_\tau.
\end{equation}
```
A contraction estimate for $`T_\tau`$ controls distance in its declared configuration norm. It does not by itself control an entanglement monotone of a reduced density operator. To obtain such a statement one must supply:

1.  the map from upper configurations or states to the bipartite lower state;

2.  the localized outcome maps generated by the disturbance and relaxation;

3.  complete positivity, normalization, and domain control for those maps;

4.  the relation between the upper contraction metric and a chosen lower entanglement measure; and

5.  either an exact monotonicity theorem or a controlled error bound.

The q79 one-anchor recorder completes an operational probability interface on one restricted output algebra, but it does not yet provide this general bipartite interface.

## Common ancestors are local channels

For three systems $`A,B,C`$, sequential local interactions $`U_{AC}`$ and $`U_{BC}`$ can leave the reduced state
``` math
\rho_{AB}
 =\operatorname{Tr}_C\!\left[
 U_{BC}U_{AC}\rho_{ABC}U_{AC}^\ast U_{BC}^\ast
 \right]
```
nonseparable even when $`A`$ and $`B`$ never interact directly. Calling $`C`$ a common coherence ancestor is compatible with MTT, but the displayed local channels are the mechanism. Their causal ordering and support must be derived from the selected dynamics.

## Dependency and status table

<div class="center">

| Object | Status in this paper |
|:---|:---|
| Upper locality | Supplied hypothesis on the upper net |
| Locality descent | Imported exact theorem from the Foundation owner |
| Nonfactorizing state | Conditional on an explicitly restricted upper state |
| Bell violation | Explicit finite preparation; physical realization open |
| Local no-signaling | Exact for a nonselective local CPTP instrument |
| Entanglement change | Average monotonicity for a declared entanglement monotone |
| MTT measurement source | Restricted recorder and conditional joint protocol; general bipartite interface open |

</div>

#### Reproducing the family check.

For each of the down and charged-lepton first-pass matrices in the charged Yukawa profile, form the three Gram determinants $`d_1,d_2,d_3`$ of the successive initial columns of $`(z,Cz,C^2z)`$. With $`d_0=1`$, $`\sigma_i^2=d_{i+1}/(d_i d_1)`$. The profile byte identifier (SHA-256, two consecutive halves) is

<div class="center">

9648804f5b9f0867ccfa55b3b1bc9cc1
1332576d41e573b5900c4caafca90ad9

</div>

The score proof uses only nonvanishing of the required residuals; the reported probability coefficient and the explicit interval also use the indicated family data. Neither is required as a premise for the locality result.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The locality discussion depends on algebraic commutation, state nonfactorization, and the supplied measurement model. The mapped open ledger proves none of these statements; it is recorded only to delimit later claims of complete MTT-to-physics descent.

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

#### Open boundary (not evidence of closure).

- (*open*).

  Current 2/9 strict no-knob upgrade ledger.

No imported row changes theorem ownership or promotes a neighboring claim: all local statements retain their stated hypotheses, domains, and limitations.

<div class="thebibliography">

99

R. Haag, , Springer, 2nd ed., 1996.

R. Brunetti, K. Fredenhagen, and R. Verch, The generally covariant locality principle: A new paradigm for local quantum field theory, , 237:31–68, 2003.

S. Hollands and R. M. Wald, Local Wick polynomials and time ordered products of quantum fields in curved spacetime, , 223:289–326, 2001.

J. S. Bell, On the Einstein Podolsky Rosen paradox, , 1:195–200, 1964.

J. F. Clauser, M. A. Horne, A. Shimony, and R. A. Holt, Proposed experiment to test local hidden-variable theories, , 23:880–884, 1969.

B. S. Tsirelson, Quantum generalizations of Bell’s inequality, , 4:93–100, 1980.

A. J. Leggett and A. Garg, Quantum mechanics versus macroscopic realism: Is the flux there when nobody looks?, , 54:857–860, 1985.

E. H. Lieb and D. W. Robinson, The finite group velocity of quantum spin systems, , 28:251–257, 1972.

G. Vidal, Entanglement monotones, , 47:355–376, 2000.

P. Nero, The Projection–Admissibility Principle: Descent, Recovery, and Structural Constraints, Modal Triplet Theory preprint, 2026.

P. Nero, Fixed Points III: Disturbance–Damping Balance and Stability, Preprint, 2025.

P. Nero, Fixed Points V: Curvature Coupling and Admissibility Barriers, Preprint, 2025.

P. Nero, Fixed Points VI: Formal Synthesis and Physical Interpretations, Preprint, 2025.

P. Nero, Modal Triplet Theory: From MTT to Quantum Field Theory on Curved Spacetime, Preprint, 2025.

P. Nero, Measurement as Disturbance and Stabilization in Modal Triplet Theory, Preprint, 2025.

P. Nero, Temporal Bell Inequalities and Global Consistency, Preprint, 2025.

P. Nero, Modal Fixed Points, Bell’s Beables, and the Limits of Factorization, Preprint, 2025.

P. Nero, *The Q79 Construction in Modal Triplet Theory*, version 4, <https://doi.org/10.5281/zenodo.25507469>. The finite composition and filters used here are specified in Section <a href="#sec:unread" data-reference-type="ref" data-reference="sec:unread">9</a>.

C. Branciard et al., Testing quantum correlations versus single-particle properties within Leggett’s model and beyond, equation (5), <https://arxiv.org/abs/0801.2241>.

W. K. Wootters, Entanglement of formation of an arbitrary state of two qubits, <https://arxiv.org/abs/quant-ph/9709029>.

F. Verstraete, J. Dehaene and B. De Moor, Local filtering operations on two qubits, <https://arxiv.org/abs/quant-ph/0011111>.

P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 11 (2026). <https://doi.org/10.5281/zenodo.25507468>

</div>
