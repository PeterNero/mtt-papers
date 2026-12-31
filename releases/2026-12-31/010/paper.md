---
abstract: |
  This paper develops a rigorous Modal Triplet Theory language for projected information, effective dynamics, and restricted recovery. An autonomous projected map exists exactly when the upper evolution preserves projection fibers; it is invertible exactly when the fiber equivalence is preserved in both time directions. Fiber splitting, effective merger, and restricted recovery are therefore distinct mechanisms. Quantum measurement is treated as an ordinary physical instrument followed by retention or loss of a record. Black-hole exterior restriction is a separate physical channel whose identification with an MTT admissibility boundary remains a model assumption. Island and entanglement-wedge results are represented by recovery on a code subspace or observable algebra, not by a partial right inverse between different state spaces. No common origin for Born and Hawking weights is claimed without an explicit measure and both pushforwards. The surviving MTT result is a rigorous language for projected information and recovery, together with a falsifiable source contract; it is not yet a solution of either the measurement problem or the black-hole information problem. A finite example shows why recovering two separate states need not recover the predictions of their next interaction. Two positive mixtures in a fixed particle calculation agree on both marginals and on the instantaneous ordinary state but differ in a later binary test.
current_version: "v5"
date: 31 December 2026
generated_from_main_tex_sha256: cd69e49ff72d143bc15fd1a60c124fa46d781de74bbaff10e09c9ccd600ebb4f
paper_id: black-hole-information-loss-and-quantum-measurement-col-7f29501b
release_state: edition
title: "Projected Information Loss in Modal Triplet Theory: Fiber Dynamics, Measurement Channels, and the Black-Hole Recovery Boundary"
author:
- Peter Nero
---

# Projected Information Loss in Modal Triplet Theory: Fiber Dynamics, Measurement Channels, and the Black-Hole Recovery Boundary

Peter Nero. 31 December 2026

## Abstract

This paper develops a rigorous Modal Triplet Theory language for projected information, effective dynamics, and restricted recovery. An autonomous projected map exists exactly when the upper evolution preserves projection fibers; it is invertible exactly when the fiber equivalence is preserved in both time directions. Fiber splitting, effective merger, and restricted recovery are therefore distinct mechanisms. Quantum measurement is treated as an ordinary physical instrument followed by retention or loss of a record. Black-hole exterior restriction is a separate physical channel whose identification with an MTT admissibility boundary remains a model assumption. Island and entanglement-wedge results are represented by recovery on a code subspace or observable algebra, not by a partial right inverse between different state spaces. No common origin for Born and Hawking weights is claimed without an explicit measure and both pushforwards. The surviving MTT result is a rigorous language for projected information and recovery, together with a falsifiable source contract; it is not yet a solution of either the measurement problem or the black-hole information problem. A finite example shows why recovering two separate states need not recover the predictions of their next interaction. Two positive mixtures in a fixed particle calculation agree on both marginals and on the instantaneous ordinary state but differ in a later binary test.

# Revision note: Version 5

**Supersedes.** Version 4.

**Reason.** Separate recoverability of the two marginals need not settle their predictive sufficiency.

**Resolution.** Construct two positive launch laws and give a finite ordinary test with an enclosing error bound.

**Retained content.** The operator results and earlier limits on physical examples are unchanged.

**Remaining boundary.** The example assumes calibrated internal windows and a specific signed evolution.

# Correction, purpose, and reader map

The useful idea behind the first version was that invertible microscopic dynamics can look irreversible after information is discarded. That statement is true, but the old theorem did not prove it. It confused four different questions:

1.  whether an observable state determines its own future;

2.  whether two observable states later merge;

3.  whether a microscopic state can be recovered from a restricted record; and

4.  whether a recovery channel exists on a protected code.

Sections 2 and 3 separate those questions in elementary quotient language. Section 4 translates the result into quantum channels and treats measurement as an ordinary interaction with an apparatus and record. Section 5 states what the island literature actually supports. Sections 6 and 7 explain why the two applications are an analogy, not one proved physical process. Section 8 gives the MTT exit contract. The following steps therefore move from exact set-level dynamics, to physical channel typing, and only then to the two proposed applications.

## The central picture in plain language

A projection groups many upper states into one observable state. Those groups are its *fibers*. If upper evolution carries every fiber into a single later fiber, the observable state has an autonomous future. If one old fiber splits across several later fibers, the observable state lacks enough memory to determine that future. If distinct observable fibers merge, an autonomous future may exist but cannot be inverted. A larger record can sometimes undo the apparent loss.

This picture applies to many physical processes, including ordinary coarse-graining. It does not make measurement metaphysically special. Nor does it identify a detector interaction with an evaporating black hole. Physical equivalence requires the actual channels, states, observables, and probabilities to be constructed in both cases.

# Projected dynamics: the exact theorem

Let $`\mathcal X`$ and $`\mathcal Y`$ be sets, let $`P:\mathcal X\to\mathcal Y`$ be a surjective observation map, and let $`\Phi:\mathcal X\to\mathcal X`$ be a bijective microscopic time step. Define the fiber equivalence relation
``` math
x\sim_P x'
 \quad\Longleftrightarrow\quad
 P(x)=P(x').
```
The observable question is whether there is a map $`F:\mathcal Y\to\mathcal Y`$ satisfying <a id="eq:factor"></a>
``` math
\begin{equation}
 F\circ P=P\circ\Phi.

\end{equation}
```

<div id="thm:factor" class="theorem">

**Theorem 1** (Projected-dynamics factorization). *There is a unique $`F:\mathcal Y\to\mathcal Y`$ satisfying [(2.1)](#eq:factor) if and only if
``` math
x\sim_P x'
 \quad\Longrightarrow\quad
 \Phi(x)\sim_P\Phi(x').
 \tag{2.2}
```
When it exists, $`F`$ is bijective if and only if
``` math
x\sim_P x'
 \quad\Longleftrightarrow\quad
 \Phi(x)\sim_P\Phi(x').
 \tag{2.3}
```*

</div>

<div class="proof">

*Proof.* If $`F`$ exists and $`P(x)=P(x')`$, then $`P\Phi(x)=FP(x)=FP(x')=P\Phi(x')`$. Conversely, if (2.2) holds, define $`F(y)=P\Phi(x)`$ for any $`x`$ with $`P(x)=y`$. The condition makes this definition independent of the representative, and surjectivity of $`P`$ gives uniqueness.

Assume now that $`F`$ exists. It is injective exactly when $`P\Phi(x)=P\Phi(x')`$ implies $`P(x)=P(x')`$, which is the reverse implication in (2.3). It is surjective because for any $`y=P(x)`$, bijectivity of $`\Phi`$ gives $`x=\Phi(z)`$ and hence $`y=P\Phi(z)=F(Pz)`$. Thus (2.3) is equivalent to bijectivity. ◻

</div>

#### What this means.

Noninjectivity of $`P`$ is not enough to produce irreversible observable dynamics. The decisive issue is how $`\Phi`$ acts on the fiber partition. This is the exact replacement for the old barrier theorem.

<div id="cor:counter" class="corollary">

**Corollary 2** (Noninjective projection can have reversible shadows). *Let $`\mathcal X=\mathcal Y\times Z`$, let $`P(y,z)=y`$, and let $`\Phi(y,z)=(f(y),g(z))`$ for bijections $`f`$ and $`g`$. Then $`P`$ is noninjective when $`Z`$ has more than one point, yet the projected dynamics exists and equals the bijection $`F=f`$.*

</div>

<div class="proof">

*Proof.* Equation [(2.1)](#eq:factor) is immediate. ◻

</div>

For example, take $`\mathcal Y=Z=\{0,1\}`$, let $`f`$ flip the first bit and let $`g`$ flip the second. The four upper states project to two observable states. Although each observable state hides one bit, its observed evolution is the perfectly reversible flip $`0\leftrightarrow1`$. This finite example shows why information hidden inside a fiber is not the same as information destroyed by the effective time step.

# Three mechanisms that must not be conflated

## Fiber splitting: no autonomous shadow

Fiber splitting occurs when $`P(x)=P(x')`$ but $`P\Phi(x)\neq P\Phi(x')`$. By Theorem [2.1](#thm:factor), no deterministic $`F:\mathcal Y\to\mathcal Y`$ can represent the next observable state. This is not yet fundamental stochasticity. It says that $`\mathcal Y`$ omitted a variable on which the future depends. Enlarging the observable state to include a memory record may restore closure.

## Effective merger: autonomous but noninvertible

Suppose fiber preservation holds, so $`F`$ exists, but two distinct observable states $`y\neq y'`$ satisfy $`F(y)=F(y')`$. Then the shadow is autonomous and noninvertible. This is an effective merger. The microscopic map $`\Phi`$ can remain bijective because the distinguishing information survives elsewhere inside $`\mathcal X`$.

## Restricted recovery: information in a larger record

Recovery is a third question. For a map $`T:\mathcal X\to\mathcal Y`$, a right inverse $`S:\mathcal Y\to\mathcal X`$ satisfying $`T\circ S=\mathrm{Id}_\mathcal Y`$ merely chooses one representative from each observed fiber. It does not satisfy $`S(Tx)=x`$ for every microscopic state. Exact microscopic recovery would require a left inverse on the states of interest.

<div id="prop:disjoint" class="proposition">

**Proposition 3** (Invertible flow preserves disjointness). *If $`\Phi:\mathcal X\to\mathcal X`$ is injective and $`U_+\cap U_-=\varnothing`$, then
``` math
\Phi(U_+)\cap\Phi(U_-)=\varnothing.
```*

</div>

<div class="proof">

*Proof.* An element in the intersection would equal both $`\Phi(x_+)`$ and $`\Phi(x_-)`$. Injectivity would imply $`x_+=x_-`$, contradicting disjointness. ◻

</div>

The condition $`\Phi(U_+)\cap\Phi(U_-)\neq\varnothing`$ used in the first edition was therefore incompatible with its own assumption that $`\Phi`$ was invertible.

# Quantum channels and ordinary physical measurement

The correct quantum language is a channel or instrument, not a set-theoretic right inverse. Let $`\{\mathcal I_a\}_a`$ be a completely positive instrument. For an input state $`\rho`$,
``` math
p(a|\rho)=\operatorname{Tr}\mathcal I_a(\rho),
 \qquad
 \rho_a=\frac{\mathcal I_a(\rho)}{p(a|\rho)}
```
when $`p(a|\rho)>0`$. The outcome-forgetting process is the channel
``` math
\mathcal E(\rho)=\sum_a\mathcal I_a(\rho).
```
This is the standard operational description of a physical system interacting with an apparatus and leaving a classical or quantum record \[[1](#ref-DaviesLewis1970),[2](#ref-Ozawa1984)\].

Nothing in this formalism gives measurement a privileged role in fundamental dynamics. Conditioning on the record and discarding the record are different physical data flows. The normalized update $`\rho\mapsto\rho_a`$ is outcome-conditioned, while the unconditioned system-plus-apparatus evolution may be represented unitarily before a subsystem is ignored.

<div class="definition">

**Definition 4** (Exact recovery on a code). A channel $`\mathcal E`$ is exactly recoverable on a set of states $`\mathcal C`$ if a channel $`\mathcal R`$ exists such that
``` math
\mathcal R\!\circ\mathcal E(\rho)=\rho
 \qquad\text{for every }\rho\in\mathcal C.
```

</div>

<div class="proposition">

**Proposition 5** (Collision obstruction to recovery). *If $`\rho,\sigma\in\mathcal C`$ are distinct and $`\mathcal E(\rho)=\mathcal E(\sigma)`$, then no exact recovery channel exists on $`\mathcal C`$.*

</div>

<div class="proof">

*Proof.* Applying a putative $`\mathcal R`$ to the common output would have to return both $`\rho`$ and $`\sigma`$. ◻

</div>

This is the correct sense in which discarded measurement records can obstruct recovery. It is also the right type for comparing restricted black-hole reconstruction, provided the physical channel and code are specified.

## Born weights are not basin weights by declaration

The probabilities of an instrument are fixed by $`p(a|\rho)=\operatorname{Tr}\mathcal I_a(\rho)`$. An MTT basin measure would derive these weights only if it supplied an upper probability measure $`\mu_\rho`$, an outcome map $`M`$, and a theorem
``` math
(M_*\mu_\rho)(a)
 =\operatorname{Tr}\mathcal I_a(\rho)
```
for the declared class of states and apparatuses. No such universal source theorem is established by the projection formalism alone.

<a id="sec:recorder-source-interface"></a>

## What the canonical recorder adds to this comparison

The Born/record companion explains an already selected measurement example: the canonical binary Fock recorder supplies an exact stopped measure and state-valued instrument on its declared normal-state domain \[[12](#ref-BornCompanion),[8](#ref-FrozenFock)\]. At its one-anchor checkpoint the ready and two record weights are $`(1,149,298)/448`$. This is not a black-hole exterior channel, a radiation entropy, or a Hawking-temperature prediction.

Its conditional continuum compiler is useful precisely because it names the missing inputs \[[12](#ref-BornCompanion),[9](#ref-FrozenContinuum)\]: a supplied positive self-adjoint Hessian, invariant rank-three sector with a one-plus-two kernel/support split, selected projector-intertwining isometry, common clock, and minimal coupling. Exact intertwining transports stopped probabilities and conditional states; approximate intertwining requires its error and rare-event hypotheses. A selected physical endpoint, finite map and tails, and clock are not outputs of that compiler. Nothing in it identifies a detector’s retained algebra with an evaporating black hole’s code algebra.

The operational ontology result, contextualized in the Locality companion, admits a single-record 448-atom completion and a coactual completion of the same canonical record data \[[11](#ref-LocalityCompanion),[10](#ref-FrozenOntology)\]. The instrument alone therefore selects neither ontology. This does not establish global hidden-variable dynamics, and it does not turn record recovery into a criterion of actualization. Recovery of a quantum code and selection of one ontic history remain different questions even when their operational descriptions use the same conditional states.

# Black-hole exterior channels and islands

## The horizon identification is an additional model

Semiclassical Hawking radiation follows from quantum fields on a black-hole background and has a thermal late-time spectrum in the appropriate approximation \[[3](#ref-Hawking1975)\]. To represent exterior restriction as an MTT projection, one must construct:

1.  the selected black-hole geometry and quantum state;

2.  the interior, exterior, and radiation observable algebras;

3.  a restriction or noise channel $`\mathcal E_{\mathrm{ext}}`$;

4.  the MTT upper state space and map that realize that channel; and

5.  the evaporation-time evolution and its domain.

Calling a horizon an “admissibility barrier” does not supply these objects. It remains a physical modeling hypothesis.

## What island results support

In controlled holographic and semiclassical models, quantum extremal surfaces and island formulas reproduce a Page curve and place part of the interior in the entanglement wedge of the radiation \[[4](#ref-Penington2019),[5](#ref-AlmheiriMahajanMaldacenaZhao2019)\]. Entanglement-wedge reconstruction is naturally expressed in quantum-error-correction or operator-algebra language \[[6](#ref-AlmheiriDongHarlow2015),[7](#ref-DongHarlowWall2016)\].

The corresponding typed statement is:
``` math
\mathcal R_{\mathrm{rad}}\circ\mathcal E_{\mathrm{rad}}
 \simeq \mathrm{Id}
 \quad\text{on a declared code or observable algebra}.
```
It is not a partial right inverse from the radiation state space to the full microscopic black-hole state space. The code, accuracy, state dependence, observable algebra, and semiclassical regime matter.

The Page curve is powerful entropy evidence for information-preserving evaporation in the models where the island prescription is derived. It does not by itself construct the complete microscopic dynamics of a general four-dimensional evaporating black hole, and it does not select an MTT projection.

# The surviving analogy and its limit

Measurement and black-hole restriction can share an abstract pattern:
``` math
\text{larger state}
 \longrightarrow
 \text{restricted record}
 \longrightarrow
 \text{possible recovery on a code}.
```
That is a channel-theoretic analogy. The physical mechanisms differ:

- measurement uses a specified system–apparatus interaction and an outcome instrument;

- black-hole radiation uses quantum fields, dynamical geometry, horizon or asymptotic algebras, and gravitational entropy prescriptions;

- their state spaces, observables, time scales, and recovery criteria are not the same; and

- neither process needs fundamental microscopic nonunitarity.

The revised claim is therefore narrower and stronger: MTT offers a common fiber/channel language in which both problems can be posed, but it has not proved that they instantiate one selected transition.

# Born and Hawking probabilities: the source boundary

A claim that two probability laws come from one upper measure has mathematical content only after one supplies a single measurable probability space $`(\mathcal X,\mu)`$ and two declared maps
``` math
M:\mathcal X\to\mathcal A,
 \qquad
 H:\mathcal X\to\mathcal R,
```
such that
``` math
M_*\mu=p_{\mathrm{Born}},
 \qquad
 H_*\mu=p_{\mathrm{Hawking}}
```
for nontrivial families of preparations and backgrounds. Merely observing that every probability distribution can be written as some pushforward does not relate the two laws.

Moreover, Born probabilities depend on the prepared quantum state and instrument, while Hawking weights depend on geometry, field content, quantum state, and observer/asymptotic mode definitions. A common MTT source would have to emit all these dependencies and their normalization. The current corpus does not yet do so.

# Selected MTT exit contract

To promote the surviving analogy into a physical MTT theorem, one compatible source chain must supply:

1.  an upper state space, dynamics, and observable projection with the fiber conditions of Theorem [2.1](#thm:factor);

2.  a derived quantum instrument for a concrete measurement apparatus, including its Born probabilities;

3.  a selected black-hole geometry, exterior/radiation channel, and semiclassical limit;

4.  a declared code subspace or observable algebra for recovery;

5.  an explicit recovery channel with an exactness or error certificate;

6.  a common probability source only if both Born and Hawking pushforwards are actually computed; and

7.  at least one prediction not inserted through the target instrument, geometry, or radiation law.

Current MTT fixed-point and projection results help organize item 1. The canonical recorder already supplies a concrete instance of item 2 on its own domain. Items 2–6 have not been supplied by one common source for this pair of measurement and black-hole applications.

# Version delta

Relative to version 1, this successor:

- deletes the invalid right-inverse bridge proof;

- proves the exact fiber-factorization and invertibility theorem;

- proves that an invertible flow preserves disjointness;

- separates fiber splitting, effective merger, and restricted recovery;

- treats measurement as an ordinary physical quantum instrument;

- treats the horizon/admissibility identification as a model assumption;

- replaces “islands as partial inverses” by recovery on a code or observable algebra;

- withdraws the measurement–island equivalence theorem; and

- withdraws a common origin for Born and Hawking weights until both pushforwards are constructed.

# Information outside both separate descriptions

Suppose the retained description contains the particle state and a second state for the geometry. For a joint difference $`\Delta`$, test
``` math
\operatorname{Tr}_{G}\Delta=0,\qquad
       \operatorname{Tr}_{P}\Delta=0 .
```
Every additive observation of the two separate systems then has zero difference. A later interaction can change the answer by carrying a final effect back to one that probes the correlation. Thus an argument that recovers each marginal, even exactly, may still fail as a test of prediction.

For a concrete example see the charged encounters of \[[13](#ref-QMotion)\]. On a specified space of 72 real differences the two marginal maps together have rank 21. The example uses mixtures of reachable preparations, not arbitrary traceless matrices. Perturbing the positive weights of a spanning mixture in opposite directions realizes small differences without using negative probabilities. Under the given spectral separation and common contact assumptions the family of future observations distinguishes all 51 missed directions. This number is a property of that experiment. It does not measure information destroyed in a black hole. It illustrates the order of the recovery test: specify the histories, specify the observations, then ask what can be omitted.

# A pair of positive preparations with a different future

The preceding loss of information can be tested even with the two grade populations and both reduced density matrices supplied. We give a finite example with actual profiles, since it is easy to produce abstract pairs of joint states which a given Hamiltonian cannot distinguish.

#### Preparation and controls.

Use the stationary phase and shift interactions of \[[13](#ref-QMotion)\], one colour of $`u,d`$, with no external kinetic term. The free Hamiltonian flips left and right with upper block $`Y_i\otimes T_M`$, $`T_M X=(MX+XM)/2`$. The phase letter is $`R=\left(\begin{smallmatrix}0&0&1\\1&1&0\\0&0&1\end{smallmatrix}\right)`$; for the shift $`S=\operatorname{diag}(0,-\bar\omega,-\omega)`$, $`\omega=e^{2\pi i/3}`$. Launch $`u`$ on the left with uniform families and $`j=I/\sqrt3`$. Only the elapsed time before the cut is randomized and its value is not passed forward. After the cut apply a unit-norm real exchange between the left arms in two windows centred at 1 and 2, read total ordinary left $`u`$ return at 5. The unit-area windows are the pushforwards to $`a+x/8`$, $`a=1,2`$, of $`35(1-x^2)^3\,dx/32`$ on $`[-1,1]`$. The two areas can be varied. Compare with a propagation retaining only the diagonal right sheet entries on the shift arm. No additional quadratic vertex is included.

#### A certificate with thirty columns.

Use the notation of \[[14](#ref-QMemory)\] for the 90 positive unforced frequencies of the $`u`$ launch. In the analysis only, take the largest eigenvalue $`\lambda`$ of $`Y_uY_u^*`$ and its family $`i`$. Write $`\omega_k=\sqrt{\lambda b_k}`$. The thirty products
``` math
\xi_{rk}(t)=\sin(\omega_rt)\cos(\omega_kt),
          \qquad 1\le r\le5,\quad 0\le k\le5 ,
```
are an odd basis for this family. Distinct indices give invertible sums and differences of sines. Within each family both grade-diagonal blocks are even. The sheet marginal is also even. The remaining particle marginal and ordinary compression each contribute one real odd row, from the left-right block: the sheet motion of this arm is real up to the common right factor $`-i`$ in singular family coordinates.

Let $`A`$ have eight rows in these unscaled product coordinates: the no-pulse probability, those two odd rows, the two individual quadratic coefficients for each propagation rule, and the restricted mixed coefficient. Write $`b`$ for the actual mixed coefficient as a column, keeping the family weight $`1/3`$ in all probabilities. The squared projection is computed with the real Euclidean pairing on these thirty coefficients. The interval calculation in \[[15](#ref-RecordedChecks)\] verifies invertibility of $`AA^t`$ and gives
``` math
g=b-A^t(AA^t)^{-1}Ab,\qquad
  7.70346\,10^{-9}<\|g\|/13<7.70348\,10^{-9}.
```

Here are details of the reproducible reduction. With $`Z(t)=\cos(t\sqrt{\lambda T_RT_R^*})j`$, a switched path at $`a\le b'`$ pairs $`Z(t+a)`$ with
``` math
[\cos((b'-a)\sqrt{Y_dY_d^*\otimes T_ST_S^*})]_{ii}Z(5-b').
```
Multiply by the unswitched amplitude $`\langle j,Z(t+5)\rangle`$ and by $`-2/3`$. This follows by inserting the two left exchanges in the time-ordered series. Integrate on the square for different windows and the ordered triangle for one window. The shift sheet square is diagonal with entries $`0,1,1`$ on the three diagonal units and $`1/4`$ on the others. The restricted one has zero instead of $`1/4`$. The coefficients are calculated by spectral projectors from polynomial moments, so no eigenvector fitting is used. On normalized windows each elementary sine or cosine has argument increment of modulus below $`1/4`$. Truncation through degree 43 costs at most $`E=4^{-44}/44!`$ per factor and $`6E`$ per product of at most four. The polynomial moments are integrated before the enclosing linear solves. The equalities use the exact projection defining $`g`$, not rounding small residuals to zero.

#### A common positive clock.

Take all 90 positive frequencies of the one-arm experiment and their positive sums and nonzero absolute differences, including doublings. For each distinct number $`d`$ in this set use an independent equal choice of 0 or $`\pi/d`$. Let $`\mu_0`$ be the law of one plus their sum. Its characteristic function vanishes at each $`d`$ by that factor. Consequently the chosen odd products are orthogonal to the other families, to all even data and to one another. The squared norms $`d_{rk}`$ are $`1/2`$ for $`k=0`$, $`1/8`$ for $`k=r`$, $`1/4`$ otherwise. Put $`v=g/\|g\|`$ and take
``` math
d\mu_\pm=\left(1\pm\frac1{26}
      \sum_{r,k}v_{rk}\xi_{rk}/d_{rk}\right)d\mu_0 .
```
Cauchy–Schwarz bounds the sum by $`\sqrt{5\cdot4+5\cdot64+20\cdot16}=\sqrt{660}<26`$. These are positive measures of total mass one. Any selected odd row $`y`$ has difference $`yv/13`$; all other frequency components cancel. Thus the two marginals, the two full grade-diagonal blocks, the ordinary compressed state including rejection and the controls in $`A`$ agree. But the mixed response differs by $`\|g\|/13`$. The agreement of the individual pulse coefficients here is through degree two.

#### One randomized bit.

A derivative detector is not necessary. Set $`m=15`$, $`x_k=\sin^2(k\pi/(2m))`$, $`0\le k\le m`$, and let $`l_k`$ be their Lagrange polynomials. Choose $`k`$ with probability $`|l'_k(0)|/450`$ and a fair sign $`s`$, use areas $`(\sqrt{x_k},s\sqrt{x_k})`$, and complement the ordinary bit when $`s\,l'_k(0)<0`$. Keep every outcome. The weights sum to one: the derivative signs alternate starting negative, so interpolation of $`T_m(1-2x)`$ with node values $`(-1)^k`$ gives the absolute sum $`2m^2`$, where $`T_m`$ is the Chebyshev polynomial.

For the difference in return probabilities between preparations take half the difference between the two signs. Only terms odd in both areas remain, since the total degree is even. Interpolation selects the mixed coefficient divided by 450 through degree 15 in $`x`$. The exchange has norm one and the normalized pulses have total absolute area two before scaling. The two amplitude series thus bound the order-$`n`$ probability coefficient by $`4^n/n!`$. Differencing the two preparations gives a tail bounded by $`2(4^{32}/32!)(33/29)<1.60\,10^{-16}`$. The actual bit probabilities differ by more than $`1.71\,10^{-11}`$; in the restricted comparison their absolute difference is below $`1.60\,10^{-16}`$. Any common forecast from the stated instantaneous data must therefore err by more than $`8.55\,10^{-12}`$ on one of the two actual predictions.

These are deliberately chosen internal controls and a potentially very long calibrated preparation. No clock precision, experimental rate, access to the windows or new particle is inferred. The example concerns a prediction lost by a projection. It is not a claim of loss of information by the full unitary evolution.

# Conclusion

The first edition reached for a deep connection but promoted an analogy into a theorem too early. The correction leaves a useful and exact result. Projected dynamics is autonomous precisely when upper evolution preserves projection fibers, and it is reversible precisely when that equivalence is preserved in both directions. Apparent loss can then arise through missing memory, effective merger, or restriction to a smaller record, while recovery must be stated on a declared code.

This framework cleanly accommodates ordinary physical measurement and the modern channel interpretation of black-hole reconstruction without declaring them identical. The next scientific step is not another verbal bridge. It is to connect an already selected measurement instrument to a selected black-hole exterior/recovery channel through a common source with the required provenance and operator-level checks. The existing binary recorder does not supply that connection. Only then can the proposed common architecture become a physical result.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The channel, recovery, and information-loss statements in this paper are operator-theoretic. The mapped strict-upgrade ledger supplies no black-hole recovery theorem and is cited only to prevent later Standard Model closure claims from being read into this analysis.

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

  Historical 2/9 strict no-knob ledger snapshot, not a current global completion count.

No imported row changes theorem ownership or promotes a neighboring claim: all local statements retain their stated hypotheses, domains, and limitations.

# References

<a id="ref-DaviesLewis1970"></a>

\[1\] E. B. Davies and J. T. Lewis, *An operational approach to quantum probability*, Commun. Math. Phys. **17** (1970), 239–260, doi:10.1007/BF01647093.

<a id="ref-Ozawa1984"></a>

\[2\] M. Ozawa, *Quantum measuring processes of continuous observables*, J. Math. Phys. **25** (1984), 79–87, doi:10.1063/1.526000.

<a id="ref-Hawking1975"></a>

\[3\] S. W. Hawking, *Particle creation by black holes*, Commun. Math. Phys. **43** (1975), 199–220, doi:10.1007/BF02345020.

<a id="ref-Penington2019"></a>

\[4\] G. Penington, *Entanglement wedge reconstruction and the information paradox*, JHEP **09** (2020), 002, doi:10.1007/JHEP09(2020)002, arXiv:1905.08255.

<a id="ref-AlmheiriMahajanMaldacenaZhao2019"></a>

\[5\] A. Almheiri, R. Mahajan, J. Maldacena, and Y. Zhao, *The Page curve of Hawking radiation from semiclassical geometry*, JHEP **03** (2020), 149, doi:10.1007/JHEP03(2020)149, arXiv:1908.10996.

<a id="ref-AlmheiriDongHarlow2015"></a>

\[6\] A. Almheiri, X. Dong, and D. Harlow, *Bulk locality and quantum error correction in AdS/CFT*, JHEP **04** (2015), 163, doi:10.1007/JHEP04(2015)163, arXiv:1411.7041.

<a id="ref-DongHarlowWall2016"></a>

\[7\] X. Dong, D. Harlow, and A. C. Wall, *Reconstruction of bulk operators within the entanglement wedge in gauge-gravity duality*, Phys. Rev. Lett. **117** (2016), 021601, doi:10.1103/PhysRevLett.117.021601, arXiv:1601.05416.

<a id="ref-FrozenFock"></a>

\[8\] P. Nero, *Canonical q79 Fock output measure and second-moment capture descent*, frozen source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_fock_output_measure/artifact.json>.

<a id="ref-FrozenContinuum"></a>

\[9\] P. Nero, *Continuum Hessian-to-recorder compiler*, frozen source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_continuum_recorder_compiler/artifact.json>.

<a id="ref-FrozenOntology"></a>

\[10\] P. Nero, *q79 operational ontology non-entailment*, frozen source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_ontology_nonentailment/artifact.json>.

<a id="ref-LocalityCompanion"></a>

\[11\] P. Nero, *Locality, Coherent Alternatives, and Physical Records: An Interpretive Account of Quantum Experiments in Modal Triplet Theory*, unpublished version 2 (September 2026), subsection *Operational data do not force many actual worlds*.

<a id="ref-BornCompanion"></a>

\[12\] P. Nero, *Born-Compatible Record Measures and the Classical Concentration Limit: Separate Theorems and Their MTT Interface*, version 3 (September 2026), Section 4. Released concept DOI: 10.5281/zenodo.18261841.

<a id="ref-QMotion"></a>

\[13\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468>

<a id="ref-QMemory"></a>

\[14\] P. Nero, *Modal Triplet Theory and History-Dependent Stochastic Processes: Fixed-State Indivisibility, Markov Order, and the Quantum Boundary*, Zenodo, version 7 (2026). <https://doi.org/10.5281/zenodo.18254862>

<a id="ref-RecordedChecks"></a>

\[15\] P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>
