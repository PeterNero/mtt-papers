---
abstract: |
  Measurement is not taken to be a fundamental act, an observer intervention, or a separate kind of physics. It is an ordinary system–apparatus–environment process described with a retained physical record. If that record is discarded, the same coupling is represented only by a nonselective channel. Decoherence can suppress interference and stabilize preferred records, but the record-discarded channel does not contain an outcome label or a conditional state update. We make this data distinction exact in finite-dimensional quantum theory and then state its consequence for Modal Triplet Theory (MTT). For a pointer resolution $`\{P_a\}`$, the dephasing channel $`\Delta_P(\rho)=\sum_aP_a\rho P_a`$ is completely positive and trace preserving, removes every off-diagonal pointer block, and preserves all pointer populations. We prove that the same nonselective channel is compatible with distinct outcome instruments having different probability laws. Hence the channel alone specifies neither records nor their probabilities.

  An MTT basin boundary or chart exit has the same logical limitation: it marks the failure of a supplied effective chart, but it does not choose a successor basin. A complete outcome-resolved model must additionally provide an outcome-indexed completely positive instrument or a normalized selection-completion kernel, together with its source and domain. This yields a rigorous conditional bridge between record-discarded intra-basin suppression and record-resolved inter-basin continuation. Both are ordinary physical dynamics; the distinction concerns which data the effective description retains. The current canonical q79 binary recorder supplies an exact stopped-output law on its declared finite domain, but general apparatus contexts, a universal Born-source theorem, and objective single-history actualization remain open. Projection, noninjectivity, admissibility loss, and chart exit alone specify none of those missing outcome-resolved data. An example separates record stability from reset of the interacting environment and from selection of an outcome. A two-sector calculation shows how a weak label can reveal a distinction that the same unread loss of coherence need not report.
current_version: "v9"
date: 31 December 2026
generated_from_main_tex_sha256: ac143cde17bb88d9569f90575032099e3a3fc965ffb20233af07be2e061ab93a
paper_id: why-decoherence-cannot-replace-measurement-a-projection-f6e29ea2
release_state: edition
title: "Why Decoherence Cannot Replace Measurement Outcome-Resolved Dynamics Without a Fundamental Measurement Postulate in Modal Triplet Theory"
author:
- Peter Nero
---

# Why Decoherence Cannot Replace Measurement Outcome-Resolved Dynamics Without a Fundamental Measurement Postulate in Modal Triplet Theory

Peter Nero. 31 December 2026

## Abstract

Measurement is not taken to be a fundamental act, an observer intervention, or a separate kind of physics. It is an ordinary system–apparatus–environment process described with a retained physical record. If that record is discarded, the same coupling is represented only by a nonselective channel. Decoherence can suppress interference and stabilize preferred records, but the record-discarded channel does not contain an outcome label or a conditional state update. We make this data distinction exact in finite-dimensional quantum theory and then state its consequence for Modal Triplet Theory (MTT). For a pointer resolution $`\{P_a\}`$, the dephasing channel $`\Delta_P(\rho)=\sum_aP_a\rho P_a`$ is completely positive and trace preserving, removes every off-diagonal pointer block, and preserves all pointer populations. We prove that the same nonselective channel is compatible with distinct outcome instruments having different probability laws. Hence the channel alone specifies neither records nor their probabilities.

An MTT basin boundary or chart exit has the same logical limitation: it marks the failure of a supplied effective chart, but it does not choose a successor basin. A complete outcome-resolved model must additionally provide an outcome-indexed completely positive instrument or a normalized selection-completion kernel, together with its source and domain. This yields a rigorous conditional bridge between record-discarded intra-basin suppression and record-resolved inter-basin continuation. Both are ordinary physical dynamics; the distinction concerns which data the effective description retains. The current canonical q79 binary recorder supplies an exact stopped-output law on its declared finite domain, but general apparatus contexts, a universal Born-source theorem, and objective single-history actualization remain open. Projection, noninjectivity, admissibility loss, and chart exit alone specify none of those missing outcome-resolved data. An example separates record stability from reset of the interacting environment and from selection of an outcome. A two-sector calculation shows how a weak label can reveal a distinction that the same unread loss of coherence need not report.

# Revision note: Version 9

**Supersedes.** Version 8.

**Reason.** A noisy record and a dephasing channel can both preserve the same sector populations.

**Resolution.** Give a criterion for preserving every within-sector state and distinguish an informative record from a phase coin.

**Retained content.** The source and outcome qualifications are unchanged.

**Remaining boundary.** The polynomial reconstruction is an operation on a specified law, not a way of obtaining outcomes from the unread channel alone.

# Scope and Claim Tier

Throughout this paper, “measurement” names no privileged physical process. It means an ordinary interaction whose macroscopic record is included in the description. The title’s phrase “cannot replace” is therefore a statement about information: a record-discarded marginal cannot provide the outcome-resolved data that were discarded.

Environment-induced decoherence is a dynamical account of interference suppression and pointer stability \[[2](#ref-Zurek2003),[3](#ref-Schlosshauer2005)\]. The definite-outcome problem asks for something else: why an individual run has a recorded outcome, what its conditional post-measurement state is, and what law governs the alternatives. Conflating these questions obscures both the success of decoherence and the data still required for measurement.

This revision separates four claim tiers.

1.  **Established measurement mathematics.** Channels describe nonselective dynamics; instruments describe outcome probabilities and conditional updates \[[1](#ref-DaviesLewis1970)\].

2.  **Exact result of this paper.** A dephasing channel does not determine an instrument, and loss of an effective chart does not determine a continuation kernel.

3.  **Conditional MTT bridge.** If a selected MTT descent emits basins, basin-preserving channels, and an inter-basin completion instrument, then record-discarded and record-resolved descriptions can be represented as intra- and inter-basin operations of the same physical system.

4.  **Current selected finite-domain result.** The canonical q79 binary one-anchor recorder emits an operational stopped-output measure and second-moment capture descent on its declared domain \[[6](#ref-NeroQ79Recorder)\]. This is not yet a universal apparatus theorem or an objective single-history theorem.

No result below derives a Born source, physical time, entropy arrow, or objective actualization from projection alone. The analysis is finite-dimensional so that every map and norm is elementary. The distinction extends to normal instruments on operator algebras, but that extension is not needed here.

# Channels, Pointer Blocks, and Decoherence

Let $`\mathcal H`$ be a finite-dimensional Hilbert space and let
``` math
\mathsf D(\mathcal H)=\{\rho\geq0:\operatorname{Tr}\rho=1\}.
```
A finite pointer resolution is a family of mutually orthogonal projections $`P=\{P_a\}_{a\in A}`$ satisfying $`\sum_aP_a=I`$.

<div class="definition">

**Definition 1** (Nonselective dephasing channel). The $`P`$-dephasing channel is <a id="eq:dephasing"></a>
``` math
\begin{equation}
 \Delta_P(\rho)=\sum_{a\in A}P_a\rho P_a.

\end{equation}
```
Its pointer-coherence functional is <a id="eq:coherence"></a>
``` math
\begin{equation}
 C_P(\rho)^2
 =\sum_{\substack{a,b\in A\\a\neq b}}
   \lVert P_a\rho P_b\rVert_2^2,

\end{equation}
```
where $`\lVert X\rVert_2^2=\operatorname{Tr}(X^\dagger X)`$.

</div>

<div id="prop:dephasing" class="proposition">

**Proposition 2** (What dephasing does). *The map $`\Delta_P`$ is completely positive and trace preserving. For every $`\rho\in\mathsf D(\mathcal H)`$,
``` math
C_P(\Delta_P(\rho))=0,
 \qquad
 \operatorname{Tr}(P_a\Delta_P(\rho))=\operatorname{Tr}(P_a\rho)
```
for all $`a\in A`$.*

</div>

<div class="proof">

*Proof.* For any finite ancilla, the $`(i,j)`$ block of
``` math
\sum_a (I\otimes P_a)X(I\otimes P_a)^*
```
is $`\Delta_P(X_{ij})`$. Each summand is positive for positive $`X`$, which proves complete positivity. Cyclicity of the trace gives $`\operatorname{Tr}(P_a\rho P_a)=\operatorname{Tr}(P_a\rho)`$, so summing preserves the trace. Orthogonality gives $`P_a\Delta_P(\rho)=P_a\rho P_a`$. Taking a trace proves the weight identity. Multiplying on the right by $`P_b`$ for $`b\ne a`$ kills the block, so every term in the squared coherence vanishes. ◻

</div>

More general decoherence dynamics may approach $`\Delta_P`$ only asymptotically, may include dissipation, and may have an approximate pointer resolution. None of those refinements changes the type of the object: discarding the environmental record produces a nonselective quantum channel. It produces a density operator, not a classical outcome label.

<div id="ex:qubit" class="example">

**Example 3** (Suppression without an outcome). For $`\mathcal H=\mathbb C^2`$, let $`P_0=\lvert0\rangle\langle0\rvert`$, $`P_1=\lvert1\rangle\langle1\rvert`$, and $`\lvert+\rangle=(\lvert0\rangle+\lvert1\rangle)/\sqrt2`$. Then
``` math
\Delta_P(\lvert+\rangle\langle+\rvert)
 =\frac12P_0+\frac12P_1.
```
The off-diagonal blocks vanish, but the output is not either conditional state $`P_0`$ or $`P_1`$, and no recorded value $`0`$ or $`1`$ appears in the channel output.

</div>

# Outcome-Resolved Processes Require an Instrument

An ordinary physical coupling can be represented at two resolutions. If its classical record is discarded, it gives a nonselective channel. If the record is retained, it gives an outcome-resolved instrument.

<div id="def:instrument" class="definition">

**Definition 4** (Quantum instrument). A finite quantum instrument is a family $`\{\mathcal I_a\}_{a\in A}`$ of completely positive, trace-nonincreasing maps such that
``` math
\mathcal I_{\mathrm{ns}}=\sum_{a\in A}\mathcal I_a
```
is trace preserving. For input $`\rho`$ it defines <a id="eq:instrument-law"></a>
``` math
\begin{equation}
 p(a\mid\rho)=\operatorname{Tr}\mathcal I_a(\rho),
 \qquad
 \rho_a=\frac{\mathcal I_a(\rho)}{p(a\mid\rho)}
 \quad\text{when }p(a\mid\rho)>0.

\end{equation}
```

</div>

The instrument contains three pieces absent from the record-discarded channel: an outcome index, its probability, and its conditional update. This does not introduce a fundamental measurement postulate. It is the outcome-resolved bookkeeping of the same kind of physical interaction. If one additionally claims that exactly one ontic history is actualized, that stronger ontology must identify what constitutes the realized event; it is not required for the ordinary operational meaning of a detector record.

<div id="thm:underdetermination" class="theorem">

**Theorem 5** (A nonselective channel does not select an instrument). *The dephasing channel alone need not determine outcome probabilities or conditional states. In particular, for the two-outcome qubit resolution of Example [2.3](#ex:qubit), the Lüders instrument
``` math
\mathcal I_0(\rho)=P_0\rho P_0,\qquad
 \mathcal I_1(\rho)=P_1\rho P_1
```
and, for every $`q\in[0,1]`$, the instrument
``` math
\mathcal J^{(q)}_0(\rho)=q\Delta_P(\rho),\qquad
 \mathcal J^{(q)}_1(\rho)=(1-q)\Delta_P(\rho)
```
have the same nonselective channel $`\Delta_P`$. On $`\lvert+\rangle\langle+\rvert`$ their outcome laws are respectively $`(1/2,1/2)`$ and $`(q,1-q)`$.*

</div>

<div class="proof">

*Proof.* On any finite ancilla the two pointer operations act by conjugation with $`I\otimes P_a`$. They preserve positivity. Their sum gives the dephasing operation on every block. Nonnegative multiples of that sum preserve positivity at every such amplification. Both instruments have total output trace $`\operatorname{Tr}\rho`$. For a positive input the two branch traces are nonnegative, so neither exceeds the input trace.

Write $`\rho_+=|+\rangle\langle+|`$ and $`M=I/2`$. Directly,
``` math
P_0\rho_+ P_0=P_0/2,\qquad P_1\rho_+ P_1=P_1/2,
 \qquad \Delta_P(\rho_+)=M .
```
The other two outputs are $`qM`$ and $`(1-q)M`$. Taking traces proves the asserted laws. At $`q=0`$ the first operation vanishes, and at $`q=1`$ the second vanishes. No conditional state is assigned to a branch of zero probability. For $`q=1/2`$ the two laws agree exactly, yet normalization gives $`P_0,P_1`$ for the pointer instrument and $`M,M`$ for the second. The upper left entries $`1,0`$ and $`1/2,1/2`$ already distinguish both updates. ◻

</div>

<div id="cor:nonselection" class="corollary">

**Corollary 6** (Decoherence non-selection). *For the qubit example, the unread channel and the initial state alone fix neither the outcome law nor the conditional update. No single label has positive probability for every compatible instrument, so these data cannot force a realized label.*

</div>

<div class="proof">

*Proof.* The choices $`q=0`$ and $`q=1`$ give disjoint sets of possible labels for the very same input and unread map. The fair choice and the pointer measurement give different updates even with the same two probabilities. ◻

</div>

The artificial family $`\mathcal J^{(q)}`$ is not proposed as a physical detector. Its purpose is logical: after the record is discarded, the channel does not encode which outcome-resolved process produced it. A source theorem must select the detector coupling, readout algebra, and instrument independently of the observed target probabilities.

# The Missing Selection-Completion Map

The basin language used in MTT can be made precise without turning chart failure into an outcome theorem. Let $`U\subseteq\mathsf D(\mathcal H)`$ be the domain of an effective chart and let $`\{\mathcal B_a\}_{a\in A}`$ be declared measurable successor regions.

<div id="def:kernel" class="definition">

**Definition 7** (Selection-completion kernel). For a boundary state $`\eta\in\partial U`$, a selection-completion kernel is a probability kernel
``` math
K_\partial(a,d\sigma\mid\eta)
```
on $`A\times\mathsf D(\mathcal H)`$ satisfying <a id="eq:kernel-normalization"></a><a id="eq:kernel-support"></a>
``` math
\begin{align}
 &\sum_{a\in A}\int_{\mathsf D(\mathcal H)}
 K_\partial(a,d\sigma\mid\eta)=1,
 \\
 &K_\partial\bigl(a,\mathsf D(\mathcal H)\setminus\mathcal B_a\mid\eta\bigr)=0.

\end{align}
```
Its nonselective continuation is the barycenter <a id="eq:barycenter"></a>
``` math
\begin{equation}
 T_K(\eta)=
 \sum_{a\in A}\int_{\mathsf D(\mathcal H)}
 \sigma\,K_\partial(a,d\sigma\mid\eta).

\end{equation}
```

</div>

A deterministic continuation is the special case in which the kernel is a point mass. An affine completely positive realization is more strongly encoded by an instrument. Definition [4.1](#def:kernel) is deliberately minimal: it completes the effective mathematical description; it does not add a special physical act. It exposes exactly the data that the phrase “capture into a basin” must supply.

<div id="prop:chart" class="proposition">

**Proposition 8** (Chart exit does not determine continuation). *The statement that a trajectory reaches $`\partial U`$ does not determine $`K_\partial`$. Suppose the measurable successor regions $`\mathcal B_0,\mathcal B_1`$ for two distinct labels contain states $`\sigma_0,\sigma_1`$, respectively. Then both
``` math
K^{(0)}_\partial(a,d\sigma\mid\eta)
 =\delta_{a0}\delta_{\sigma_0}(d\sigma)
```
and
``` math
K^{(1)}_\partial(a,d\sigma\mid\eta)
 =\delta_{a1}\delta_{\sigma_1}(d\sigma)
```
satisfy Equations [(4.1)](#eq:kernel-normalization) and [(4.2)](#eq:kernel-support). They give different labeled outcomes. Their nonselective continuations differ if and only if $`\sigma_0\ne\sigma_1`$.*

</div>

<div class="proof">

*Proof.* Each kernel is constant in the boundary input and places total mass one on its allowed label and state. The label-zero event has probabilities one and zero. Integrating out the label in Equation [(4.3)](#eq:barycenter) gives $`\sigma_0`$ and $`\sigma_1`$. If both regions contain the same point, choosing it twice preserves the distinction in the record but removes it from the state. Boundary membership supplies no rule for choosing the record. ◻

</div>

Thus admissibility loss has a precise, limited meaning: the current effective chart no longer controls the continuation. It does not imply that projection “enforces” one particular capture. A selected action, detector coupling, boundary condition, instrument, or kernel must do that work.

# A Correct Conditional MTT Bridge

The useful core of the original paper can now be stated without overclaiming.

<div id="def:basin" class="definition">

**Definition 9** (Typed basin model). A typed basin model consists of:

1.  a state space and declared basin regions $`\mathcal B_a`$;

2.  within-basin channels $`\mathcal D_a`$ satisfying $`\mathcal D_a(\mathcal B_a)\subseteq\mathcal B_a`$ on their stated domains;

3.  a pointer or record algebra;

4.  a selection-completion instrument or kernel at every claimed inter-basin event; and

5.  a source certificate identifying how these objects descend from the same selected MTT data.

</div>

<div id="thm:bridge" class="theorem">

**Theorem 10** (Conditional record-discarded–record-resolved bridge). *In a typed basin model let the discarded channel preserve $`\mathcal B_a`$ and suppress off-diagonal pointer blocks. Let a positive-probability record lead with probability one to $`\mathcal B_b`$ disjoint from $`\mathcal B_a`$. Then the discarded action stays in the initial basin and the conditional action leaves it almost surely. They can describe one process when the resolved actions average to that channel on the stated domain. Even with this agreement the channel alone need not determine the resolved law.*

</div>

<div class="proof">

*Proof.* Preservation gives the first assertion. A resolved branch with zero mass outside $`\mathcal B_b`$ gives zero mass to $`\mathcal B_a`$. Averaging over entrances and dividing by a positive record mass preserves this zero. Distinct indices without disjointness would not suffice.

For a concrete common process take a two-block pointer and let $`p=\operatorname{Tr}(P_0\rho)`$. Write $`D_i=P_i\rho P_i`$. Report the high and low records by the respective unnormalized maps
``` math
D_0+qD_1,\qquad (1-q)D_1,\qquad 0\leq q\leq1 .
```
They are completely positive by the same ancillary calculation as in Proposition [2.2](#prop:dephasing). Their sum is $`\Delta_P`$, so each is trace nonincreasing on positive inputs. Declare a middle basin $`1/4<p<3/4`$, a high basin $`p\geq3/4`$ and a low basin $`p\leq1/4`$. The discarded channel preserves the middle basin.

Test the resolved maps on the declared input slice $`p=1/2`$. The high record has mass $`(1+q)/2`$ and conditional pointer weight $`1/(1+q)`$. The low record has mass $`(1-q)/2`$ and conditional weight zero when it occurs. For $`q=0`$ and $`q=1/3`$ both records occur with positive probability and both leave the middle basin. The high-record probabilities are $`1/2`$ and $`2/3`$, and the corresponding conditional weights are 1 and $`3/4`$. Thus even matching the discarded map on every input leaves a choice of resolved laws. The stated basin assignment for the resolved records has only been used on the specified slice. ◻

</div>

Under the disjointness and average conditions just stated, the two descriptions have the following roles.
``` math
\boxed{
\begin{aligned}
\text{record discarded} &\longleftrightarrow
  \text{intra-basin suppression and record stabilization},\\
\text{record retained} &\longleftrightarrow
  \text{an outcome-indexed inter-basin instrument or kernel}.
\end{aligned}}
```
The arrow is a typed representation, not an ontological division into “measurement physics” and ordinary physics, and not a proof that both sides have already been emitted by one universal MTT source.

# What Current MTT Results Supply

Several earlier formulations attributed too much to noninvertible projection. A noninjective map can identify microscopic states without selecting a time arrow, an entropy law, a probability measure, or a representative of each fiber. The corrected MTT shadow-bridge analysis states exact descent and restricted-recovery criteria and treats measurement instruments as selected updates, not inverse maps \[[4](#ref-NeroProjectionProbability)\].

There is nevertheless a concrete positive result. On the canonical q79 binary one-anchor Fock recorder, the selected normal state on the commuting nondemolition output algebra induces a stopped output law, and second-moment capture descent is exact on the declared finite-symbol domain \[[6](#ref-NeroQ79Recorder)\]. No observed probability or fitted stochastic parameter is added on that domain.

That theorem closes an operational finite-domain row; it does not prove:

- the corresponding construction for every allowed apparatus context;

- finite-bandwidth and non-Markov corrections;

- a pre-quantum probability semantics, if one is demanded;

- objective actualization of one ontic history; or

- that every admissibility boundary carries the same completion law.

Those statements require their own same-source theorems.

## A permanent mark with a moving conditional state

Let $`P_i`$ be mutually orthogonal projections summing to the identity of a finite output space. Consider a trace-preserving channel $`\Phi(\rho)=\sum_a K_a\rho K_a^*`$ after registration. Exact preservation of the pointer probabilities for *every* input is equivalent to $`\Phi^*(P_i)=P_i`$ for each $`i`$. It has a stronger operator consequence. For $`v`$ in the $`j`$-th subspace and $`i\ne j`$,
``` math
\sum_a\|P_iK_av\|^2
  =\langle v,\Phi^*(P_i)v\rangle=0 .
```
Thus every $`K_a`$ is block diagonal. Conversely such blocks and $`\sum_a K_a^*K_a=I`$ imply the fixed-projector equations.

Nothing in this proof fixes the internal state in a block. For example $`K_i=U_iP_i`$, with $`U_i`$ unitary on the $`i`$-th subspace, removes the cross terms between different marks in a single step. Repeated application still transports the state in that subspace by $`U_i`$. A later probe can distinguish two different motions only if it has access to something beyond the fixed pointer algebra. This is a sufficient mechanism for persistent records with internal motion, not a deduction of those blocks from the observed stability of one state. Loss of cross terms here is a property of the reduced channel, not a theorem of microscopic irreversibility.

<a id="sec:recorder-source-interface"></a>

## Source transport does not remove underdetermination

The Born/record companion contextualizes the frozen canonical output law and the conditional continuum compiler \[[12](#ref-BornCompanion),[8](#ref-FrozenFock),[9](#ref-FrozenContinuum)\]. The latter requires a supplied positive self-adjoint Hessian, an invariant rank-three sector with kernel/support ranks one and two, and a selected isometry intertwining its projectors with the finite pair. With the same clock and minimal coupling, it transports the stopped instrument, including conditional states. Approximate intertwiners give bounded-horizon estimates, with a probability floor needed after conditional normalization. It is not a theorem that any decohering channel supplies those inputs; physical endpoint, finite map and tails, and clock selection remain additional obligations.

The Locality companion explains the separate operational ontology non-entailment result \[[11](#ref-LocalityCompanion),[10](#ref-FrozenOntology)\]. Single-record and coactual completions can share the same channel, dilation, and state-valued instrument; the canonical 448-atom partition supplies the finite single-record witness. This is a stronger-data distinction than Theorem [3.2](#thm:underdetermination): specifying an instrument removes channel-level ambiguity about record probabilities, but it still supplies no actuality predicate. The countermodel neither selects a universal hidden-variable theory nor refutes many-worlds. It prevents an exact operational transport result from being reported as an ontological choice.

# Relation to Standard Outcome-Resolved Dynamics

## Decoherence and pointer stability

Standard decoherence theory derives suppression of interference in reduced states through system–environment entanglement and explains the dynamical selection and stability of preferred pointer structures \[[2](#ref-Zurek2003),[3](#ref-Schlosshauer2005)\]. Proposition [2.2](#prop:dephasing) is the finite idealization of this nonselective effect. It agrees with, rather than replaces, the standard account.

## Instruments and trajectories

The Davies–Lewis instrument formalism associates classical outcome statistics and conditional quantum operations with a measurement \[[1](#ref-DaviesLewis1970)\]. Quantum-trajectory descriptions add a monitored record and an unravelling of a nonselective master equation. Different unravellings can represent the same ensemble channel, so the master equation alone does not select a unique record process. This is not evidence for a special measurement force. It says only that MTT must emit the ordinary detector coupling, physical readout, and outcome-resolved instrument, not merely reproduce their record-discarded reduced channel.

## Redundant records

Environmental redundancy can explain why information in a pointer observable is robustly accessible. Redundancy is compatible with the distinction made here: it concerns the proliferation of record information, whereas Theorem [3.2](#thm:underdetermination) concerns the missing outcome-resolved law when only the nonselective channel is supplied. No claim that Darwinism presupposes a particular MTT selection mechanism is needed.

## Collapse models

Objective-collapse models append nonlinear or stochastic state dynamics that does more than suppress ensemble coherences. Whether an MTT limit reproduces one such model is a separate source-and-error problem. Even an exact dephasing semigroup can possess a random-unitary unravelling and therefore does not by itself prove objective collapse \[[5](#ref-NeroGravityCollapse)\].

# Consequences and Non-Consequences

## Born weights

If the Lüders instrument is supplied, then
``` math
p(a\mid\rho)=\operatorname{Tr}(P_a\rho)
```
follows immediately. This is an evaluation of a selected instrument, not a derivation of that instrument from decoherence. Basin sizes can represent arbitrary finite probability vectors, so matching target weights by basin volume is not predictive unless the measure and partition were independently selected \[[4](#ref-NeroProjectionProbability)\].

## Irreversibility

Reduced decoherence may be effectively irreversible because environmental records are inaccessible, and an instrument may produce persistent records. Neither fact follows from noninjectivity alone. An arrow of time requires a declared state, boundary condition, semigroup, record algebra, or other asymmetric source.

## Undecidability

No algorithmic undecidability theorem follows from the existence of basin boundaries. Such a theorem requires a computably specified MTT decision problem and an explicit reduction from a known undecidable problem. The earlier claim that quantum probability arises because selection is undecidable is therefore withdrawn.

## Single outcomes

An operational instrument predicts the distribution and conditional state of records. It does not by itself settle whether one ontic history is fundamental, emergent, or interpretation-relative. Any stronger single-history claim must identify an actualization object and prove its relation to the instrument.

# Outcome-Resolved Dynamics Promotion Contract

A universal MTT detector-and-record theorem must emit, from one selected source:

1.  the physical state and observable algebras;

2.  the pointer or record algebra and apparatus coupling;

3.  the nonselective channel with its approximation domain and errors;

4.  the outcome instrument or completion kernel;

5.  normalization, positivity, and coarse-graining consistency;

6.  the probability source without observed target weights as inputs;

7.  stable record formation;

8.  any claimed objective actualization rule; and

9.  transport to general apparatus contexts, including finite-bandwidth and non-Markov regimes.

The canonical q79 recorder supplies a nontrivial subset of this contract on one finite domain. The remaining rows should be attacked as source and transport theorems, not filled by interpreting chart exit as selection.

# Version Delta

Relative to version 1, this revision:

- retains the distinction between intra-basin suppression and inter-basin selection;

- states explicitly that measurement is ordinary record-forming physics, not a fundamental act or observer-dependent postulate;

- defines decoherence as a nonselective channel and proves its exact suppression properties;

- adds an explicit quantum instrument and a selection-completion kernel;

- proves that one nonselective channel supports different instruments and probability laws;

- proves that chart exit does not select a successor basin or kernel;

- replaces asserted projection-enforced capture by a conditional typed basin theorem;

- records the exact finite-domain q79 recorder result at its current tier;

- withdraws Born, irreversibility, undecidability, and objective-outcome inferences from projection or admissibility loss alone; and

- adds a testable promotion contract for future universal measurement claims.

# Completing a record without resetting the apparatus

Take a record sector with mutually exclusive labels. Subsequent evolution may preserve every label and still act differently on the degrees of freedom within each sector. For example, a unitary that is block diagonal in the register acts this way even when its blocks produce quite different responses to the next input. Protecting a label therefore does not imply a reset of the other degrees of freedom. This example starts after a label is available; it does not turn dephasing into a choice of one label.

In the encounter comparison of \[[13](#ref-QMotion)\] the first incident system can be removed entirely. Under the stated interaction and release rules, another system can respond to what remained. A stationary operation that starts afresh on every trial is not an innocent description of this possibility. Conversely, an absence of response in the particle channel does not prove that the entire environment was reset: the comparison can decouple that channel.

To use such an effect in a theory of measurement one must specify which transition produces the recorded value, what preserves it and what is presented to subsequent trials. Evidence for the last two stages does not supply the first.

# How can a weak label contain a sharp question?

Let $`P,Q=I-P`$ be two nonempty orthogonal sectors. Suppose a binary instrument has completely positive operations $`J_+,J_-`$ with trace-preserving sum $`D`$. Ask that $`D`$ preserve every pure density within each sector. This is stronger than conserving two populations and weaker than preserving superpositions across them.

In fact it suffices to preserve a basis of rays in each sector and one linear combination with all its coefficients nonzero in that basis. Positivity forces every Kraus matrix to take each basis vector into its own line. The extra ray makes its coefficients equal within a sector. Each matrix is therefore $`a_jP+b_jQ`$, with the two coefficient columns of norm one. On the four blocks $`PP,QQ,PQ,QP`$ the two operations multiply by the respective lists
``` math
(a,b,z,\bar z),\qquad (1-a,1-b,w,\bar w),
  \qquad |z|\le\sqrt{ab},\quad
  |w|\le\sqrt{(1-a)(1-b)} .
```
Here $`a,b`$ are the probabilities of the positive label within the sectors, not Kraus amplitudes.

Suppose $`a>b`$. The unique dominant eigenvalue of $`J_+`$ is $`a`$, in the sense of distinct spectral values; its eigenspace is the entire first matrix block. Similarly the dominant value of $`J_-`$ is $`1-b`$. Hence
``` math
(J_+/a)^n(X)\longrightarrow PXP,\qquad
 (J_-/(1-b))^n(X)\longrightarrow QXQ .
```
The two limiting maps are already real polynomials of degree at most three in the respective operations: interpolate on the distinct values, pairing conjugates. Interchange the labels if $`a<b`$. This is an algebraic extraction given the labelled maps. It asks for no coincident measurements or conditioning on rare strings, and has no uniform precision as $`a-b`$ tends to zero.

For the unread channel the coherence factor satisfies
``` math
|z+w|\le\sqrt{ab}+\sqrt{(1-a)(1-b)}
          \le \sqrt{1-(a-b)^2} .
```
The last step follows by squaring and comparing the determinant of the two unit vectors of square roots with $`|a-b|`$. The converse fails even at zero coherence. A sharp sector measurement has operations $`PXP,QXQ`$. A fair label independent of the state with both operations equal to $`(PXP+QXQ)/2`$ has exactly the same unread channel. Only the first record says which sector was occupied.

For the active pair in \[[13](#ref-QMotion)\] the sectors can refer to the lepton being charged or neutral at fixed total pair charge. They are not a superposition of different total charges. Extracting these two questions from a calibrated instrument is different from requiring its insertion to preserve every subsequent response; see \[[14](#ref-QRead)\]. Neither construction derives the outcome law from dephasing.

# Conclusion

Measurement is ordinary physics. Nothing in this paper gives it a fundamental status, a privileged observer, or a separate force. The title means only that a record-discarded description cannot supply the outcome-resolved data it omits. A nonselective channel can erase off-diagonal pointer blocks and stabilize records while containing no outcome index. Retaining the record requires an instrument or completion kernel that supplies outcome probabilities and conditional updates. The same channel can be associated with different outcome-resolved instruments, and the same chart exit can be continued by different kernels.

This does not invalidate the MTT basin picture. It makes the picture precise. Intra-basin suppression and inter-basin record formation may be stages or resolutions of one physical process once both are emitted from selected source data. MTT already has an exact operational account on one canonical finite q79 recorder domain. Extending that result to general apparatus contexts and controlled memory effects is the operational frontier. Objective single-history actualization is a separate, stronger question, not part of what makes an ordinary interaction a measurement.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The separation between a nonselective channel and an outcome instrument is proved within the paper. The open strict-upgrade ledger supplies no outcome law, Born source, or one-history selection and is cited only as a stronger unresolved corpus boundary.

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

\[1\] E. B. Davies and J. T. Lewis, *An operational approach to quantum probability*, Communications in Mathematical Physics **17**, 239–260 (1970). <https://doi.org/10.1007/BF01647093>

<a id="ref-Zurek2003"></a>

\[2\] W. H. Zurek, *Decoherence, einselection, and the quantum origins of the classical*, Reviews of Modern Physics **75**, 715–775 (2003). <https://doi.org/10.1103/RevModPhys.75.715>

<a id="ref-Schlosshauer2005"></a>

\[3\] M. Schlosshauer, *Decoherence, the measurement problem, and interpretations of quantum mechanics*, Reviews of Modern Physics **76**, 1267–1305 (2005). <https://doi.org/10.1103/RevModPhys.76.1267>

<a id="ref-NeroProjectionProbability"></a>

\[4\] P. Nero, *Projection, Probability, and Irreversibility: A Descent, Recovery, and Measure-Separation Framework for MTT Shadow Bridges*, v6 (2026). <https://doi.org/10.5281/zenodo.25503153>

<a id="ref-NeroGravityCollapse"></a>

\[5\] P. Nero, *Gravitationally Induced Collapse as an Effective Limit of Modal Triplet Theory*, corrected version 3 manuscript (2026).

<a id="ref-NeroQ79Recorder"></a>

\[6\] P. Nero, *Canonical q79 Fock Output Measure and Second-Moment Capture Descent Theorem*, MTT QM Source Proof repository (2026). <https://github.com/PeterNero/mtt-qm-source-proof>

<a id="ref-NeroFoundation"></a>

\[7\] P. Nero, *Modal Triplet Theory: Foundation*, Zenodo (2025). <https://doi.org/10.5281/zenodo.16949762>

<a id="ref-FrozenFock"></a>

\[8\] P. Nero, *Canonical q79 Fock output measure and second-moment capture descent*, frozen source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_fock_output_measure/artifact.json>.

<a id="ref-FrozenContinuum"></a>

\[9\] P. Nero, *Continuum Hessian-to-recorder compiler*, frozen source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_continuum_recorder_compiler/artifact.json>.

<a id="ref-FrozenOntology"></a>

\[10\] P. Nero, *q79 operational ontology non-entailment*, frozen source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_ontology_nonentailment/artifact.json>.

<a id="ref-LocalityCompanion"></a>

\[11\] P. Nero, *Locality, Coherent Alternatives, and Physical Records: An Interpretive Account of Quantum Experiments in Modal Triplet Theory*, unpublished version 2 (September 2026), subsection *Operational data do not force many actual worlds*.

<a id="ref-BornCompanion"></a>

\[12\] P. Nero, *Born-Compatible Record Measures and the Classical Concentration Limit: Separate Theorems and Their MTT Interface*, current version 3 (September 2026), Section 4. Released concept DOI: 10.5281/zenodo.18261841.

<a id="ref-QMotion"></a>

\[13\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468>

<a id="ref-QRead"></a>

\[14\] P. Nero, *Measurement as Physical Disturbance, Outcome Completion, and Record Stabilization in Modal Triplet Theory*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.17177404>
