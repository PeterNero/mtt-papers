---
abstract: |
  We replace the former noninvertibility obstruction by a typed theory of projection, descent, recovery, and admissibility. For an upper evolution $`\Phi_t`$, an initial reduction $`P_0`$, and a final reduction $`P_t`$, four different questions arise. A right section selects one compatible upper representative; a left decoder recovers the actual upper input; an autonomous reduced map exists exactly when upper evolution respects the initial equivalence classes; and an effective merger is noninjectivity of that reduced map. Noninjectivity of a cross-level projection does not forbid a right section. We prove the correct factor-through theorem, a valid no-right-section criterion for a genuinely contractive reduced self-map, a section-conditioning diagnostic, and locality descent for fiberwise coherent compression of a local operator net. Probability requires an upper measure and disintegration; entropy, irreversibility, and an arrow of time require additional structures. Applications to open systems, Wilsonian reduction, exterior gravity, and MTT are consequently reconstructions or conditional realizations rather than corollaries of noninjectivity alone. A two-visit example tests the predictive sufficiency of persistent particle labels under a specified class of observations. For a specified terminal particle experiment a quadratic test bounds each charge space individually, and an open set of future probabilities gives an obstruction even to nonlinear compression.
current_version: "v8"
date: 31 December 2026
generated_from_main_tex_sha256: c28d94a4d93d94dcfbf2bd8a87b97815e05b309d9e4c608f73b6594cccf5719b
paper_id: the-projection-admissibility-principle-descent-recovery-b0fd6e59
release_state: edition
title: "The Projection–Admissibility Principle Descent, Recovery, and Structural Constraints on Effective Description"
author:
- Peter Nero
---

# The Projection–Admissibility Principle Descent, Recovery, and Structural Constraints on Effective Description

Peter Nero. 31 December 2026

## Abstract

We replace the former noninvertibility obstruction by a typed theory of projection, descent, recovery, and admissibility. For an upper evolution $`\Phi_t`$, an initial reduction $`P_0`$, and a final reduction $`P_t`$, four different questions arise. A right section selects one compatible upper representative; a left decoder recovers the actual upper input; an autonomous reduced map exists exactly when upper evolution respects the initial equivalence classes; and an effective merger is noninjectivity of that reduced map. Noninjectivity of a cross-level projection does not forbid a right section. We prove the correct factor-through theorem, a valid no-right-section criterion for a genuinely contractive reduced self-map, a section-conditioning diagnostic, and locality descent for fiberwise coherent compression of a local operator net. Probability requires an upper measure and disintegration; entropy, irreversibility, and an arrow of time require additional structures. Applications to open systems, Wilsonian reduction, exterior gravity, and MTT are consequently reconstructions or conditional realizations rather than corollaries of noninjectivity alone. A two-visit example tests the predictive sufficiency of persistent particle labels under a specified class of observations. For a specified terminal particle experiment a quadratic test bounds each charge space individually, and an open set of future probabilities gives an obstruction even to nonlinear compression.

# Revision note: Version 8

**Supersedes.** Version 7.

**Reason.** Predictive sufficiency does not by itself quantify which reductions are too small.

**Resolution.** Bound both charge spaces separately and give a perturbation margin for continuous encodings.

**Retained content.** The original quotient principle and its specified physical scope are retained.

**Remaining boundary.** The dimension result requires the stated future controls and counts every information path.

# How to Read the Principle

A projection deliberately forgets distinctions. The central issue is not whether information was forgotten, but which later questions can still be answered from what remains. Four questions recur throughout the paper:

**Choose a representative.** Required equation: $`T_tS_t=\operatorname{id}`$. Failure means that some final reduced states have no admissible upper representative, or none with the requested regularity.

**Recover the actual input.** Required equation: $`D_tT_t=\operatorname{id}`$. Failure means that distinct upper inputs have become indistinguishable at the final reduced level.

**Evolve autonomously.** Required equation: $`F_tP_0=P_t\Phi_t`$. Failure means that the initial reduced state omits distinctions that influence the later reduced state.

**Detect a merger.** Required relation: $`F_t(y)=F_t(y')`$ for $`y\ne y'`$. Its occurrence means that distinct initial reduced states have the same final reduced image.

The equations point in different directions and therefore cannot be replaced by one slogan about invertibility.

## Object picture: what the reduced state remembers

For the projection $`P_0(x,h)=x`$, the coordinate $`h`$ is hidden. If upper evolution changes the visible coordinate by an amount depending on $`h`$, two upper states represented by the same $`x`$ can have different visible futures. Autonomous descent then fails because the reduced state has forgotten something needed for prediction. A representative section can still choose, for example, $`h=0`$; that choice does not recover the hidden value that was actually present.

This memory picture is useful across the applications. Initial system–environment correlations, eliminated ultraviolet couplings, interior boundary data, and complementary coherent modes can all act as an $`h`$-type variable. Whether they matter is decided by the factor-through condition, not by the mere fact that a projection was used.

## Argument map

Sections 2–4 type the maps and prove the descent/recovery classification. Section 5 gives the genuine diameter obstruction. Sections 6 and 7 treat stable continuation and chart boundaries. Sections 8 and 9 explain which measure and temporal data must be added for stochastic or irreversible interpretations. Section 10 proves the separate locality-descent statement. The final applications then show how the same distinctions change the interpretation of open systems, Wilsonian reduction, exterior gravity, and MTT.

# Scope and correction of the former obstruction

The previous version argued that a noninjective map cannot have a right inverse. That statement is false. A surjection may be highly noninjective and still admit a section. For example,
``` math
r:\mathbb R^2\to\mathbb R,\qquad r(x,z)=x,
 \qquad s(x)=(x,0)
```
satisfies $`r\circ s=\operatorname{id}_{\mathbb R}`$.

The mistake was a type error. A right inverse chooses one preimage; it does not recover the preimage that was actually supplied. Actual microscopic recovery is a left-inverse condition. Autonomous effective evolution is a third condition, namely factorization through the initial reduction. This paper keeps those objects separate.

The results are structural set-theoretic, topological, metric, measure-theoretic, or operator-algebraic theorems according to the hypotheses stated in each section. No probability, entropy, Hilbert structure, geometry, or physical time is inferred from a bare map of sets.

# Typed projection and evolution data

Let $`A`$ be an admissible upper state domain and let
``` math
\Phi_t:A\to X_t
```
be an upper evolution map. Invertibility of $`\Phi_t`$ is not needed for the basic typing results. Let
``` math
P_0:A\to Y_0,
 \qquad
 P_t:\Phi_t(A)\to Y_t
```
be surjective reduction maps onto their declared effective images, and define the cross-level output map
``` math
T_t=P_t\circ\Phi_t:A\to Y_t.
```

The fibers of $`P_0`$ define the initial effective equivalence relation
``` math
x\sim_0x'\quad\Longleftrightarrow\quad P_0(x)=P_0(x').
```

<div class="definition">

**Definition 1** (Representative section). A representative section for $`T_t`$ is a map $`S_t:Y_t\to A`$ satisfying
``` math
T_t\circ S_t=\operatorname{id}_{Y_t}.
```
It chooses one upper state compatible with each final effective state.

</div>

<div class="definition">

**Definition 2** (Exact upper decoder). An exact decoder is a map $`D_t:T_t(A)\to A`$ satisfying
``` math
D_t\circ T_t=\operatorname{id}_A.
```
It recovers the actual upper input from the final effective output.

</div>

<div class="definition">

**Definition 3** (Autonomous reduced evolution). An autonomous reduced evolution is a map $`F_t:Y_0\to Y_t`$ satisfying
``` math
F_t\circ P_0=P_t\circ\Phi_t.
```

</div>

<div class="definition">

**Definition 4** (Effective merger). If $`F_t`$ exists, an effective merger occurs when distinct initial effective states $`y\ne y'`$ satisfy $`F_t(y)=F_t(y')`$.

</div>

These four definitions have different domains and equations. They are not interchangeable notions of inversion.

# Projection–descent and recovery theorem

<div id="thm:main" class="theorem">

**Theorem 5** (Projection–descent and recovery). *For the typed data above:*

1.  *A set-theoretic representative section $`S_t`$ exists if $`T_t`$ is surjective and the relevant choice principle is available. A continuous, measurable, local, or Lipschitz section requires a theorem in that category.*

2.  *An exact decoder $`D_t:T_t(A)\to A`$ exists only if $`T_t`$ is injective. Conversely, if $`T_t`$ is injective, its inverse on $`T_t(A)`$ is an exact decoder.*

3.  *An autonomous reduced evolution $`F_t`$ exists if and only if <a id="eq:factor"></a>
    ``` math
    \begin{equation}
     P_0(x)=P_0(x')
     \quad\Longrightarrow\quad
     P_t(\Phi_t x)=P_t(\Phi_t x')

    \end{equation}
    ```
    for all $`x,x'\in A`$. When it exists, $`F_t`$ is unique.*

4.  *If [(4.1)](#eq:factor) holds and there are $`x,x'\in A`$ with $`P_0(x)\ne P_0(x')`$ but $`P_t(\Phi_t x)=P_t(\Phi_t x')`$, then $`F_t`$ is noninjective. The prior effective state cannot be decoded uniquely from the final effective state.*

</div>

<div class="proof">

*Proof.* The first item is the definition of a section of a surjection. If $`D_tT_t=\operatorname{id}_A`$ and $`T_t(x)=T_t(x')`$, applying $`D_t`$ gives $`x=x'`$, proving the second item. For the third, necessity follows by applying $`F_t`$ to equal initial effective states. Under [(4.1)](#eq:factor), define
``` math
F_t(P_0x):=P_t(\Phi_tx).
```
The implication makes the value independent of the representative; surjectivity of $`P_0`$ gives existence and uniqueness. The last item follows directly from the definition of $`F_t`$. ◻

</div>

<div class="corollary">

**Corollary 6** (Noninjectivity does not obstruct representative selection). *Noninjectivity of $`T_t`$ rules out an exact decoder, not a representative section. Surjectivity is the set-theoretic gate for a right section.*

</div>

The load-bearing part of Theorem [4.1](#thm:main) is item 3. It asks whether the upper evolution maps every initial projection fiber into one final projection fiber. If so, all upper representatives of one reduced state give the same reduced future and $`F_t`$ is well defined. If not, choosing a section can manufacture one representative-dependent trajectory, but it cannot turn that trajectory into an autonomous law on $`Y_0`$.

<a id="sec:q79-proj-test"></a>

## A matched projection that loses its evolution law

Consider a two-parameter family of positive Hermitian profiles in the Full Q79 finite link calculation. We use the inverse-shift convention of *The Proto-Spinor* and consider only the stated moving family, not a perturbation of the fixed construction. Set
``` math
B=\begin{pmatrix}x&0&0\\0&d&u\\0&u&d\end{pmatrix},
 \quad x=\sqrt{3-2r},\quad (d,u)=\sqrt r(\cos\theta,\sin\theta),
 \quad 0<r<3/2,\quad |\theta|<\pi/4 .
```
The eigenvalues are $`x,d+u,d-u>0`$. With $`Y=B^2`$ its trace is three. The two link coefficients on these profiles are $`(Y_{22}+Y_{33})/2`$ and $`-\bar\omega Y_{22}-\omega Y_{33}`$, where $`\omega=e^{2\pi i/3}`$. Both equal $`r`$. In the seed frame the four links are $`(r e_1,r e_2,r e_2,r e_1)`$, with $`e_i`$ the coordinate vectors. Thus equality of all four links is precisely equality of $`r`$ here.

For a concrete evolution put $`D=r(3-2r)`$, $`C=\cos\theta`$ and $`c\ge0`$. Use the restricted energy and metric
``` math
E=\frac{3-r+4r(1-C^2)-2\sqrt D\,C}{3}+cr,\qquad
 ds^2=\frac{dr^2}{2D}+\frac{2r}{3}\,d\theta^2 .
```
The metric is $`\operatorname{Tr}((dB)^2)/3`$. Negative gradient flow in stabilization time gives $`\dot r=-2D E_r`$ and $`\dot\theta=-(4C+\sqrt D/r)\sin\theta`$. At $`r=1`$, changing $`(\cos\theta,\sin\theta)`$ from $`(1,0)`$ to $`(4/5,3/5)`$ changes $`\dot r`$ by $`-62/75`$, independently of $`c`$. This already violates [(4.1)](#eq:factor) for small positive times.

In fact sampling later does not rescue the law on this domain. Let $`r_*`$ minimize $`E(r,0)`$. Its derivative is strictly increasing from a negative divergence to a positive one, with $`(3-4r_*)/\sqrt{D_*}=3c-1`$ and $`r_*\le1`$. The state $`(r_*,0)`$ is stationary. For any other allowed angle,
``` math
3 E_r(r_*,\theta)=(1-C)\{4(1+C)+3c-1\}>0 .
```
The second trajectory starts inward and cannot first return to $`r_*`$ with negative speed. Its angle decreases in absolute value and cannot reach zero in finite time by uniqueness. Near $`r=0`$ the radial velocity points inward toward the domain, uniformly on the angle interval. Hence both trajectories persist and remain separated in readout for every finite positive time. Keeping $`C`$ restores a closed law since $`\dot C=(4C+\sqrt D/r)(1-C^2)`$. This is a sufficient extra reading for this family, not a proof of its minimality or of a new physical degree of freedom.

# A valid no-right-section obstruction

There is a correct obstruction when the map in question is a self-map of the same reduced space and its image is provably too small.

<div id="thm:diameter" class="theorem">

**Theorem 7** (Finite-diameter contraction obstruction). *Let $`(Y_A,d)`$ have finite positive diameter $`D`$, and let $`G:Y_A\to Y_A`$ satisfy
``` math
d(Gy,Gy')\le\kappa d(y,y')+c\varepsilon,
 \qquad0\le\kappa<1,\quad c\varepsilon\ge0.
```
Then
``` math
\operatorname{diam}G(Y_A)\le\kappa D+c\varepsilon.
```
If $`(1-\kappa)D>c\varepsilon`$, then $`G`$ is not surjective and therefore has no right section $`S:Y_A\to Y_A`$ with $`G\circ S=\operatorname{id}_{Y_A}`$.*

</div>

<div class="proof">

*Proof.* Take the supremum of the displayed inequality over all pairs. Under the strict condition the image diameter is smaller than $`D`$, whereas a surjective image would equal $`Y_A`$ and have diameter $`D`$. ◻

</div>

This theorem concerns a reduced self-map $`G:Y_A\to Y_A`$. It does not apply to a cross-level map $`T_t:A\to Y_t`$ merely because that map is noninjective. Moreover, the additive-error inequality is not a Banach contraction. Banach requires a genuine Lipschitz constant below one on a complete invariant domain.

# Stable representative continuation

Suppose $`A,Y_t`$ are metric spaces. For all Lipschitz right sections define the best section condition number
``` math
\kappa_{\rm sec}(t)
 :=\inf\{\operatorname{Lip}(S_t):T_tS_t=\operatorname{id}_{Y_t}\},
```
with $`\kappa_{\rm sec}(t)=+\infty`$ if no Lipschitz section exists.

<div class="proposition">

**Proposition 8** (Section-conditioning diagnostic). *Fix an interval $`I`$. Then $`\sup_{t\in I}\kappa_{\rm sec}(t)<\infty`$ holds if and only if the sections can be chosen with a common finite Lipschitz bound. Any larger finite bound is admissible. Blow-up or loss of surjectivity obstructs such a choice.*

</div>

<div class="proof">

*Proof.* Take $`K`$ strictly above the supremum. At each $`t`$ the admissible bounds form a nonempty set with infimum strictly below $`K`$. Choose one such section with a bound below $`K`$. Conversely, any common bound controls every infimum. Without surjectivity the set of sections is empty. ◻

</div>

This controls the spatial Lipschitz constants. It gives no continuity of $`t\mapsto S_t`$ and requires no minimizer. An obstruction to such a choice alone carries no physical singularity or reset rule.

For spectral projections, a parallel diagnostic is failure of bounded norm-resolvent continuation of the selected Riesz projector. These two diagnostics are related only when a realization proves the relation.

# Admissibility without automatic selection

Let $`m_j(t,x)`$ be declared continuous margins and define
``` math
A_t^\delta=\{x:m_j(t,x)\ge\delta\text{ for every }j\}.
```
The margins may record operator domains, spectral separation, complementary damping, leakage, contraction, truncation error, section conditioning, or physical hyperbolicity. A first exit from $`A_t^0`$ means that at least one declared description condition fails.

Exit does not imply that $`T_t`$ has no set-theoretic section; the failed margin must be identified. Nor does exit select a new state. One must stop the reduced description, derive continuation from upper dynamics, or add a hybrid reset law. A reset is new continuation data and must prove conservation, measurability, and any assigned probabilities.

# Measure-dependent stochastic reduction

Projection does not create a probability measure. A stochastic reduced law can be induced only after preparation or invariant measure data are supplied.

<div id="thm:kernel" class="theorem">

**Theorem 9** (Measure-dependent reduced kernel). *Let $`A,Y_0,Y_t`$ be standard Borel spaces, let $`P_0`$ and $`T_t=P_t\circ\Phi_t`$ be measurable, and let $`\mu`$ be a probability measure on $`A`$. Let $`\{\mu_y\}`$ be a regular conditional distribution of $`x`$ given $`P_0(x)=y`$. Then
``` math
K_t(y,B)
 :=\mu_y\bigl(\{x:P_t(\Phi_tx)\in B\}\bigr)
```
defines a Markov kernel from $`Y_0`$ to $`Y_t`$, up to the usual $`(P_0)_\#\mu`$-null sets. If autonomous descent holds, then
``` math
K_t(y,\cdot)=\delta_{F_t(y)}
```
for almost every $`y`$.*

</div>

<div class="proof">

*Proof.* Regular conditional distributions exist on standard Borel spaces. Measurability and countable additivity pass through the measurable preimage defining $`K_t`$. Under descent the factor $`F_t`$ is measurable. Indeed for any Borel target set the preimage under $`T_t`$ and its complement are saturated. Their images under $`P_0`$ are disjoint analytic sets covering $`Y_0`$, so separation makes both Borel. The law of $`T_t`$ given $`P_0`$ is therefore the point mass at $`F_t(y)`$ for almost every $`y`$. Uniqueness of the conditional distribution up to a marginal null set gives the same conclusion for the prescribed version $`\mu_y`$. ◻

</div>

Different upper measures, even with the same projection fibers, may induce different kernels. Fiber cardinality alone does not determine weights and does not imply the Born rule.

# Information, entropy, and temporal direction

Noninjectivity states only that some distinctions are absent from the reduced state. Quantitative information requires a sigma-algebra, coding, metric, or probability measure. Entropy requires a specified entropy functional and state. Monotone entropy production requires a dynamical theorem such as data processing for a declared stochastic channel, a coarse-graining inequality, or a thermodynamic balance law.

Likewise, failure of an exact decoder does not by itself establish an arrow of time. A temporal arrow requires an oriented evolution family and an asymmetric property such as a semigroup without inverse in the chosen category, a monotone Lyapunov/entropy functional, or a boundary condition. A representative section is not a reverse-time evolution.

Universality also needs more than equivalence classes. It requires stability of reduced laws under a declared class of microscopic perturbations, for example the basin-local contraction estimate of the corrected Foundation and Fixed Points spine.

# Locality descent under coherent compression

Let $`\pi:M_{10}\to Y_4`$ be the canonical physical bundle and let
``` math
P=\int_{Y_4}^{\oplus}P_x\,d\mu(x)
```
be a decomposable fiberwise coherent projector. Suppose $`O\mapsto\mathcal A_{10}(\pi^{-1}O)`$ is an upper local net. Define
``` math
\mathcal A_{10}^P(O)
 =\{A\in\mathcal A_{10}(\pi^{-1}O):[A,P]=0\}
```
and
``` math
\mathcal A_4(O)
 =\{PAP|_{\operatorname{Ran}P}:A\in\mathcal A_{10}^P(O)\}.
```

<div id="thm:locality" class="theorem">

**Theorem 10** (Fixed-point locality descent). *If the upper net is isotonic, then $`\mathcal A_4`$ is isotonic. If upper observables assigned to spacelike separated base regions commute, then their compressed coherent observables commute. Thus microcausality descends on the $`P`$-compatible subalgebra.*

</div>

<div class="proof">

*Proof.* Upper inclusion immediately gives compressed inclusion. For compatible $`A,B`$, commutation with $`P`$ gives
``` math
[PAP,PBP]|_{\operatorname{Ran}P}=P[A,B]P|_{\operatorname{Ran}P},
```
which vanishes for spacelike separated upper observables. ◻

</div>

This theorem does not imply state factorization. Entangled or otherwise nonfactorizing states may restrict to the descended net. A projection nonlocal over the base, or an observable not preserving $`\operatorname{Ran}P`$, lies outside this theorem.

Thus coherent compression preserves locality only for the algebra on which the displayed commutation calculation is legal. The theorem transports an existing upper microcausal relation; it does not create spacetime locality from an arbitrary projector and does not force the compressed state to be unentangled.

# Corrected realizations

## Open quantum systems

For a system and environment, partial trace
``` math
P(\rho_{SE})=\operatorname{Tr}_E\rho_{SE}
```
is noninjective but surjective onto system density matrices when an environment state is available. The assignment $`S(\rho_S)=\rho_S\otimes\sigma_E`$ is a representative section. It is not an exact decoder of the actual correlated state $`\rho_{SE}`$.

A state-independent reduced channel exists only under assignment and compatibility conditions. Initial system–environment correlations can make the future reduced state depend on more than $`\rho_S`$, violating the descent criterion. Probabilities are already supplied by the quantum state and Born rule; they are not derived from noninjectivity of partial trace.

## Wilsonian reduction

Integrating out high-frequency modes maps UV actions or measures to lower-scale effective data. Distinct UV inputs may have the same IR image, so exact UV decoding generally fails. A representative UV completion, when it exists, is a section and is nonunique. Autonomous RG evolution requires a selected theory space and closure or controlled truncation; it does not follow from coarse graining alone. Universality requires a fixed-point/basin stability theorem.

## Exterior gravity

Restriction of a global solution to an exterior domain can be noninjective. An exterior-to-global extension, where constraint-compatible extensions exist, is a representative section rather than recovery of the actual interior. Autonomous exterior evolution requires boundary conditions, flux data, and a well-posed domain. Horizon area or entropy is not obtained from noninjectivity alone.

## Modal Triplet Theory

In the corrected MTT Foundation, $`P`$ is the joint coherent spectral projector and $`R_\tau`$ is the stabilization flow. An autonomous coherent map exists exactly when $`P R_\tau`$ is constant on the relevant initial $`P`$-fibers. Exact invariance is a sufficient special case. FP I–VI provide conditional fixed-point, damping, curved-projector, covariance, and admissibility results.

The internal gap and Riesz-projector continuation can support stable coherent reduction. They do not by themselves derive a measure, Born weights, entropy, a reset outcome, quantum field theory, gravity, or cosmology. MTT is therefore a conditional realization of the typed framework only to the extent that each gate is verified.

<a id="sec:q79-relative-test"></a>

## A nearest representative can still lose the next reading

Consider the internal example of Full Q79 \[[5](#ref-q79two)\]. In its particle frame let $`C`$ be conjugation by a cyclic shift times a diagonal matrix of cube roots of unity. For the specified real-linear link response, require a skew relative generator and zero second variation of the matched particle overlap at two positions for every input, with at least one nonzero weight. The linearized curvature then acts on the unit by $`I-C`$. For any positive clock-invariant inner product the unique nearest flat coefficient is
``` math
P_C x=\tfrac13(x+Cx+C^2x).
```
Here the coefficient follows from the curvature comparison. This settles a choice of representative for this particular finite reduction. Equation [(4.1)](#eq:factor) asks a further question.

Let $`E_j`$ be the diagonal matrix with its single unit in position $`j`$, indexed from zero. The clock cycles the three $`E_j`$, so $`P_C E_j=I/3`$. A clock step descends since $`P_C C=P_C`$. Now consider the elementary filter $`T(y)=E_0 y E_0`$. Then
``` math
P_C T(E_0)=I/3,\qquad P_C T(E_1)=0 .
```
The same initial reading permits two distinct final readings. The filter is an example of a map on the coefficient space. Deciding descent for an interacting theory requires its actual upper map. Likewise, a fixed coefficient under an internal clock does not by itself establish equilibrium of a time evolution.

## Which histories can be merged?

Let the future experiments be labelled by controls and measurable outcomes. For an admissible history $`h`$ write $`p_h(E\mid u)`$ for its prediction. Retain the allowed control domain as part of the data. Define $`h\sim h'`$ when the domains and all these numbers agree. This is the coarsest state sufficient for those predictions: any sufficient map taking $`h,h'`$ to the same value identifies only equivalent histories, whereas the family of predictions itself is constant on each equivalence class. If the tests include each prefix followed by any admissible continuation, equality passes to a conditional history by dividing the joint probability by the common positive prefix probability. This proves descent of the controlled update on those branches. There is no assertion on a zero-probability branch. With absolute prediction tolerance $`\epsilon`$, even one later event with difference greater than $`2\epsilon`$ excludes a merger. Approximate agreement need not be an equivalence relation.

#### A finite comparison with a common clock.

For a separate linear amplitude test take the two right-return squares of Full Q79. Write $`T_M X=(MX+XM)/2`$, $`R=I-E_{00}+E_{10}+E_{02}`$, $`S=\operatorname{diag}(0,-\bar\omega,-\omega)`$ with $`\omega=e^{2\pi i/3}`$, and
``` math
A=T_R^*T_R,\quad B=T_S^*T_S,\quad j=I/\sqrt3 .
```
These act on the nine complex matrix coordinates. The two words $`v=ABj`$, $`w=BAj`$ have centre amplitudes one. Directly,
``` math
\langle j,A(v-w)\rangle=1/12,\qquad
 \langle j,B(v-w)\rangle=-1/6 .
```
The two histories thus give different future readings even though the current amplitude agrees. The inputs here are not renormalized, and the measurements are complex return amplitudes. A test of probabilities alone requires hypotheses of its own.

Suppose the data include the inner products of all reached words. Their Gram rank is a lower bound on any linear amplitude realization. Let $`K=(j,Aj,\ldots,A^5j)`$. Row reduction gives rank six, with $`A^6j`$ and all columns of $`BK`$ in its span. Hence exactly six coordinates realize these data. If each operation acts on an independent copy, the joint data instead contain the Gram product
``` math
(K^*K)\otimes(K_2^*K_2),\qquad K_2=(j,Bj).
```
Its rank is twelve and $`B^2j=Bj`$, so this count too is exact. The latter data cannot live on one nine-dimensional linear factor. The rank comparison does not fix a physical budget or select the common realization. The comparisons require mixed words, not just the separate one-particle spectra. The finite rank and moment tests are in the 24 December 2026 calculation supplement *How much memory must an admissible reduction retain?*

# Scoped projection–admissibility theorem

<div id="thm:scope" class="theorem">

**Theorem 11** (Scoped principle). *For typed upper evolution and reductions, impose the hypotheses of each cited result in its own category.*

1.  *Representative selection, exact recovery, autonomous descent and effective merger obey Theorem [4.1](#thm:main).*

2.  *For a bounded reduced space a self-map whose image has strictly smaller diameter has no right section.*

3.  *Uniform spatial Lipschitz selection is equivalent to bounded section conditioning.*

4.  *The measurable data of Theorem [8.1](#thm:kernel) induce a reduced Markov kernel, deterministic almost surely under descent.*

5.  *Upper locality descends to the compatible compression of Theorem [10.1](#thm:locality).*

</div>

<div class="proof">

*Proof.* The first item is the typed factorization criterion. For the second, a right section would force the image to be the entire space and hence have the same diameter. The section bound proved above gives the third. Pushing the conditional measures forward gives the fourth, and the compressed commutator identity gives the fifth. ◻

</div>

These implications use no identification of a section with a spectral projector. A particular spectral model must justify that identification. Noninjectivity alone supplies no probability rule, entropy production, arrow of time, universality class, geometry or Hilbert structure.

# Is the particle label a sufficient state?

A candidate reduction should be tested after every allowed continuation, not after every imaginable mathematical operation. For a family of histories $`h`$ let $`p(h)`$ be the proposed state and $`C_b(h)`$ the predicted count for a specified next preparation and control $`b`$. The test is whether $`C_b`$ is constant on each fibre of $`p`$ for every such $`b`$. For a probabilistic continuation compare the corresponding conditional laws on their declared domains; a difference of expectations already suffices to refute equality.

The distinction matters in the common-geometry example of \[[6](#ref-QMotion)\]. After the first input has been removed the next particle can be prepared with exactly the same label as in an empty trial. In a class of signed interactions the common geometry nevertheless changes a later ordinary count for some controls. If those controls are physical, the label alone cannot be the full predictive state. A smooth local comparison preserving the canonical charge can instead leave matter insensitive to that history. It follows that admissibility rules out a particular identification once its contrary observation is available. It cannot supply the actual current, the allowed tangent directions or the observation itself. The same reasoning does not require the entire past to be stored if a smaller state distinguishes all allowed futures.

# How small can a sufficient realization be?

The particle example now permits three different answers to this question. They concern different classes of reduction. Use the no-hopping, negligible-reader-load law of \[[6](#ref-QMotion)\]. There is one persistent target, a known clock and common background, fresh participants with two possible settings and just a final spatial test. The complete assumptions about the launch, interval and interaction matter. In particular a visitor that departs unread is traced out, not replaced by a measurement of the target.

## Two charge sectors cannot trade capacity freely

The real probability table of pasts against futures has rank $`N=d_1^2+d_2^2`$, for $`(d_1,d_2)=(54,54)`$ or $`(54,45)`$. A two-sector matrix state with linear continuation effects therefore requires at least that sum of squares. Here is a stronger result without supplying the two sizes of the competitor.

Assume silent evolution is unitary in each sector. In silent frames, a visit at $`t`$ starts with the identity and no linear term. Divide the quadratic coefficient by the positive reference factor $`5x(t)^2`$; call the resulting map $`M'_a(t)`$ in the trial. Suppose the setting enabling $`a`$ to $`b`$ has no transfer out of $`b`$, and on that input
``` math
M'_a(t)\big(M'_a(t)+c(t)I\big)=0,\qquad c(t)\ge0
```
for some continuous function. Interchange the sectors for the other setting. This includes a parallel stay proportional to the negative double commutator with an orthogonal projection. There is no requirement on the eligible switch beyond the specified linear state model. All future tests must factor through this matrix pair, without another record or bypass.

Insert the displayed polynomial between pasts and futures, letting $`t`$ vary over a reserved gap. The square is obtained as a limit of quadratic coefficients from two distinct visits. The same linear combinations may be used on both tables, whether or not $`c`$ is known by the observer. The trial rank with these continuations is at most $`(d'_a)^2`$: every vector in the $`b`$ input block drops out. In the reference, the spanning pasts and futures of \[[6](#ref-QMotion)\] give rank $`N`$ minus the dimension of
``` math
\bigcap_t \ker M_a(t)\big(M_a(t)+c(t)I\big).
```
If $`c\ne4`$ on an open subinterval, the left diagonal on $`a`$ gives $`4(4-c)P_a X_a P_a=0`$. The moving corners span the full arm matrix space there, so $`X_a=0`$.

If $`c=4`$ throughout, the off-diagonal eigenvalues $`-5/2,-1/2`$ survive. A kernel vector must commute with $`P_i(t)`$ on each arm for every time, hence also with $`\dot P_i`$ at any regular time. A short dimension estimate suffices. In the instantaneous frame the two matrices are a rank-27 projection and an off-diagonal Hermitian with rectangular block of rank $`r_i=\operatorname{rank} T_i`$. A commuting matrix is block diagonal. In singular coordinates it preserves the support and kernel of each side, and its two supported matrices are related by invertible similarity. Its dimension is at most
``` math
r_i^2+(27-r_i)^2+(d_i-27-r_i)^2 .
```
On the phase arm $`r_i=27`$ at a regular time. On the shift arm $`r_i=24`$ or $`16`$, since the sheet map has rank eight. The total is at most $`729+594=1323`$, less than either original squared arm size. Thus in both cases $`d'_a\ge d_a`$. Testing the opposite setting proves both bounds separately. In particular the neutral active size cannot be reduced by giving the charged arm more coordinates. This is not a dimension theorem for an arbitrary environment.

## A continuous record and a finite margin

Without the matrix assumption, let $`n=N-1`$. For the same launch, earlier positive durations map to a trace-one open set by the reachability argument of \[[6](#ref-QMotion)\]. The future effects span the dual, so choose $`n`$ actual future probabilities with independent differentials on the trace-one hyperplane. The inverse function theorem supplies a closed cube of radius $`\rho>0`$ in these probability coordinates with a continuous section to durations. A continuous encoding into $`k<n`$ real coordinates identifies an antipodal pair on its boundary by Borsuk–Ulam, using radial projection in the maximum norm. In at least one test the two answers differ by $`2\rho`$. Even a discontinuous decoder therefore has error at least $`\rho`$ on one input.

If the actual probabilities on this compact family are uniformly within $`\delta<\rho`$ of those computed, the same argument leaves a lower bound $`\rho-\delta`$. This allows small regular changes of the experiment, including sufficiently small feedback when the finite flow converges uniformly. We do not know a laboratory lower bound for $`\rho`$. Preservation of an error gap does not prove exact recovery of the ordered interaction after a perturbation.

Finally, an affine idempotent on this very trace-one space that retains every prediction must be the identity. Its linear part has no kernel by the open set and separation; injectivity and idempotence finish the proof. A mere injective encoding need not implement a physical inverse. A field with unbounded memory, an arbitrary probability distribution or a discontinuous set-theoretic code is not a finite continuous record of the type just tested.

# Conclusion

Projection and admissibility remain useful organizing ideas once their maps are typed correctly. The corrected principle says precisely when effective dynamics descends, what a section can and cannot recover, when a reduced map truly loses a right section, and which additional measure, stability, and locality data support stronger conclusions. This narrower theorem is more useful than the former universal obstruction because each downstream claim now has a checkable mathematical gate.

# References

<a id="ref-Foundation"></a>

\[1\] P. Nero, *Modal Triplet Theory: Foundations*, revised v7, 2026.

<a id="ref-FixedPoints"></a>

\[2\] P. Nero, *Fixed Points I–VI*, corrected theorem spine, 2026.

<a id="ref-Kechris"></a>

\[3\] A. S. Kechris, *Classical Descriptive Set Theory*, Springer, 1995.

<a id="ref-BreuerPetruccione"></a>

\[4\] H.-P. Breuer and F. Petruccione, *The Theory of Open Quantum Systems*, Oxford University Press, 2002.

<a id="ref-q79two"></a>

\[5\] P. Nero, *The Q79 Construction in Modal Triplet Theory*, manuscript 7, Sec. 15, pp. 28–31, private review draft, 24 December 2026.

<a id="ref-QMotion"></a>

\[6\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468>

<a id="ref-RecordedChecks"></a>

\[7\] P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

This paper derives bounds on a proposed description of a state. The earlier curated archive assigns it no separate numerical row. For the specific particle realizations and tests of the finite matrix inputs to those bounds, see \[[6](#ref-QMotion),[7](#ref-RecordedChecks)\].
<!-- END MTT MANAGED COMPUTATIONAL EVIDENCE -->
