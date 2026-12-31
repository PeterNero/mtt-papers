---
abstract: |
  The Born rule and the emergence of classical behavior are related, but they are not the same mathematical problem. The first fixes outcome probabilities for a declared quantum preparation and instrument. The second asks when retained records and observables are well approximated by one stable classical alternative. We formulate their interface without identifying them. Standard Gleason-type results recover trace probabilities only after additive or effect-noncontextual probability assumptions are supplied; they do not select an MTT source measure. The current q79 program now provides a stronger, domain-specific result: its canonical binary one-anchor Fock recorder emits an exact stopped-output measure and second-moment capture descent from the selected normal state, without an added Born axiom, stochastic primitive, fit, or observed probability on that domain. General apparatus contexts and objective single-history actualization remain open. Separately, we prove exact concentration and persistence bounds. If one record has probability at least $`1-\varepsilon`$, the law is within $`\varepsilon`$ in total variation of a deterministic record, bounded observables differ by at most $`\varepsilon`$ times their oscillation, and a record with per-step escape probability at most $`\eta`$ survives $`n`$ steps with probability at least $`1-\varepsilon-n\eta`$. These statements define a controlled classical limit. They do not derive the outcome weights or select one realized history. A protected record can remain concentrated while the environment produces history-dependent counts in a later trial. Under a specified coherent ready evolution, the first three nonconstant coefficients of an endpoint reading determine a family spectrum in the chosen clock units.
current_version: "v7"
date: 31 December 2026
generated_from_main_tex_sha256: efae11c6cc89598ff7ae6e7b750522481271f075c424f3494c09aba79ed15579
paper_id: why-the-born-rule-and-the-classical-limit-are-the-same-a68ca872
release_state: edition
title: "Born-Compatible Record Measures and the Classical Concentration Limit: Separate Theorems and Their MTT Interface"
author:
- Peter Nero
---

# Born-Compatible Record Measures and the Classical Concentration Limit: Separate Theorems and Their MTT Interface

Peter Nero. 31 December 2026

## Abstract

The Born rule and the emergence of classical behavior are related, but they are not the same mathematical problem. The first fixes outcome probabilities for a declared quantum preparation and instrument. The second asks when retained records and observables are well approximated by one stable classical alternative. We formulate their interface without identifying them. Standard Gleason-type results recover trace probabilities only after additive or effect-noncontextual probability assumptions are supplied; they do not select an MTT source measure. The current q79 program now provides a stronger, domain-specific result: its canonical binary one-anchor Fock recorder emits an exact stopped-output measure and second-moment capture descent from the selected normal state, without an added Born axiom, stochastic primitive, fit, or observed probability on that domain. General apparatus contexts and objective single-history actualization remain open. Separately, we prove exact concentration and persistence bounds. If one record has probability at least $`1-\varepsilon`$, the law is within $`\varepsilon`$ in total variation of a deterministic record, bounded observables differ by at most $`\varepsilon`$ times their oscillation, and a record with per-step escape probability at most $`\eta`$ survives $`n`$ steps with probability at least $`1-\varepsilon-n\eta`$. These statements define a controlled classical limit. They do not derive the outcome weights or select one realized history. A protected record can remain concentrated while the environment produces history-dependent counts in a later trial. Under a specified coherent ready evolution, the first three nonconstant coefficients of an endpoint reading determine a family spectrum in the chosen clock units.

# Revision note: Version 7

**Supersedes.** Version 6.

**Reason.** A stopped label, a time of arrival and a count with no time label are different data.

**Resolution.** Calculate the first three informative coefficients of a specified marked arrival law and prove what they determine.

**Retained content.** The source-measure and persistence assumptions remain separate.

**Remaining boundary.** The endpoint attachment, known timing and filtering of the ready sector are hypotheses.

# The corrected relation

There are at least four distinct questions in a measurement process.

1.  Which alternatives can become physical records?

2.  What probabilities are assigned to those records?

3.  When are interference terms between records operationally negligible?

4.  When is one record so dominant and stable that a deterministic classical description is accurate?

A fifth question may be asked: why is one individual record actual rather than another? Standard operational quantum mechanics need not answer that question in order to predict recorded frequencies. Any ontic completion must answer it without confusing the answer with the probability law.

The old title compressed questions 2 and 4 into one problem. The corrected claim is narrower and more useful:
``` math
\boxed{
\begin{gathered}
\text{Born-compatible record law}
+\text{ concentration and stability}\\
\Longrightarrow
\text{ controlled classical predictions}
\end{gathered}
}
```
Each input has its own hypotheses and can fail independently.

# Measurement as an ordinary physical instrument

Let $`\mathcal{H}`$ be a complex Hilbert space and $`\rho`$ a density operator. A finite quantum instrument is a family
``` math
\{\mathcal{I}_i\}_{i\in I}
```
of completely positive, trace-nonincreasing maps such that $`\sum_i\mathcal{I}_i`$ is trace preserving. Its effects are
``` math
E_i=\mathcal{I}_i^*(\mathbf{1}),\qquad
E_i\geq0,\qquad
\sum_iE_i=\mathbf{1}.
```
The operational outcome law and conditional post-measurement state are <a id="eq:instrument"></a>
``` math
\begin{equation}
p_i=\operatorname{Tr}(\rho E_i),\qquad
\rho_i'=\frac{\mathcal{I}_i(\rho)}{p_i}
\quad(p_i>0).

\end{equation}
```

Nothing in [(2.1)](#eq:instrument) makes measurement metaphysically privileged. An apparatus is a physical interaction that amplifies alternatives into records. The instrument formalism records the input-output statistics and state update of that interaction.

Suppose an upper model has measurable record regions $`B_i`$ and an upper probability law $`\mu_{\rho,\mathcal{I}}`$ for the preparation and apparatus context. The exact compatibility equation is <a id="eq:basin-trace"></a>
``` math
\begin{equation}
\mu_{\rho,\mathcal{I}}(B_i)=\operatorname{Tr}(\rho E_i)
\qquad\text{for every }i.

\end{equation}
```
Writing down normalized basin weights does not prove [(2.2)](#eq:basin-trace). The source law, the record regions, and the equality to the trace weights all require independent construction.

# What Gleason-type theorems establish

Gleason’s theorem starts with a probability measure on the closed subspaces, or equivalently projections, of a real or complex Hilbert space of dimension greater than two. Countable additivity on mutually orthogonal subspaces implies that the measure has the trace form
``` math
\mu(P)=\operatorname{Tr}(\rho P)
```
for a positive trace-class operator $`\rho`$ \[[1](#ref-Gleason1957)\]. Extensions using positive-operator-valued measurements recover the trace form for generalized effects and can include two-dimensional systems \[[2](#ref-CavesEtAl2004)\].

These are representation theorems. Their assumptions already include a probability assignment satisfying strong consistency conditions. They show the form that such an assignment must take; they do not derive an upper physical measure from non-injective projection.

For an MTT application, the logical order is therefore:
``` math
\begin{gathered}
\text{selected preparation and record measure}\\
+\text{additivity or effect noncontextuality}
\end{gathered}
\Longrightarrow
\text{trace representation},
```
followed by a separate proof of the basin–trace equality [(2.2)](#eq:basin-trace). This separation prevents a conditional reconstruction from being reported as a source theorem.

# Current q79 Born status

## The exact canonical domain

The current q79 program closes a specific operational domain. For the canonical binary one-anchor recorder:

- the finite Hilbert/state/observable data and reduced dynamics are fixed;

- the commuting nondemolition Fock output algebra supplies the record events;

- the selected normal state emits the stopped output measure;

- second-moment capture descent is exact; and

- no separate Born axiom, stochastic primitive, observed probability, or numerical fit is added on that domain.

Thus equation [(2.2)](#eq:basin-trace) has a selected operational realization for that binary apparatus context. This is stronger than the conditional Gleason-only status of the earlier paper. The following source chain explains why; it does not replace ordinary normal-state operational semantics with a pre-quantum probability theory.

<a id="sec:frozen-output"></a>

## The stopped output law and second-moment descent

Let $`P,Q=I-P`$ be the canonical orthogonal projectors and let $`u=t/t_0`$, $`\gamma=\log448`$. The two-channel vacuum Fock coupling uses $`L_P=\sqrt\gamma P`$, $`L_Q=\sqrt\gamma Q`$. Its commuting nondemolition output algebra is the algebra of record events, and restriction of the selected normal state supplies its probability measure \[[4](#ref-FrozenFock)\]. The no-count amplitude and its effect are different:
``` math
K_0(u)=e^{-\gamma u/2}I,\qquad K_0(u)^*K_0(u)=e^{-\gamma u}I.
```
For a first count at $`s`$ with label $`a\in\{P,Q\}`$, and for the ready event at horizon $`u`$, the stopped law and instrument are
``` math
\begin{aligned}
\mu_\rho(ds,a)&=\gamma e^{-\gamma s}\operatorname{Tr}(\rho P_a)\,ds,\quad 0<s\leq u,\\
\mathcal I_{\rm ready}^{u}(\rho)&=e^{-\gamma u}\rho,\\
\mathcal I_a^u(\rho)&=(1-e^{-\gamma u})P_a\rho P_a.
\end{aligned}
```
The instrument sums to the dephasing channel, not to one selected outcome. Its normalization follows from $`P+Q=I`$. For the selected first carrier basis preparation, the conditional label weights are $`1/3,2/3`$; at $`u=1`$ the ready, $`P`$, and $`Q`$ weights are $`(1,149,298)/448`$. These numbers are consequences of the declared source and clock, not fitted frequencies.

If two normalized preparation ensembles have the same second moment $`\rho=\int |z\rangle\langle z|\,d\lambda(z)`$, every stopped event and state-valued instrument output agrees. This is the exact capture descent. For example, the equal ensemble of a unit vector in each of $`P,Q`$ and the equal ensemble of their normalized plus/minus superpositions have the same density matrix and recorder label weights $`1/2,1/2`$. Their bare fourth moments $`\int\|Pz\|^4d\lambda`$ are $`1/2`$ and $`1/4`$. The latter statistic is a counterexample to an unrestricted geometric basin claim, not a counterexample to this output measure: it is not the recorder’s event effect.

<a id="sec:minimal-recorder"></a>

## Why the meter and its clock are part of the source

The minimal-action source distinguishes two constructions that should not be conflated \[[5](#ref-FrozenMinimal)\]. A two-state defect meter can use $`K_r=P+cQ`$, $`K_d=sQ`$, where $`c^2+s^2=1`$. A ready-plus-two-label meter instead uses $`K_r=cI`$, $`K_P=sP`$, $`K_Q=sQ`$, retaining information about both channels. Fresh three-state pointers with $`c^2=e^{-\gamma\Delta}`$ reproduce the exact channel and stopped law on the time grid. Their Fock limit supplies the continuous recorder.

A fixed bounded Hamiltonian on a finite meter cannot generate an exact positive-rate Markov dephasing law from time zero in a product preparation: the reduced derivative at zero is Hamiltonian, while dissipative loss starts at second order. Repeated-interaction couplings with the singular $`\Delta^{-1/2}`$ scaling evade that finite-meter obstruction in the specified limit. This is a limit theorem, not an exact finite-bandwidth apparatus theorem. Nor does the unread channel identify its instrument: an informative meter and a state-independent phase-flip record can realize the same dephasing channel.

<span id="sec:hessian-recorder" label="sec:hessian-recorder"></span> The Hessian-source refinement identifies what the repair action contributes \[[6](#ref-FrozenHessian)\]. With the finite defect normalization $`D_{\rm fin}^*D_{\rm fin}=Q`$,
``` math
S_{\rm fin}(w)=\frac{\kappa}{4|G|}
\sum_{g\in G}\|(I-\rho(g))w\|^2
=\frac\kappa2\|D_{\rm fin}w\|^2,
```
the positive Hessian square root is $`\sqrt\kappa Q`$. It selects the zero/positive support and hence the binary projector pair. The declared minimal-disturbance meter, preparation-blind clock, and apparatus context then give the minimal recorder source. This does not add a new universal measurement axiom. It also does not identify the stiffness $`\kappa`$ with an independently predicted physical detector rate.

For unequal channel rates the total hazard in a normalized pure state is $`\gamma_P\|P\psi\|^2+\gamma_Q\|Q\psi\|^2`$. It is preparation-blind exactly when the two rates agree. Thus equal rates implement a stated clock condition, not a conclusion of the projector alone. Normalized unequal-angle instruments exist and explain why specifying only the repair Hessian would leave apparatus freedom. Pure repair energy is not the physical signed action, and neither cost descent nor this positive square root selects one ontic record.

<a id="sec:continuum-recorder"></a>

## The conditional continuum compiler

The continuum compiler begins with a *supplied* positive self-adjoint augmented Hessian, an invariant three-mode sector with kernel/support ranks one and two, and a selected isometry $`T`$ intertwining that sector’s $`P/Q`$ with the finite projectors \[[7](#ref-FrozenContinuum)\]. With the same clock, minimal Luders coupling, and no added Hamiltonian, intertwining the bounded jump and drift operators lifts to the Fock cocycle by uniqueness. Consequently the stopped measure and state-valued paths transport as well. An exact Fourier-conjugated three-mode example with Hessian eigenvalues $`0,2,5`$ demonstrates the compiler; it is not selection of a physical continuum HYM Hessian.

The approximate version gives a useful consumer contract. For an isometry $`T`$ with projector defect $`\varepsilon=\|P_fT-TP_c\|`$, the projector-weight error is at most $`\varepsilon`$, and the finite-horizon label-mass error is at most $`(1-e^{-\gamma u})\varepsilon`$. The unnormalized projected state has trace-norm error at most $`2\varepsilon+\varepsilon^2`$. If both conditional weights are at least $`m>0`$, a conservative normalized-state bound is
``` math
\|\rho'_{a,f}-T\rho'_{a,c}T^*\|_1
\leq \frac{2(2\varepsilon+\varepsilon^2)}{m}.
```
Without the weight floor, rare-event normalization need not be stable. These estimates require the declared isometry and do not control arbitrary nonisometric encoders or unproved cutoff tails.

The still missing physical inputs are the selected continuum endpoint, metric, Hessian, low sector, finite comparison map and tails, and apparatus clock. This is an internal geometric source problem, not a reopening of the already established canonical Cauchy quantum model or its binary law.

<a id="sec:projective-records"></a>

## Records on projective overlaps and at long times

The projective descent result transports both probabilities and conditional states \[[8](#ref-FrozenProjectiveRecords)\]. On overlaps, $`\rho_j=U_{ij}\rho_iU_{ij}^*`$ and $`P_{a,j}=U_{ij}P_{a,i}U_{ij}^*`$; the instrument intertwines under the same conjugation. Traces agree and central projective phases cancel. Thus one need not choose global vector phases to define physical record laws. This is a statement on the specified open constant-rank stratum, not an automatic extension through the example’s harmonic rank jump from three to seven.

For the selected root preparation, the long-time nonselective state has nonzero eigenvalues $`1/3,2/3`$, hence purity $`5/9`$. It is neither of the two selective states. This example connects directly to the next section: exact loss of cross-sector coherence and exact Born-compatible record weights need not make one record dominant. Projective consistency also does not decide which record is actual. No new role for an observer is required for either the ordinary instrument or its conditional state update.

<a id="sec:ontology-consumer"></a>

## Why an output law does not choose an ontology

The Locality companion contextualizes the frozen operational ontology non-entailment result \[[10](#ref-LocalityCompanion),[9](#ref-FrozenOntology)\]. At the canonical checkpoint, a 448-atom probability space with record classes of sizes 1, 149, and 298 gives one label per atom and the same law as the unitary recorder. Attaching its ordinary conditional states also preserves the instrument, not just the three probabilities. A coactual completion can retain the same operational data. Hence those data select neither ontology. This is a context-specific countermodel, not a settings-independent global hidden-variable theory or a physical actualization source. It supports the distinction between record probability, concentration, and actualization used in this paper without duplicating the source theorem.

## The quantifier boundary

The canonical result does not yet prove:

- the same descent for every allowed apparatus and preparation context;

- controlled corrections for finite-bandwidth or non-Markov detectors;

- a pre-quantum probability semantics, if one is demanded;

- or objective selection of one ontic history.

The correct status is therefore tiered:
``` math
\begin{array}{ll}
\text{canonical q79 binary one-anchor output law:}&\text{exact},\\
\text{universal physical apparatus family:}&\text{open},\\
\text{objective single-history actualization:}&\text{open}.
\end{array}
```

# Decoherence is not concentration

Let $`\mathcal{D}`$ be dephasing in a pointer decomposition. If
``` math
\frac12\|\rho-\mathcal{D}(\rho)\|_1\leq\delta,
```
then every effect $`0\leq E\leq\mathbf{1}`$ satisfies <a id="eq:decoherence-bound"></a>
``` math
\begin{equation}
\left|
\operatorname{Tr}(\rho E)-\operatorname{Tr}(\mathcal{D}(\rho)E)
\right|
\leq\delta.

\end{equation}
```
This is the operational meaning of approximate decoherence for the declared effect family: coherences alter probabilities by at most $`\delta`$.

Equation [(5.1)](#eq:decoherence-bound) does not imply that one diagonal weight is near one. The state
``` math
\frac12|0\rangle\langle0|
+\frac12|1\rangle\langle1|
```
is exactly decohered and maximally nonconcentrated on its two pointer records. Decoherence helps explain stable alternatives and suppression of interference \[[3](#ref-Zurek2003)\]; a separate concentration estimate is needed for an approximately deterministic record.

# The finite classical concentration theorem

Let $`I`$ be a finite record set and let
``` math
p=(p_i)_{i\in I}
```
be a probability law. For a function $`f:I\to\mathbb{R}`$, define
``` math
\operatorname{osc}(f)=\max_{i\in I}f(i)-\min_{i\in I}f(i).
```

<div class="theorem">

**Theorem 1** (Classical concentration). *Suppose a record $`i_\star`$ satisfies
``` math
p_{i_\star}\geq1-\varepsilon
\qquad(0\leq\varepsilon\leq1).
```
Then <a id="eq:tv"></a><a id="eq:observable"></a>
``` math
\begin{align}
d_{\mathrm{TV}}(p,\delta_{i_\star})
&=1-p_{i_\star}\leq\varepsilon,
\\
\left|
\sum_{i\in I}p_i f(i)-f(i_\star)
\right|
&\leq\varepsilon\,\operatorname{osc}(f)

\end{align}
```
for every real function $`f`$ on $`I`$.*

</div>

<div class="proof">

*Proof.* Using the convention $`d_{\mathrm{TV}}(p,q)=\frac12\sum_i|p_i-q_i|`$,
``` math
d_{\mathrm{TV}}(p,\delta_{i_\star})
=\frac12\left(
1-p_{i_\star}+\sum_{i\neq i_\star}p_i
\right)
=1-p_{i_\star}.
```
Also,
``` math
\sum_i p_i f(i)-f(i_\star)
=\sum_{i\neq i_\star}
p_i\bigl(f(i)-f(i_\star)\bigr).
```
Taking absolute values and using $`|f(i)-f(i_\star)|\leq\operatorname{osc}(f)`$ gives [(6.2)](#eq:observable). ◻

</div>

This theorem gives an exact error budget for replacing the record law by the deterministic prediction $`i_\star`$. It does not say why $`p_{i_\star}`$ is large. That must follow from the preparation, dynamics, environment, control regime, or an MTT source theorem.

# Record persistence

Concentration at one time is not enough. A classical record should persist. Let $`X_0,X_1,\ldots`$ be a discrete-time record process on $`I`$. No Markov assumption is needed for the following conditional escape bound.

<div class="theorem">

**Theorem 2** (Finite-horizon persistence). *Let $`0\leq\varepsilon,\eta\leq1`$ and $`A_k=\{X_0=\cdots=X_k=i_\star\}`$. Suppose $`\Pr(A_0)\geq1-\varepsilon`$ and for every $`0\leq k<n`$,
``` math
\Pr(A_k\cap\{X_{k+1}\neq i_\star\})\leq\eta\,\Pr(A_k).
```
Then <a id="eq:persistence"></a>
``` math
\begin{equation}
\Pr(A_n)
\geq(1-\varepsilon)(1-\eta)^n
\geq1-\varepsilon-n\eta.

\end{equation}
```*

</div>

<div class="proof">

*Proof.* Whenever $`\Pr(A_k)>0`$, dividing the joint bound by $`\Pr(A_k)`$ gives the equivalent conditional escape bound. When $`\Pr(A_k)=0`$, both sides of the joint bound vanish. In either case
``` math
\Pr(A_{k+1})=\Pr(A_k)-\Pr(A_k\cap\{X_{k+1}\neq i_\star\})
 \geq(1-\eta)\Pr(A_k).
```
Since $`1-\eta\geq0`$, induction gives the first inequality. For the second, multiply Bernoulli’s inequality $`(1-\eta)^n\geq1-n\eta`$ by $`1-\varepsilon\geq0`$ and use $`n\varepsilon\eta\geq0`$. ◻

</div>

Equation [(7.1)](#eq:persistence) separates two classicality controls:
``` math
\varepsilon
=\text{initial nonconcentration},
\qquad
\eta
=\text{per-step record escape}.
```
A useful classical regime requires both to be small over the physical observation horizon.

#### The bound is sharp even with active internal motion.

Initialize the marked state with probability $`1-\varepsilon`$, put the remaining weight in an absorbing alternative and let the marked state escape to that alternative with probability $`\eta`$ at each step. Then the probability of the full marked run through $`n`$ transitions is exactly $`(1-\varepsilon)(1-\eta)^n`$. On every survival apply any unitary to a second, unobserved factor. This is a normalized update since the survival and escape probabilities sum to one, independently of the second factor.

At $`\varepsilon=\eta=0`$ choose a two-dimensional factor initially in one basis vector and exchange the basis vectors on each survival. Consecutive internal states have orthogonal supports even though the record is certain and never changes. Thus no bound tending to zero with $`\varepsilon,\eta`$ on the distance between internal states can follow from [(7.1)](#eq:persistence) alone. In particular a concentrated record cannot serve as evidence that all shared geometry has finished relaxing.

# How the two theorems fit together

<div class="center">

| Layer | Required object | What it establishes |
|:---|:---|:---|
| Alternatives | instrument effects and record algebra | available records |
| Probability source | selected state/measure and capture map | the values $`p_i`$ |
| Trace representation | additivity or effect noncontextuality | $`p_i=\operatorname{Tr}(\rho E_i)`$ |
| Decoherence | suppression of off-diagonal influence | classical mixture approximation |
| Concentration | $`p_{i_\star}\geq1-\varepsilon`$ | deterministic prediction with error $`\varepsilon`$ |
| Persistence | escape control $`\eta`$ | stable record over a finite horizon |
| Actualization | interpretation or additional dynamics | why one history is individually actual |

</div>

The same record labels and effects can appear in every row. That shared interface is the legitimate connection between the Born law and the classical limit. The logical arrows are not reversible. Concentration cannot derive the general Born weights, and a Born law need not be concentrated.

# A precise MTT completion target

To extend the canonical q79 result into a general Born-and-classical theorem, MTT must supply a family indexed by physical contexts $`c`$ and a classical regime parameter $`L`$:
``` math
\bigl(
\rho_{c,L},
\{\mathcal{I}_{i,c,L}\},
\mu_{c,L},
\{B_{i,c,L}\}
\bigr).
```
The required statements are:

1.  **Source equality.**
    ``` math
    \mu_{c,L}(B_{i,c,L})
    =\operatorname{Tr}(\rho_{c,L}E_{i,c,L})
    ```
    for every allowed context and outcome, with stated errors for nonideal detectors.

2.  **Concentration regime.** There is a selected $`i_\star(c,L)`$ and an explicit $`\varepsilon(c,L)\to0`$ such that
    ``` math
    \mu_{c,L}(B_{i_\star,c,L})\geq1-\varepsilon(c,L).
    ```

3.  **Persistence regime.** A derived escape bound $`\eta(c,L)`$ obeys
    ``` math
    n(L)\eta(c,L)\to0
    ```
    on the intended observation horizon.

4.  **Domain and interpretation.** The theorem states whether it is an operational record theorem only or also claims an ontic one-history law.

When these four rows are proved from the same selected source, the previous informal slogan can be replaced by a valid implication:
``` math
\begin{gathered}
\text{Born-compatible source law}\\
+\text{decoherence}\\
+\text{concentration}\\
+\text{persistence}
\end{gathered}
\Longrightarrow
\text{controlled classical record theory}.
```

# Consequences and non-consequences

The corrected separation yields several firm conclusions.

- Measurement can remain an ordinary physical interaction; no special conscious observer is needed in the mathematics.

- The current q79 binary recorder is a real advance over a purely conditional Gleason reconstruction.

- Classical behavior is quantitative: it comes with the three errors $`\delta`$, $`\varepsilon`$, and $`n\eta`$ for decoherence, concentration, and persistence.

- Exact decoherence does not imply a deterministic outcome.

- A sharply concentrated law does not explain the general Born rule.

- Operational probabilities do not, by themselves, select one ontic history.

- Projection can define record equivalence classes, but it does not create their measure.

The phrase “same problem” should therefore be retired. The two problems are adjacent stages of one physical workflow and can be tested on one common instrument, but their proof obligations remain distinct.

# Concentration does not reset a trial

Suppose the first register has the designated value except on an event of probability at most $`\varepsilon`$, and the conditional probability of leaving that value on each further step is bounded by $`\eta`$ on histories still retaining it. The bound $`1-\varepsilon-n\eta`$ on retention uses a sum over first exits. It does not require independent steps.

Now collect a second count while keeping the register protected. Even at $`\varepsilon=\eta=0`$ the remaining geometric state can contain information about the way that value was produced. The two-visit calculation in \[[11](#ref-QMotion)\] gives conditions for an earlier load to affect a fresh count. The comparison requires an interaction with the surviving state; a reset between visits can remove the effect. No failure of the record bound is involved.

Consequently the probability assigned to a protected label and the probability kernel for future trials need separate specifications. Replacing the latter by repeated samples of one law requires an independence or conditioning argument. Nor does a count conditioned on earlier success replace the joint probability of producing both records. A physical derivation of weights must keep track of the rejected trials as well.

# What does the time of a mark contribute?

Consider a particular attachment of a binary recorder, not an identification forced by the concentration bounds. Until the first mark let the ready amplitude be a scalar attenuation times the free coherent evolution. Let the total first-event density be known and positive on the interval used. For example with constant hazard $`\gamma`$ this density is $`\gamma e^{-\gamma t}`$; the value $`\log448`$ gives no event by unit time with probability $`1/448`$. Dividing the density of the positive mark by the total density at the same time gives the instantaneous expectation of its effect. This ratio is not the probability of a positive mark integrated to a stopping time.

#### One finite example.

Use the phase arm of \[[11](#ref-QMotion)\] at the stationary mark, a left launch on $`j=I/\sqrt3`$, equal incoherent weights on the three families, and an effect $`M`$ acting by multiplication on either the left or the right of a sheet matrix by $`E_{00}`$. Use the same side in both grades. Put
``` math
R=\begin{pmatrix}0&0&1\\1&1&0\\0&0&1\end{pmatrix},
  \quad T(X)=(RX+XR)/2,\quad
  H=\begin{pmatrix}0&T\\T^*&0\end{pmatrix},\qquad v=(j,0)^t .
```
For squared singular value $`\lambda`$, the generator in singular coordinates is $`\sqrt\lambda H`$. With $`D_0=\operatorname{diag}(M,M)`$, form $`D_{k+1}=i[H,D_k]/(k+1)`$. Either choice of side gives
``` math
\sum_{k\ge0}\langle v,D_k v\rangle t^k
  =\frac13-\frac{t^6}{864}+\frac{t^8}{3840}
                   -\frac{157t^{10}}{5806080}+O(t^{12}).
```
The two earlier even coefficients vanish; odd terms vanish by grade. The matrices are checked directly in \[[13](#ref-RecordedChecks)\]. Replace $`t`$ by $`\sqrt\lambda\,t`$ before averaging. Thus the time record supplies the sums of the third, fourth and fifth powers of the three squared singular values. No label identifying a family is needed.

#### Why these three sums suffice.

Suppose two nonnegative triples have equal sums at these orders. Their cumulative counting functions have difference $`F`$ of total variation at most six, starting and ending at zero. Ignoring zero intervals, it can change sign at most twice: it costs one unit to begin, two per reversal and one to return. A real polynomial $`p`$ of degree at most two can therefore be chosen with its sign on the nonzero intervals. If the triples differ, $`\int_0^\infty x^2p(x)F(x)\,dx>0`$. Integrating the step functions against this polynomial instead gives a linear combination of the three vanishing moment differences, a contradiction. The known count fixes the multiplicity at zero.

This is an inverse statement with an assumed time convention, source and effect. An unknown common speed rescales the inferred values. Unequal unknown family weights change the moment problem. An integrated bit does not supply these Taylor coefficients, and inserting the same device earlier can change the very trajectory being tested \[[12](#ref-QRead)\].

# Conclusion

Born probabilities and the classical limit share an outcome algebra, not a single theorem. A Born source theorem fixes the weights of records. Decoherence controls interference. Concentration makes one record approximately deterministic, and persistence keeps it stable. One-history actualization, if required, is another question.

MTT now closes more of this chain than version 1 reported correctly. The canonical q79 binary one-anchor Fock recorder has an exact stopped-output law and exact second-moment capture descent on its declared domain, without a fitted probability. The general apparatus family remains open. The classical concentration and persistence theorems proved here then state exactly what must be shown, after a valid record law exists, to obtain a controlled classical regime.

This separation is not a retreat from unification. It is the structure needed for a rigorous one: one source may eventually discharge several adjacent proof obligations, but none is counted as solved merely because the same record labels appear in all of them.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The concentration and persistence bounds are proved in this paper. The five contextual sources cited in Section [4.2](#sec:frozen-output) and its following subsections are frozen at manifest commit `f141a20e a23c5c3f f19cc216 1c0e226e 29ade8a7`. Their full source explanations and byte hashes were reviewed; packet flags are not independent theorem verification. The general apparatus and actualization boundaries remain open. The older strict-upgrade ledger below is historical provenance for a separate source boundary, not a current global completion count or a source of new outcome weights.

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

  Historical 2/9 strict no-knob ledger snapshot; its count is not promoted to current authority.

No imported row changes theorem ownership or promotes a neighboring claim: all local statements retain their stated hypotheses, domains, and limitations.

# References

<a id="ref-Gleason1957"></a>

\[1\] A. M. Gleason, *Measures on the Closed Subspaces of a Hilbert Space*, Journal of Mathematics and Mechanics **6** (1957) 885–893, doi:10.1512/iumj.1957.6.56050.

<a id="ref-CavesEtAl2004"></a>

\[2\] C. M. Caves, C. A. Fuchs, K. Manne, and J. M. Renes, *Gleason-Type Derivations of the Quantum Probability Rule for Generalized Measurements*, Foundations of Physics **34** (2004) 193–209, doi:10.1023/B:FOOP.0000019581.00318.a5, arXiv:quant-ph/0306179.

<a id="ref-Zurek2003"></a>

\[3\] W. H. Zurek, *Decoherence and the Transition from Quantum to Classical—Revisited*, arXiv:quant-ph/0306072.

<a id="ref-FrozenFock"></a>

\[4\] P. Nero, *Canonical q79 Fock output measure and second-moment capture descent*, frozen contextual source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_fock_output_measure/artifact.json>.

<a id="ref-FrozenMinimal"></a>

\[5\] P. Nero, *Minimal q79 recorder action*, frozen contextual source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_minimal_recorder_action/artifact.json>.

<a id="ref-FrozenHessian"></a>

\[6\] P. Nero, *Hessian square-root to minimal recorder source*, frozen contextual source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_hessian_recorder_source/artifact.json>.

<a id="ref-FrozenContinuum"></a>

\[7\] P. Nero, *Continuum Hessian-to-recorder compiler*, frozen contextual source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_continuum_recorder_compiler/artifact.json>.

<a id="ref-FrozenProjectiveRecords"></a>

\[8\] P. Nero, *Projective record descent and long-time limit*, frozen contextual source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_projective_record_descent/artifact.json>.

<a id="ref-FrozenOntology"></a>

\[9\] P. Nero, *q79 operational ontology non-entailment*, frozen source (2026). <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_ontology_nonentailment/artifact.json>.

<a id="ref-LocalityCompanion"></a>

\[10\] P. Nero, *Locality, Coherent Alternatives, and Physical Records: An Interpretive Account of Quantum Experiments in Modal Triplet Theory*, unpublished version 2 (September 2026), subsection *Operational data do not force many actual worlds*.

<a id="ref-QMotion"></a>

\[11\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468>

<a id="ref-QRead"></a>

\[12\] P. Nero, *Measurement as Physical Disturbance, Outcome Completion, and Record Stabilization in Modal Triplet Theory*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.17177404>

<a id="ref-RecordedChecks"></a>

\[13\] P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>
