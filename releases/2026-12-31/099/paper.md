---
abstract: |
  We separate three mathematical questions: whether upstairs dynamics descends to a deterministic shadow map, whether an upstairs state can be recovered from shadow data, and whether probability laws in measurement, black-hole radiation and cosmology have one selected common source. The exact criteria are fiber preservation for descent and injectivity on a declared code for recovery. Noninjective projection alone does not imply an arrow of time; a quotient is reversible when its fiber relation is invariant in both time directions. The canonical q79 binary recorder gives a concrete test. The stopped record has a common atom. On the full sampled record, a fixed measurable readout realizes exactly the mixtures of two fixed output laws with the input Haar weight. The record yields a sector, a geometric waiting time and a diffuse activity history together. Their meaning is operational. Even a fixed finite number of fresh runs cannot produce different exact geometric ratios at two interior weights by a common rule with positive acceptance. Deriving measurement, radiation and cosmological laws from one source still requires the three physical maps. A replacement experiment separates an irreversible stored value from the prediction of later observations. The condition for erasing a visit from a probability law is separated from summing over its possible records.
current_version: "v9"
date: 31 December 2026
generated_from_main_tex_sha256: 67766a2f74ee731e01c69a74ebd5a20a1129df87504592b1eee4d9d782454eac
paper_id: projection-probability-and-irreversibility-shadow-bridg-a86c97e5
release_state: edition
title: "Projection, Probability, and Irreversibility: A Descent, Recovery, and Measure-Separation Framework for MTT Shadow Bridges"
author:
- Peter Nero
---

# Revision note: Version 9

**Supersedes.** Version 8.

**Reason.** The omission of a visit, an unread visit and a visit with a stored result need not have the same continuation law.

**Resolution.** Formulate their equality on the tested past and future spans and apply it to a zero-mean contact.

**Retained content.** The conditional source law and irreversible record analysis remain in force.

**Remaining boundary.** Equality is relative to the stipulated observations, with no side information across the cut.

# Correction and claim tiers

The paper studies an invertible upstairs flow and a many-to-one shadow description. It does not claim that the current MTT corpus has derived a universal quantum measurement law, black-hole evaporation and cosmological probabilities from one measure. It does contain one restricted operational measurement theorem for the canonical q79 binary recorder. The claim tiers are:

1.  **Exact mathematics:** descent, reversibility, restricted recovery, pushforward and nonuniqueness theorems.

2.  **Established domain mathematics:** quantum instruments and code recovery, semiclassical Hawking radiation, and measures on declared cosmological model spaces.

3.  **Restricted MTT execution:** the selected canonical binary-recorder output law and second-moment capture descent on its declared domain.

4.  **Open MTT shadow bridges:** arbitrary apparatus contexts and a common Born–Hawking–cosmology source, conditional on maps not yet selected.

The MTT geometry is denoted $`Y_4\times X_6`$. The local Circle–Lens–Nil filtration is not used as a literal product topology. No result below depends on identifying compact phase with physical time.

# Descent of upstairs dynamics

Let $`\mathcal X`$ and $`\mathcal Y`$ be standard Borel spaces, let $`P:\mathcal X\to\mathcal Y`$ be a measurable surjection, and let $`\Phi_t:\mathcal X\to\mathcal X`$ be a measurable bijection. Define the fiber equivalence relation
``` math
x\sim_P x'\quad\Longleftrightarrow\quad P(x)=P(x').
```

<div id="thm:descent" class="theorem">

**Theorem 1** (Descent theorem). *There exists a map $`T_t:\mathcal Y\to\mathcal Y`$ satisfying
``` math
\begin{equation}
 T_t\circ P=P\circ\Phi_t
\label{eq:descent}
\end{equation}
```
if and only if
``` math
\begin{equation}
 P(x)=P(x')\quad\Longrightarrow\quad
 P(\Phi_t x)=P(\Phi_t x')
\label{eq:fiber}
\end{equation}
```
for all $`x,x'\in\mathcal X`$. If it exists, $`T_t`$ is unique. It is measurable whenever the quotient map has the corresponding measurable factorization property.*

</div>

<div class="proof">

*Proof.* If $`T_t`$ exists, applying it to $`P(x)=P(x')`$ gives condition <a href="#eq:fiber" data-reference-type="eqref" data-reference="eq:fiber">[eq:fiber]</a>. Conversely, define $`T_t(y)=P(\Phi_t x)`$ for any $`x`$ with $`P(x)=y`$. Condition <a href="#eq:fiber" data-reference-type="eqref" data-reference="eq:fiber">[eq:fiber]</a> makes the definition independent of the representative. Surjectivity gives uniqueness. Measurability also follows in the stated spaces. For a Borel set $`B`$, the images under $`P`$ of $`(P\Phi_t)^{-1}B`$ and of its complement are disjoint analytic sets covering $`\mathcal Y`$. A Borel separator is exactly $`T_t^{-1}B`$. ◻

</div>

Thus a many-to-one shadow does not automatically possess autonomous shadow dynamics. When the fiber-preservation condition fails, two upstairs representatives of one shadow state have different shadow futures. The correct output is then a relation, stochastic kernel, memory-dependent evolution, or an enlarged state, not a single-valued $`T_t`$.

<div id="thm:reversible" class="theorem">

**Theorem 2** (Reversible quotient criterion). *Suppose $`\{\Phi_t\}_{t\in\mathbb R}`$ is a measurable group and the fiber relation is preserved by every $`\Phi_t`$, positive and negative. Then the descended maps form a group,
``` math
T_{t+s}=T_tT_s,\qquad T_t^{-1}=T_{-t}.
```
Consequently, noninjectivity of $`P`$ alone does not imply irreversible shadow dynamics or an arrow of time.*

</div>

<div class="proof">

*Proof.* Using surjectivity of $`P`$ and <a href="#eq:descent" data-reference-type="eqref" data-reference="eq:descent">[eq:descent]</a>,
``` math
T_{t+s}P=P\Phi_{t+s}=P\Phi_t\Phi_s=T_tP\Phi_s=T_tT_sP.
```
Surjectivity gives $`T_0=\mathrm{Id}`$ and $`T_{t+s}=T_tT_s`$. Taking $`s=-t`$ in both orders gives the inverse. The same measurability argument applies at $`-t`$, so the maps are Borel isomorphisms. ◻

</div>

Irreversibility can arise if only a forward semigroup descends, if the retained description is repeatedly coarse-grained, if an environment is traced out, or if a boundary/initial condition selects one branch. Each requires its own theorem.

# Recovery is not a right inverse of a surjection

The earlier paper argued that noninjectivity forbids a right inverse. This is false. For example, $`P:\mathbb R\to[0,\infty)`$, $`P(x)=x^2`$, is noninjective but has the measurable section $`S(y)=\sqrt y`$ with $`P S=\mathrm{Id}`$. The section chooses a representative; it does not recover the sign of the original input.

Let $`\mathcal C\subseteq\mathcal X`$ be a declared code or admissible subset. At time $`t`$, exact state recovery means a map
``` math
R_t:P(\Phi_t\mathcal C)\to\Phi_t\mathcal C
```
such that
``` math
R_t(P(\Phi_t x))=\Phi_t x\qquad(x\in\mathcal C).
```

<div id="thm:recovery" class="theorem">

**Theorem 3** (Exact restricted-recovery theorem). *An exact recovery map $`R_t`$ exists if and only if $`P|_{\Phi_t\mathcal C}`$ is injective. If $`\Phi_t\mathcal C`$ is Borel, the spaces are standard Borel and $`P|_{\Phi_t\mathcal C}`$ is a Borel injection, then its inverse on the image is Borel measurable.*

</div>

<div class="proof">

*Proof.* If $`R_t`$ exists and $`P(z)=P(z')`$ for $`z,z'\in\Phi_t\mathcal C`$, then $`z=R_tP(z)=R_tP(z')=z'`$. Conversely, injectivity defines the inverse of the restriction. The restricted source is standard Borel, so the Borel injection theorem gives a Borel image and a measurable inverse on that image. This argument needs no extension of the decoder to other observations. ◻

</div>

<div class="corollary">

**Corollary 4** (No global recovery after a collision). *If two distinct states in the declared code have the same shadow image, no recovery map can restore both. A section may still return one representative, but cannot be an inverse on the original code.*

</div>

This is the correct mathematical form of an admissibility barrier: either descent fails because a fiber splits into different shadow futures, or recovery fails because the shadow channel identifies distinct code states. Gap closure or projector discontinuity may cause such a failure, but the failure must be checked rather than inferred from terminology.

# Quantum channels and restricted codes

Let $`\mathcal N`$ be a completely positive trace-preserving channel and let $`\mathcal C`$ now denote a set of density operators on a code subspace.

<div id="prop:channel" class="proposition">

**Proposition 5** (Channel recovery obstruction). *If there are distinct $`\rho,\sigma\in\mathcal C`$ with $`\mathcal N(\rho)=\mathcal N(\sigma)`$, no channel $`\mathcal R`$ can satisfy $`\mathcal R\mathcal N(\omega)=\omega`$ for every $`\omega\in\mathcal C`$. Exact recovery is therefore a code-relative property, not a global consequence of projection.*

</div>

<div class="proof">

*Proof.* Applying a purported recovery channel to the equality would give $`\rho=\sigma`$. ◻

</div>

For a finite-dimensional quantum code and noise operators $`E_a`$, the Knill–Laflamme conditions
``` math
P_{\mathcal C}E_a^\dagger E_bP_{\mathcal C}=\alpha_{ab}P_{\mathcal C}
```
are the standard necessary and sufficient conditions for exact correction of the declared error set. Island and entanglement-wedge reconstruction should be compared with this restricted algebra/code language. They are not global inverses from all radiation states to a unique microscopic bulk state.

## Measurement instruments are updates

A quantum instrument is a family of completely positive trace-nonincreasing maps $`\{\mathcal I_i\}`$ whose sum is trace preserving. Its probabilities and conditional states are
``` math
p_i=\mathop{\mathrm{Tr}}\mathcal I_i(\rho),\qquad
 \rho_i=\frac{\mathcal I_i(\rho)}{p_i}\quad(p_i>0).
```
This is a selected operational law. It is not a right inverse of premeasurement dynamics. Measurement here is an ordinary physical interaction that creates a stable record; it is not a privileged completion postulate or a special role for an observer.

The current q79 calculation supplies one nontrivial MTT instance. For the canonical binary one-anchor recorder, a selected normal state on the commuting Fock output algebra emits the stopped operational output measure customarily denoted $`P_{\mathrm{Haar}/Q}`$. On this domain, second-moment capture descent is exact and requires no added stochastic primitive, observed probability, or residual fit. Thus the operational outcome weights are derived for this recorder rather than inserted as basin volumes.

The domain guard is essential. The theorem does not yet cover arbitrary preparations and apparatus contexts, finite-bandwidth or non-Markov control, or a demanded pre-quantum probability semantics. It also does not select one ontic trajectory: density-operator outcome weights and record statistics do not by themselves provide objective single-history collapse. Projection language therefore has a genuine restricted execution here, while the universal instrument and collapse problems remain open.

# Coarse graining and entropy

Information loss, entropy growth and dynamical noninvertibility are related but not identical.

<div id="prop:entropy" class="proposition">

**Proposition 6** (No entropy arrow from noninjectivity alone). *A noninjective channel or shadow map does not by itself imply monotonic increase of von Neumann entropy. Unital quantum channels do not decrease entropy in finite dimension, but general nonunital channels may decrease it. Likewise, Theorem <a href="#thm:reversible" data-reference-type="ref" data-reference="thm:reversible">2</a> provides noninjective projections with reversible quotient dynamics.*

</div>

<div class="proof">

*Proof.* Let $`\Lambda`$ be positive, linear, unital and trace preserving. Write $`\rho=\sum_i p_i P_i`$ with rank-one spectral projectors, including the zero eigenvalues. Use an orthonormal eigenbasis $`v_j`$ for $`\Lambda(\rho)`$. Then
``` math
M_{ji}=\langle v_j,\Lambda(P_i)v_j\rangle\geq0,\qquad
 q_j=\sum_i M_{ji}p_i .
```
Unitality gives row sums one, and trace preservation gives column sums one. Concavity of $`h(s)=-s\log s`$ with $`h(0)=0`$ yields $`\sum_j h(q_j)\geq\sum_{j,i}M_{ji}h(p_i)=\sum_i h(p_i)`$.

For the other direction take the two Kraus operators $`K_i=|0\rangle\langle i|`$, $`i=0,1`$. They satisfy $`\sum_i K_i^*K_i=I`$, while $`\sum_i K_i X K_i^*=\operatorname{Tr}(X)|0\rangle\langle0|`$. The two basis states coincide after reset and the identity goes to twice the ground projector. The spectrum of $`I/2`$ changes from $`(1/2,1/2)`$ to $`(1,0)`$, so entropy falls from $`\log 2`$ to zero in one step. Theorem <a href="#thm:reversible" data-reference-type="ref" data-reference="thm:reversible">2</a> supplies the reversible case. ◻

</div>

A physical arrow therefore needs additional input: an initial-condition asymmetry, a dissipative semigroup, repeated coarse graining, a bath state, or a branch selection rule. The current MTT branch axiom may serve as such input only after its physical source and compatibility conditions are proved.

# One upper measure and three pushforwards

Let $`(\mathcal X,\Sigma,\mu)`$ be a probability space and let $`O_j:\mathcal X\to\mathcal Y_j`$ be measurable maps for $`j\in\{\mathrm{meas},\mathrm{BH},\mathrm{cos}\}`$.

<div id="thm:push" class="theorem">

**Theorem 7** (Common-source pushforward theorem). *Each domain receives the probability measure
``` math
\nu_j=(O_j)_*\mu,\qquad
 \nu_j(A)=\mu(O_j^{-1}(A)).
```
For a finite outcome partition $`B_{j,a}=O_j^{-1}(\{a\})`$, its weights are $`\nu_j(a)=\mu(B_{j,a})`$.*

</div>

<div class="proof">

*Proof.* This is the definition of pushforward measure. Measurability makes inverse images events, and countable additivity and normalization are inherited from $`\mu`$. ◻

</div>

This theorem says exactly what a common basin measure would mean. To use it physically, one must provide the same explicit $`\mu`$ and all three selected maps. Merely writing three unrelated measures with the same symbol does not establish a common source.

<div id="thm:nonunique" class="theorem">

**Theorem 8** (Basin representation is not a derivation). *Let $`(p_1,\ldots,p_n)`$ be any probability vector. On the atomless probability space $`([0,1],\mathcal B,dx)`$ there exists a measurable partition $`[0,1]=B_1\sqcup\cdots\sqcup B_n`$ with $`dx(B_i)=p_i`$. There are generally infinitely many such partitions. Hence reproducing target probabilities as basin volumes has no predictive content unless the measure and basins are selected independently of those target probabilities.*

</div>

<div class="proof">

*Proof.* Let $`a_0=0`$ and $`a_i=\sum_{k\leq i}p_k`$, and take $`B_i=[a_{i-1},a_i)`$, adjoining $`1`$ only to the last cell, even when $`p_n=0`$. Empty cells are allowed. The endpoint has measure zero. For an explicit ambiguity, take weights $`(p,1-p)`$ with $`0<p<1`$. Use $`[t,t+p)`$ and its complement in $`[0,1]`$ for $`0\leq t\leq 1-p`$. For $`s<t`$ the earlier interval has length $`\min(p,t-s)>0`$ outside the later one. Thus even identification modulo null sets leaves infinitely many choices. ◻

</div>

# The three probability laws remain distinct

## Born probabilities

For a density operator $`\rho`$ and projective outcomes $`\Pi_i`$, the Born weights are
``` math
p_i=\mathop{\mathrm{Tr}}(\rho\Pi_i).
```
Gleason’s theorem  shows, under its dimension and additivity hypotheses, that probability measures on the projection lattice have this density-operator form. It does not select $`\rho`$, an MTT outcome map, or a physical collapse mechanism. A basin model derives Born weights only if its independently selected pushforward is proved equal to this functional for all allowed states and measurement contexts.

The canonical q79 binary recorder now satisfies this demand on its declared output algebra: the selected normal state and capture map produce the operational quadratic weights without probability fitting. This closes one exact restricted case, not the quantified statement “for all allowed states and contexts.” In particular it does not make the Born, Hawking and cosmological laws pushforwards of one common measure.

## Hawking weights

Semiclassical Hawking occupation factors  arise from quantum-field mode propagation and Bogoliubov coefficients on a black-hole background. They are not a probability measure on the same sample space as a laboratory quantum instrument merely because both contain normalized weights. A common-source MTT theorem must construct $`O_{\mathrm{BH}}`$ and recover the temperature, greybody factors and state dependence, not insert them as basin labels.

Island formulae and entanglement-wedge reconstruction   provide entropy and recovery statements in declared gravitational/holographic settings. Their natural comparison here is restricted recovery on a code algebra. They do not establish the global MTT projection or a common Born–Hawking measure.

## Cosmological measures

A cosmological probability law requires a declared solution/history space, symplectic or other measure, gauge quotient, cutoff and conditioning prescription  . Even a canonical measure on a finite model can become ambiguous after regularization of an infinite ensemble. Inflationary attraction can change distributions dynamically but does not by itself select the initial measure. Therefore a cosmological basin map is another independent source obligation.

## Testing the selected recorder as a common source

Fix the binary apparatus, its clock and the rule for reading the record *before* varying the input density. Write $`w=\mathop{\mathrm{Tr}}(P\rho P)`$ for the retained Haar weight. The selected model admits the whole interval $`0\leq w\leq1`$ even at fixed external label marginal. Indeed take that marginal tensored with a mixture of a unit vector on the Haar line and one on its orthogonal complement, with weights $`w,1-w`$.

#### What can move after a count.

Here the Haar line is that of the binary apparatus, not the two-dimensional mean space of the six-component sheet symbol. Write a completed classical record as $`r_0`$, including its time and, where present, a no-count outcome. Let its law be $`\nu`$ and its normalized conditional internal state be $`\rho_{r_0}`$. If each subsequent update keeps the label and is trace preserving within that label, then for every record event $`E`$
``` math
\int_E \mathop{\mathrm{Tr}}\bigl(\Phi_{r_0}(\rho_{r_0})\bigr)\,d\nu(r_0)=\nu(E).
```
The conditional state need not be stationary. Two such updates can even disagree on a later internal observable $`A`$: take a two-state factor initialized in the first basis vector, leave it fixed in one update and exchange the basis vectors in the other, and test the first basis projection. This is a distinction between the laws of two readouts, not a way of changing the stopped probabilities. Conversely, if a hidden variable is reused to set the next count rate, equality of the stored label alone is not the descent test for the enlarged record. That test must compare all admissible histories in a fibre.

#### The time variable.

At one anchor the stopped law has a no-count record $`\bot`$ of mass $`r=1/448`$. Put $`c=1-r`$ and $`\gamma=\log448`$. For $`0<s\leq1`$ the first-count densities are $`w\gamma e^{-\gamma s}`$ and $`(1-w)\gamma e^{-\gamma s}`$. The conditional time coordinate on either occupied mark is
``` math
u=\frac{1-e^{-\gamma s}}c,\qquad
 s=-\frac{\log(1-cu)}{\gamma}.
```
It is uniform, since the integrated density up to $`s`$ on that mark, divided by its mass, is $`u`$. Assigning a value at the zero-probability endpoint $`u=0`$ has no effect. Thus the same stopped law in new coordinates is
``` math
\mu_w=r\delta_\bot+c\bigl[w\,U_P+(1-w)\,U_Q\bigr],
```
where $`U_P,U_Q`$ are uniform probability laws on the two disjoint marked unit intervals. For $`w=1/3`$ the three record masses are $`1/448,149/448,149/224`$. The conditional time comes from the recorder itself.

#### An exact test for fixed readouts.

Let $`\nu_w`$ be a family of probability laws on a standard Borel space. One measurable map $`f`$ of the above record realizes all $`\nu_w`$ if and only if
``` math
\nu_w=w\nu_1+(1-w)\nu_0,\qquad
 \exists y_\star\quad
 \min\{\nu_1(\{y_\star\}),\nu_0(\{y_\star\})\}\geq r .
```
Necessity follows on evaluating every inverse image and taking $`y_\star=f(\bot)`$. Conversely set $`f(\bot)=y_\star`$. On each marked interval realize $`(\nu_j-r\delta_{y_\star})/c`$ for the corresponding endpoint $`j=1,0`$. These are probability laws by the common atom condition. To see the realization directly, embed the output measurably in the real line with Borel image. For each embedded residual law of distribution function $`F`$ use $`\inf\{x:F(x)\geq u\}`$ for $`0<u<1`$. Its lower level sets agree with $`u\leq F(x)`$ there by monotonicity and right continuity. The embedded law is recovered, so the inverse embedding applies almost surely. Use $`y_\star`$ on the exceptional set.

For three prescribed marginals impose the test three times and take the tuple of the resulting maps *on the same record*. For a prescribed joint law impose it once on the joint space. A fitted realization proves feasibility only. Nothing here selects the physical maps from the upper dynamics.

#### Consequences at the checkpoint.

An atomless history law fails even for one preparation. The actual three-outcome record is already available, but a forced binary answer with the eventual weights $`(w,1-w)`$ incurs a sharp error. For any event $`A`$ used as the first answer,
``` math
\inf_A\sup_{0\leq w\leq1}|\mu_w(A)-w|=1/448.
```
If $`\bot\in A`$ use $`w=0`$, otherwise use $`w=1`$. The event that the first mark is $`P`$ attains the bound. Conditioning on a count or waiting longer changes the question.

## What the complete count record supplies

A longer record changes the available randomness. It need not change which features of the preparation are visible. For a fixed sampling step $`t>0`$, set $`r_t=e^{-\gamma t}`$. In the Markov counting model, every scan acts by scalars on the two orthogonal blocks. The zero scan has squared coefficient $`r_t`$ on both. A nonzero scan has coefficient zero on at least one of the blocks. On a given block the squared coefficients sum to one. Consequently the probability of any finite sequence of scans is the sum of two products with weights $`w,1-w`$. Equality on cylinders gives the full path measure
``` math
\mathsf{P}_\rho=w\,\Pi_P+(1-w)\,\Pi_Q ,
```
where $`\Pi_i`$ is the product of the one-scan laws on block $`i`$. The mixture index is absent from the sample space. Almost surely the first nonzero scan identifies its block, since the probability of $`n`$ initial silent scans is $`r_t^n`$.

#### Exact representation on the full tape.

For a nonempty standard Borel output space, a family $`\nu_\rho`$ is obtained by one fixed measurable function of this path if and only if there are two fixed probability laws $`\nu_P,\nu_Q`$ with
``` math
\nu_\rho=w\,\nu_P+(1-w)\,\nu_Q .
```
This includes joint output spaces. The forward implication is linearity of pushforward. For the converse, each specified sequence has prefix probability at most $`\max(r_t,1-r_t)^n`$ under either sector law. Both laws therefore have zero singleton masses. Encode the count sequence by a measurable embedding into the real line. Its distribution function under either sector is continuous, so evaluation of that function on the encoded sequence gives a uniform variable under the corresponding law. Indeed, any interval of quantile levels collapsing to one value would give a point mass. Apply the quantile construction on the chosen output space separately in each sector and use the sector identified by the record to choose the map. This requires access to the infinite path. It asserts measurable representation, with no bound on decoding time.

#### Three readings without a designed sampler.

Let $`I`$ be the first reported block, $`N`$ the number of silent scans before the first active scan and $`B_j`$ the activity bit of the $`j`$th subsequent scan. Write $`w_P=w`$, $`w_Q=1-w`$ and $`p_t(0)=r_t`$, $`p_t(1)=1-r_t`$. On the observed path itself,
``` math
\Pr(I=i,N=n,B_1=b_1,\ldots,B_m=b_m)
 =w_i r_t^n(1-r_t)\prod_{j=1}^m p_t(b_j).
```
To see this, work on block $`i`$. The prefix consists of $`n`$ silent scans and one active scan. The specified later bits use disjoint coordinates. Multiplying their probabilities and then weighting the block gives the formula, even when one input weight is zero. It gives independence of the three readings. Each infinite bit history has mass zero by the same prefix estimate. At $`t=1`$ the waiting ratio is $`1/448`$, fixed by the clock. This is a waiting time, with no identification of a count interval with an energy quantum.

#### A two-tail thermal test.

As a test target take one ideal bosonic mode with $`\Pr(N=k)=(1-q)q^k`$, $`0\leq q<1`$. A fixed number readout makes the probabilities of $`N\geq1`$ and $`N\geq2`$ affine in $`w`$. These probabilities must be $`q`$ and $`q^2`$. The midpoint identities force $`q(0)=q(1)`$ and then $`q`$ is constant. Even if the requested ratio initially depends on the full preparation, agreement with the first tail already forces dependence through $`w`$ alone.

If both tails approximate the requested $`q(w),q(w)^2`$ to uniform absolute error $`\epsilon`$, then
``` math
\epsilon\ \geq\ \frac{(q(1)-q(0))^2}{24}.
```
Indeed each requested midpoint differs from its endpoint average by at most $`2\epsilon`$. Squaring the first midpoint costs at most $`4\epsilon`$ since both numbers lie in $`[0,1]`$. The mean square minus the squared mean of the endpoints is therefore at most $`6\epsilon`$ and equals $`(q(1)-q(0))^2/4`$. This tests a specified pair of tails. Deriving an actual Hawking state, mode weights and greybody factors remains separate.

## What a reset changes

Consider $`k`$ independently prepared copies of the same input, each with its own complete count tape. The distinction between these copies and successive observations of one preparation is essential. With $`k`$ copies, the probability of any fixed joint event $`A`$ has the form
``` math
\mathsf P^{(k)}_w(A)
    =\sum_{j=0}^k w^{k-j}(1-w)^j\,a_j(A),\qquad a_j(A)\geq0 .
```
Expand the product of the $`k`$ mixtures and group sector strings by the number $`j`$ of $`Q`$ entries. Each $`a_j`$ is the sum of the conditional event probabilities for those strings.

#### A finite test.

Allow rejection. Let $`A_n`$ mean acceptance and an output at least $`n`$, with acceptance probability $`s_i>0`$ at input $`i`$. Suppose $`\mathsf P^{(k)}_{w_i}(A_n)=s_i q_i^n`$ for $`n=0,\ldots,d-1`$ at $`d`$ inputs with pairwise distinct ratios. After dividing rows by $`s_i`$, the resulting matrix $`(q_i^n)`$ factors through the $`k+1`$ coefficient rows above. Its Vandermonde determinant is nonzero. Thus $`d\leq k+1`$.

#### Two interior inputs suffice for the entire law.

Let $`0<v<1`$ and $`0\leq w\leq1`$. Comparing the two block probabilities term by term gives
``` math
C=\max\{w/v,(1-w)/(1-v)\},\qquad
 \mathsf P^{(k)}_w(A)\leq C^k\mathsf P^{(k)}_v(A).
```
For acceptance probabilities $`s,s'>0`$ and conditional ratios $`q,q'`$, equalities on all the tails imply $`s q^n\leq C^k s'
(q')^n`$. If $`q>q'`$, division by $`q^n`$ contradicts this inequality as $`n\to\infty`$. Interchanging two interior inputs proves equality of the ratios. For conditional absolute errors bounded by $`\epsilon`$ on both tails at index $`n`$, the same argument gives
``` math
\epsilon\ \geq\
 \frac{s q^n-C^k s'(q')^n}{s+C^k s'} .
```
When $`q>q'`$ the right side is strictly positive at a finite $`n`$. The two inputs must use the same event rule. The denominator retains the cost of rejection.

#### An explicit change of experiment.

Allow independent fresh runs with no fixed upper bound. On each run read the first active scan. Count the initial $`P`$ results, stopping at the first $`Q`$. For $`w<1`$, the number $`K`$ so obtained satisfies
``` math
\Pr(K\geq n)=w^n,\qquad \Pr(K=n)=(1-w)w^n .
```
These are the probabilities of a prefix and the difference of two nested prefixes. Every individual run reaches an active scan almost surely, and the number of runs is finite almost surely since $`w^n\to0`$. For $`w=1`$ the procedure never stops almost surely. This construction uses the product of fresh preparation laws. It supplies a variable geometric ratio under that extra assumption.

<div class="corollary">

**Corollary 9** (Measure-separation verdict). *The stopped q79 recorder cannot deterministically produce an atomless history law at the checkpoint. Its full sampled record does give a sector, a geometric wait and a diffuse activity history jointly. With any fixed finite number of independent preparations, a common readout with positive acceptance cannot yield different exact geometric ratios at two interior weights. A common upper MTT measure for measurement, radiation and cosmology remains open.*

</div>

<div class="proof">

*Proof.* The stopped restriction follows from the mass at $`\bot`$. The joint cylinder formula gives the three actual readings. The two likelihood bounds give the finite-copy restriction. Applying Theorem <a href="#thm:push" data-reference-type="ref" data-reference="thm:push">7</a> to the physical comparison still requires a selected measure and the three physical maps. A waiting-time law alone supplies no radiation spectrum, and a diffuse bit sequence supplies no map to a cosmological solution. ◻

</div>

# Computational irreducibility

<div id="prop:undecidable" class="proposition">

**Proposition 10** (Conditional undecidability transfer). *Suppose an MTT basin-membership problem is computably defined and there is a computable reduction from the halting problem to it. Then no algorithm decides membership for all admissible inputs.*

</div>

<div class="proof">

*Proof.* Such a decision algorithm, composed with the reduction, would decide the halting problem. ◻

</div>

This conditional proposition is exact but does not establish undecidability for a specific MTT barrier. That requires an explicit encoding and reduction. Complexity or sensitive dependence alone is insufficient.

# MTT promotion contract

A theorem unifying the three domains must emit:

1.  a selected upstairs measurable or quantum state space $`\mathcal X`$;

2.  one normalized measure/state $`\mu`$ selected without using the three target laws;

3.  a flow or channel and a proof of the descent condition on each claimed domain;

4.  explicit outcome maps $`O_{\mathrm{meas}},O_{\mathrm{BH}},O_{\mathrm{cos}}`$;

5.  a proof that their pushforwards equal the Born, Hawking and cosmological laws, including domain-specific corrections;

6.  declared code algebras and recovery maps for every island or measurement claim;

7.  an independent source of any time arrow or entropy monotonicity; and

8.  a computable reduction before any MTT undecidability claim is promoted.

The current finite $`q=79`$ operators, shared-circle candidate and preprojection language program now provide the capture measure for the canonical binary one-anchor recorder. They do not yet extend it to all allowed apparatus contexts, select one ontic history, or provide the black-hole and cosmological maps required by the common source theorem.

# Version delta

The following changes were introduced with the revision of the original projection and recovery arguments. The dated revision notes above record later changes to the probability tests.

- replaces the false no-right-inverse argument by the descent and exact-recovery theorems;

- distinguishes a measurable section from recovery of the original state;

- proves that a noninjective shadow can still have reversible quotient dynamics;

- treats POVM instruments and islands as updates or restricted code recovery;

- separates structural analogies from a common probability measure;

- proves the nonuniqueness of basin representations of arbitrary weights;

- no longer identifies Born, Hawking and cosmological weights without one upper measure and three derived pushforwards;

- records the exact canonical q79 binary-recorder output law without extending it past its selected apparatus domain;

- makes entropy growth and the time arrow independent source obligations; and

- reduces computational irreducibility to a conditional transfer theorem pending an explicit MTT reduction.

# A fixed record with a changing environment

Consider a register that retains a definite value on every continuation under discussion. This tests one coordinate of the state. It does not say that the subsequent law of another coordinate depends only on that value. A useful intervention keeps the register intact, replaces the incident particle with a fresh one and varies the waiting time. Compare continuations with equal register and equal preparation. If the count changes with the preceding history, the record alone fails as a state for that prediction. The record has not become reversible.

The finite examples in distinguish what is needed here. A restart of the same particle with a new environment can fail even without the ability to transfer any signal to another particle. Transfer to a fresh visitor requires an interaction with a common evolving state. In the converse direction, if a comparison decouples the matter from that state, a persistent geometric difference need not be visible in a count. Neither the decision to condition on an outcome nor the choice of an initial ensemble is settled by this dynamical question.

# May an unread visit be omitted?

Fix the earlier preparation and every subsequent setting. Let $`X`$ be the subnormalized state from the past, $`Y`$ a later effect brought back to the same cut, and $`J_b`$ the operations of an inserted device in a frame where silent passage is the identity. With no side path across the cut, the three quantities of interest are
``` math
\operatorname{tr}YX,\qquad
  \sum_b\operatorname{tr}YJ_b(X),\qquad
  \operatorname{tr}YJ_b(X).
```
The second expression is the marginal of the last, not automatically the first. Assume no change in future controls according to the record; otherwise the effects also depend on $`b`$. With $`D=\sum_b J_b`$, omission preserves every admitted reading precisely when
``` math
(D-I)\mathcal V_{\rm past}\subseteq
                  \mathcal V_{\rm future}^{\perp},
```
where the two real spans are generated by the $`X`$’s and $`Y`$’s and the orthogonal is for trace pairing. This is just bilinearity, so it requires no physical preparation of a negative combination. If the spans are full on a common matrix space, $`D`$ must act there as the identity. Smaller spans can hide a nonzero disturbance.

For example, consider the incident and departing particles of with a contact of small duration $`h`$ and the two possible weak settings. The spatial factors have mean zero, but mean square five. Start with a unit trace on the eligible left arm. The unread visit transfers $`20x^2h^2+O(h^3)`$ of the trace to the other arm for coupling $`x\ne0`$, by the switch amplitude $`2x`$ before spatial weighting. Trace is conserved. Nevertheless the map is not identity on the pair of internal charge blocks. Where the earlier and later spans separate those blocks, some actual past and future choices distinguish omission from an unread visit. This conclusion needs no observer to have learned the missing visitor’s result.

There is no inconsistency of the probability law at a fixed schedule. The comparison is between two different schedules. Nor does a permanent classical record imply that the surviving system has stopped responding. Both issues require specifying which operations remain available, as in .

# Conclusion

Projection can hide information, obstruct autonomous descent, or prevent recovery, but these are different statements. The corrected mathematics identifies exactly which one holds. The canonical binary recorder derives the stopped operational weights and a particular joint history law. A finite number of fresh preparations obeys a likelihood bound that can be tested at two input weights. Measurement, black-hole reconstruction and cosmology remain genuinely suggestive MTT shadow bridges because all involve restricted observables, coarse descriptions and source-selection problems. Their strong unification is still open: it requires one selected upper measure and three independently computed pushforwards, while objective single-history selection requires an additional instrument or trajectory theorem. This narrower formulation preserves the useful idea while making every future promotion testable.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The descent, recovery, and measure-separation results are structural. The open strict-upgrade ledger does not provide a common probability source and is included precisely to prevent profile closure from being mistaken for that missing theorem.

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

99 P. Nero, *Canonical q79 Fock output measure and second-moment capture descent*, frozen source, 2026. <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_fock_output_measure/artifact.json>.

A. M. Gleason, *Measures on the closed subspaces of a Hilbert space*, Journal of Mathematics and Mechanics **6**, 885–893 (1957), doi:10.1512/iumj.1957.6.56050.

E. Knill and R. Laflamme, *A theory of quantum error-correcting codes*, Physical Review A **55**, 900–911 (1997), arXiv:quant-ph/9604034.

D. Petz, *Sufficient subalgebras and the relative entropy of states of a von Neumann algebra*, Communications in Mathematical Physics **105**, 123–131 (1986).

S. W. Hawking, *Particle creation by black holes*, Communications in Mathematical Physics **43**, 199–220 (1975), doi:10.1007/BF02345020.

G. W. Gibbons, S. W. Hawking and J. M. Stewart, *A natural measure on the set of all universes*, Nuclear Physics B **281**, 736–751 (1987), doi:10.1016/0550-3213(87)90425-1.

G. Penington, *Entanglement wedge reconstruction and the information paradox*, Journal of High Energy Physics **2020**, 2 (2020), arXiv:1905.08255.

A. Almheiri, N. Engelhardt, D. Marolf and H. Maxfield, *The entropy of bulk quantum fields and the entanglement wedge of an evaporating black hole*, Journal of High Energy Physics **2019**, 63 (2019). P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468> P. Nero, *Modal Triplet Theory and History-Dependent Stochastic Processes: Fixed-State Indivisibility, Markov Order, and the Quantum Boundary*, Zenodo, version 7 (2026). <https://doi.org/10.5281/zenodo.18254862> P. Nero, *Why Decoherence Cannot Replace Measurement Outcome-Resolved Dynamics Without a Fundamental Measurement Postulate in Modal Triplet Theory*, Zenodo, version 9 (2026). <https://doi.org/10.5281/zenodo.18261892> P. Nero, *The Projection–Admissibility Principle Descent, Recovery, and Structural Constraints on Effective Description*, Zenodo, version 8 (2026). <https://doi.org/10.5281/zenodo.18255838>

</div>
