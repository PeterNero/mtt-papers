---
abstract: |
  This paper is the organizational roadmap for Modal Triplet Theory (MTT). It does not add a new physical derivation. It fixes the types, dependency order, and proof tiers needed to read the corpus without promoting analogies or target-compatible reconstructions into source theorems. A projection, a representative section, an exact upper decoder, autonomous reduced evolution, and effective-state merger solve different mathematical problems. Ordinary noninjectivity does not remove a right inverse; autonomous descent instead requires preservation of projection fibers.

  For physical ten-dimensional realizations we adopt the canonical convention $`\pi:M_{10}\to Y_4`$ with six-dimensional fiber $`X_6`$. The modal triplet is represented by typed vertical bundles, operators, and projectors. It is not three extra coordinate factors. A compact shared circle is line-bundle phase or holonomy data and is not Lorentzian time or a seventh internal coordinate. Circle-Lens-Nil is retained as a useful obstruction taxonomy, not an exhaustive theorem forcing unique gravity, gauge, and quantum responses. We prove the corresponding conditional $`4+6`$ realization statement and state the exact limits of that result.

  The roadmap classifies relations to quantum mechanics, quantum field theory, general relativity, the Standard Model, strings, quantum gravity, and AQFT by what is typed, reconstructed, selected, calibrated, or still open. Failure of one controlled chart means that chart has lost its certified domain; it does not imply that every mathematical or physical description has ceased to exist. Paper-level status is a dated snapshot, while the current A/B ledger and selected source hashes remain authoritative. On the fixed Full Q79 construction the roadmap separates scalar-domain rigidity from normalization and a detectable material history from the physical law that would select it. The 31 December assessment distinguishes derived charge ratios, computed quark angles, identification of a common history and the missing physical choice of that experiment.
bibliography:
- main.bib
current_version: "v18"
date: 31 December 2026
generated_from_main_tex_sha256: 447b5a24d323cd3ffceed1068211eaedb91781a19876cfcfe963634095bb2bdb
paper_id: modal-triplet-theory-admissibility-encodings-and-the-st-0867d9ed
release_state: edition
title: "Modal Triplet Theory: Admissibility, Encodings, and the Structure of Physical Description A Typed and Tiered Corpus Roadmap"
author:
- Peter Nero
---

# Revision note: Version 18

**Supersedes.** Version 17.

**Reason.** A derivation of a representation, recovery of its coefficients and a prediction of their values require different evidence.

**Resolution.** Trace the new Full Q79 results through the particle, history, action and comparison papers and give explicit tests for the stronger claims.

**Retained content.** The fixed member, the existing proof tiers and the measured-profile and strict ledgers keep their separate roles.

**Remaining boundary.** A physical choice of the ordered experiment, independent empirical sources and a common continuum action are still required.

# How to Use This Roadmap

The corpus can be entered through several subjects, but every route should ask the same three questions:

1.  What is the upper object and what information does the reduction retain?

2.  Which mathematical structure has actually been constructed at the realization level?

3.  Which additional source, dynamical, and observational data are required before the construction becomes a physical claim?

The sections below answer these questions in that order. Readers should use the proof tiers as labels on individual claims, not as permanent labels on whole papers: one paper may contain an exact structural theorem, a conditional physical reconstruction, and an open source problem.

## A running reduction example

Let the upper state be $`(x,h)\in\mathbb R^2`$, where $`x`$ is retained and $`h`$ is hidden by
``` math
\Pi(x,h)=x.
```
The map $`s(x)=(x,0)`$ is a representative section: it chooses one upper state for every reduced value. It is not an exact decoder, because it cannot recover an arbitrary hidden coordinate.

Now take
``` math
F(x,h)=(x+h,h).
```
Two states with the same reduced value $`x`$ but different $`h`$ evolve to different reduced values $`x+h`$. Hence no autonomous map $`G(x)`$ can satisfy $`\Pi F=G\Pi`$. The reduced description still exists, and a representative can still be chosen, but its future is not determined by its present reduced state. This elementary example is the model for a recurring corpus distinction: projection, reconstruction, and autonomous evolution solve different problems.

## Three reading routes

<div class="description">

Read the core dictionary and admissibility sections, then Programs A0–A2 and the Fixed Points sequence. This route studies descent, continuation, selection fronts, and fixed-point control without assuming a particular physical realization.

Read the geometric convention, CLN taxonomy, Programs B0–C, the proto-spinor papers, and the q79/Fu–Yau branch. This route asks which bundles, operators, and comparison maps instantiate the structural roles.

Begin with the proof-tier table and the action/source promotion contract, then follow the relevant “MTT to X” papers and reproducibility packets. This route keeps imported target structure, selected source data, calibrated quantities, and held-out predictions separate.

</div>

# Purpose, Authority, and Scope

MTT studies reduced descriptions whose existence, continuation, and physical interpretation are conditional. The corpus contains foundational functional analysis, finite and continuum realizations, reconstructions of established formalisms, numerical packets, and interpretive proposals. These objects do not all have the same logical status.

This paper has four purposes:

1.  define a common typed dictionary;

2.  record the dependency order among structural, realization, and physical claims;

3.  classify the strength of relations to established physical frameworks;

4.  provide a stable reading guide while delegating live status to the curated A/B ledger.

<div class="remark">

*Remark 1* (Authority rule). A paper is evidence for the results it proves, but it is not automatically the current status authority for later work. When a selected successor, corrigendum, or current A/B row exists, its source path and hash control status. Corpus search is evidence discovery, not theorem promotion.

</div>

## Three distinct levels

Throughout the roadmap we distinguish:

1.  **Structural level:** typed spaces, maps, domains, margins, and conditional theorems about reduced description;

2.  **Realization level:** a geometry, bundle, connection, operator, or finite algebra implementing some structural data;

3.  **Physical level:** a selected action or dynamics, state or measure, observable map, uncertainties, and comparison with data.

Success at T1 does not imply T2, and success at T2 does not imply T3.

## What this paper does not claim

This roadmap does not derive spacetime, a probability law, the Born rule, Einstein dynamics, the Standard Model values, a string vacuum, or a nonperturbative quantum theory of gravity. It records which parts of those programs are typed or conditionally reconstructed and which source obligations remain.

# Reduced Description: The Core Dictionary

## Upper and reduced data

Let $`\mathcal X`$ be an upper configuration space, $`\mathcal Y`$ a reduced space, and
``` math
\Pi:\mathcal X\longrightarrow\mathcal Y
```
a declared reduction map. Let $`F:\mathcal X\to\mathcal X`$ be an upper evolution or update.

<div class="definition">

**Definition 2** (Representative section). A representative section is a map $`s:\mathcal Y\to\mathcal X`$ satisfying
``` math
\Pi\circ s=\operatorname{id}_{\mathcal Y}.
```
It chooses one upper representative from each reduced state in its domain.

</div>

<div class="definition">

**Definition 3** (Exact upper decoder). An exact upper decoder is a map $`D:\mathcal Y\to\mathcal X`$ satisfying
``` math
D\circ\Pi=\operatorname{id}_{\mathcal X}
```
on its declared upper domain. Such a decoder can exist only where $`\Pi`$ is injective.

</div>

<div class="definition">

**Definition 4** (Autonomous reduced evolution). An autonomous reduced evolution is a map $`G:\mathcal Y\to\mathcal Y`$ such that
``` math
\Pi\circ F=G\circ\Pi.
```

</div>

<div class="definition">

**Definition 5** (Effective merger). Two upper states merge effectively when $`x_1\ne x_2`$ but
``` math
\Pi(x_1)=\Pi(x_2).
```
This is a statement about reduced distinguishability, not automatically about microscopic destruction or probability.

</div>

These four notions must not be interchanged.

## The exact descent criterion

<div id="thm:descent" class="theorem">

**Theorem 6** (Factor-through criterion). *There exists a map $`G:\Pi(\mathcal X)\to\Pi(\mathcal X)`$ satisfying $`\Pi F=G\Pi`$ if and only if $`F`$ preserves the fibers of $`\Pi`$:
``` math
\Pi(x_1)=\Pi(x_2)
\quad\Longrightarrow\quad
\Pi(Fx_1)=\Pi(Fx_2).
```*

</div>

<div class="proof">

*Proof.* If $`G`$ exists, applying $`\Pi F=G\Pi`$ to $`x_1`$ and $`x_2`$ proves fiber preservation. Conversely, define
``` math
G(\Pi x):=\Pi(Fx).
```
Fiber preservation makes this definition independent of the chosen representative, and the factorization identity follows. ◻

</div>

<div id="prop:rightinverse" class="proposition">

**Proposition 7** (Noninjectivity does not remove a right inverse). *A noninjective surjection may have a representative section.*

</div>

<div class="proof">

*Proof.* The projection $`\Pi:\mathbb R^2\to\mathbb R`$, $`\Pi(x_1,x_2)=x_1`$, is noninjective and has the smooth section $`s(y)=(y,0)`$. Therefore noninjectivity alone cannot prove absence of a right inverse. Regular, global, equivariant, or stable sections require their own hypotheses. ◻

</div>

The corrected A0 program treats failure of descent, merger, failure of exact decoding, and ill-conditioning of representative continuation separately .

The theorem should therefore be read as a test of memory in the reduced state. If hidden distinctions can influence the next reduced value, the reduced state has forgotten information needed for autonomous prediction. One may repair the description by enlarging the reduced state, restricting the domain, introducing a stochastic or history-dependent law with independently supplied measure data, or accepting that the chart is not dynamically closed. The factor-through criterion itself chooses none of these repairs.

## Probability and irreversibility

A many-to-one reduction does not by itself define probabilities. To obtain a reduced Markov kernel or Born-type rule one must supply a measure or state and prove the relevant pushforward. Likewise, effective merger does not by itself select one ontic history, define entropy, or establish a physical arrow of time.

# Admissibility and Controlled Boundaries

## A declared control contract

An admissible chart must name the properties it controls. Typical margins include:

- a spectral gap $`\gamma>0`$;

- boundedness and regularity of a Riesz or coherent projector;

- a descent defect
  ``` math
  \delta_{\rm desc}
  =\sup_{\Pi x_1=\Pi x_2}
  d_{\mathcal Y}\!\left(\Pi Fx_1,\Pi Fx_2\right);
  ```

- conditioning of a representative section;

- invariance and completeness of a fixed-point basin;

- coherent stability or a Lyapunov margin;

- truncation, tail, or approximation error bounds.

<div class="definition">

**Definition 8** (Controlled encoding chart). A controlled encoding chart is a tuple
``` math
\mathfrak C=(U,\Pi,\mathcal O,F,\mathfrak m,\varepsilon)
```
where $`U\subseteq\mathcal X`$ is the declared domain, $`\mathcal O`$ is the observable family, $`\mathfrak m`$ is a list of named control margins, and $`\varepsilon`$ is the associated error budget.

</div>

<div class="definition">

**Definition 9** (Chart boundary). The boundary of a controlled chart is the locus at which at least one declared margin reaches its admissible threshold or its continuation theorem ceases to apply.

</div>

<div id="prop:boundary" class="proposition">

**Proposition 10** (Local loss of control is not universal nonexistence). *Failure of one chart contract proves only that this chart is no longer certified on the failed domain. It does not prove that every other mathematical or physical description is meaningless there.*

</div>

<div class="proof">

*Proof.* The premises concern the objects and margins of one chart. Another chart may use a different projection, domain, observable algebra, or stability theorem. Without a theorem excluding all such alternatives, universal nonexistence does not follow. For example, on the same pair of candidates $`0,1`$, a strict reserve $`1-x`$ fails at $`1`$ while the constant reserve $`1`$ passes there. A global exclusion by this method would require an accepting chart for every globally admissible candidate and evidence of failure in each possible chart. ◻

</div>

## Selection fronts

A selection front is therefore a boundary-layer regime for a declared encoding. It may exhibit large condition numbers, closing gaps, metastability, or loss of robust section continuation. A transition, reset, detector instrument, or post-boundary branch must be supplied separately. Boundary crossing alone does not choose an outcome.

# Canonical Geometric Convention

## Physical ten-dimensional specialization

When a physical ten-dimensional realization is used, the canonical convention is a bundle or locally trivial fibration
``` math
\pi:M_{10}\longrightarrow Y_4
```
with a four-dimensional Lorentzian base $`Y_4`$ and a six-dimensional compact Riemannian fiber $`X_6`$. In a global product specialization,
``` math
M_{10}=Y_4\times X_6.
```
This is a selected realization convention, not a theorem that all MTT models must be ten-dimensional.

## Coordinate, bundle, and operator types

The following are distinct:

- coordinate factors of $`X_6`$;

- vector or principal bundles over $`X_6`$;

- a Hermitian shared line $`L_{\rm shared}`$ and its connection;

- vertical operators on sections of declared bundles;

- spectral projectors and their ranges;

- finite carrier modules and matrix representations.

A line bundle has rank one in each fiber but adds no coordinate dimension. An operator rank profile is not a manifold-dimension count.

## A conditional $`4+6`$ theorem

<div id="prop:fourplussix" class="proposition">

**Proposition 11** (Conditional transverse-curvature realization). *Assume:*

1.  *a four-dimensional base $`Y_4`$;*

2.  *a fiber
    ``` math
    X_6=F_1\times F_2\times F_3
    ```
    with each $`F_i`$ an oriented two-manifold;*

3.  *a line bundle with connection on each $`F_i`$ whose curvature $`\Omega_i`$ is a nonzero area form.*

*Assume the factors are nonempty. Then $`M=Y_4\times X_6`$ is ten-dimensional, and the pulled-back curvature forms $`p_i^\ast\Omega_i`$ are linearly independent.*

</div>

<div class="proof">

*Proof.* Dimensions add:
``` math
\dim M=4+2+2+2=10.
```
Fix a product point. For each $`j`$ choose tangent vectors $`v,w`$ in the $`j`$th surface with $`\Omega_j(v,w)\ne0`$. Extend them by zero in every other factor, including the base. Evaluating a relation $`\sum_i a_i p_i^\ast\Omega_i=0`$ on this pair leaves only $`a_j\Omega_j(v,w)=0`$. Thus $`a_j=0`$ for every $`j`$. The test uses the product splitting. No identification of the three surface tangent spaces is required. ◻

</div>

<div class="remark">

*Remark 12* (Limit of Proposition <a href="#prop:fourplussix" data-reference-type="ref" data-reference="prop:fourplussix">11</a>). The proposition proves a lawful ten-dimensional realization after its four-dimensional base, three transverse surfaces, and three nonzero curvature forms are assumed. It does not prove that MTT uniquely selects those assumptions, that ten dimensions are necessary, or that other realizations are excluded.

</div>

## The shared circle

The shared circle is represented by common $`U(1)`$ phase or holonomy data, typically through a Hermitian line bundle with connection. It is counted once. It is not identified with physical Lorentzian time. A flat connection can have nontrivial global holonomy, so circle response is not synonymous with nonzero curvature.

## Local $`3\times3`$ and global $`1+2+3`$ data

A rank-three comparison field belongs to
``` math
Q\in\Gamma(\operatorname{Hom}(TP,TI)).
```
Its nine components decompose locally into three orientation directions and six symmetric strain directions,
``` math
\operatorname{Mat}(3,\mathbb R)
=\mathfrak{so}(3)\oplus\operatorname{Sym}(3,\mathbb R),
\qquad
6=1+2+3
```
after a flag is selected. This is a representation decomposition, not manifold-dimension multiplication. The selected q79 finite carrier also has a $`1<2<3`$ rank profile, but rank agreement alone does not construct the connection-, operator-, or Hessian-preserving continuum intertwiner .

# Circle-Lens-Nil: Taxonomy, Not Exhaustiveness

## Recurring obstruction profiles

Circle-Lens-Nil (CLN) is retained as a useful vocabulary:

- **Circle:** loop, recurrence, phase, or holonomy consistency;

- **Lens:** quotient, redundancy, overlap, or multiple representatives;

- **Nil:** filtration, termination, nilpotent action, or a finite survivor sector.

Each use must declare its category and object type.

<div class="proposition">

**Proposition 13** (Taxonomy does not force a realization). *A CLN label does not by itself select a connection, gauge group, Hamiltonian, probability law, spacetime action, or quantum theory.*

</div>

<div class="proof">

*Proof.* Record only recurrence, redundant representatives and a finite survivor sector. Translation by one on the cyclic groups of orders two and three returns after two and three steps respectively. Both admit the constant quotient to one point, and both are finite. The records agree although the groups have different cardinalities. Even on a fixed carrier, the record leaves additional data free. For example one can weight two representatives differently or assign different energies without altering any of the three tests. A function of the common record takes only one value. A specific gauge or quantum realization needs its own construction and selection conditions. ◻

</div>

## Corrected B-series interpretation

Program B0 no longer claims that CLN is exhaustive or that exactly three responses are forced. It gives a taxonomy and conditional minimal curvature realizations . Programs B1–B3 then study conditional gravity, gauge, and discrete-survivor realizations under explicit additional hypotheses .

Literal $`S^1\times\mathrm{Lens}_3\times\mathrm{Nil}_3`$ is seven-dimensional and is not the selected six-dimensional q79 compactification. Literal manifold nesting is not inferred from a rank flag. Lens and Nil may instead appear as parallel circle-bundle models, filtration labels, or operator profiles.

# The Corrected Structural Program A0–D1

## A-series: reduced description

- **A0** supplies the typed reduction dictionary, descent theorem, basin-local fixed-point control, and explicit admissibility margins.

- **A1** develops coherent kinematics conditionally from chart persistence and declared overlap data; it does not derive Lorentzian dynamics from projection alone.

- **A2** analyzes conditional computability and finite prediction depth; it does not prove universal undecidability at every boundary.

## B-series: conditional encoding responses

- **B0** gives the non-exhaustive CLN taxonomy.

- **B1** studies loop-transport consistency and a conditional gravity realization.

- **B2** separates gauge redundancy, global sections, and conditional Yang–Mills realization.

- **B3** proves discrete survivor-filter statements and records the additional assumptions needed for quantum reconstruction.

- **B4** distinguishes compatibility, local rigidity, persistence, and global uniqueness. Selected finite Standard Model packets establish a particular compatibility branch, not uniqueness across all realizations .

- **B5** treats saturation relative to a declared contract. Extended carriers, worldsheets, and dualities require explicit additional structures .

## C-series: typed realization

Program C is the realization dictionary. It distinguishes geometry, bundles, connections, operators, projectors, and finite carriers. It proves joint projector and compact-resolvent results under their stated hypotheses and proves that realization nonuniqueness limits prediction until a source law selects one realization .

## D1: interpretive hypothesis

Program D1 now treats E8/E9 dark-sector language as a projection-first hypothesis only. Encoding availability does not determine a stress tensor, equation of state, or acceleration. A covariant source or modified field equation and observational execution remain necessary .

# Proof Tiers for Relations to Established Physics

## Tier definitions

We use the following hierarchy:

<div class="center">

| Level | Meaning |
|:--:|:---|
| L0 | Interpretive analogy, diagnostic reframing, or conjecture. |
| L1 | Typed representation or compatibility map. |
| L2 | Conditional reconstruction after target-compatible structures are assumed. |
| L3 | Controlled calculation, profile replay, or certified result on a selected finite branch. |
| L4 | Selected physical source theorem with dynamics, state, observables, uncertainty, and held-out validation. |

</div>

<div class="remark">

*Remark 14*. The same research program may contain results at several levels. A finite L3 packet does not automatically promote the surrounding continuum theory to L4.

</div>

## Framework status map

The following table records the strongest defensible corpus-level interpretation, not a claim that every paper in a row is equally strong.

<div class="center">

| Framework | Current contribution | Remaining physical obligation |
|:---|:---|:---|
| Quantum mechanics | The selected binary recorder has a stopped output law and a one-anchor operational model. | General apparatus contexts and the actualization of a single outcome are separate questions. |
| QFT and AQFT | The selected framed free Dirac system supplies a local CAR net. | Interactions, quantum BV transport and a controlled nonperturbative limit require additional constructions. |
| General relativity | Typed geometric and source/descent relations can recover Einstein-form dynamics conditionally. | Projection alone does not derive the Einstein action, matter source, or all GR phenomenology. |
| Standard Model | Selected finite representation, gauge-group, anomaly, and profile/parity packets establish substantial compatibility. | Zero-primitive electroweak normalization and held-out no-knob precision equivalence remain open. |
| Strings and flux geometry | q79 and Fu–Yau-type data provide a selected candidate branch and exact finite constraints. | Physical visible-hidden HYM endpoints, continuum naturality, action transfer, and the complete worldsheet contract remain open. |
| Quantum gravity | Several fixed-point, perturbative, Euclidean, BRST, and projection-first constructions are conditional or controlled. | UV-complete, positive, causal, nonperturbative physical dynamics are not established by the roadmap. |
| Dark sector | Availability profiles and their non-identifiability are typed. | A selected covariant source, cosmological solutions, perturbations, nonlinear tests, and likelihood remain open. |

</div>

## Why “MTT to X” is not one claim

A paper titled “MTT to X” may do one or more of the following:

- embed the notation of $`X`$ into an MTT carrier;

- show compatibility with an $`X`$-like constraint;

- reconstruct $`X`$ after importing its action or state space;

- calculate a selected finite profile;

- derive a source law and predict held-out observables.

Only the last item is a full physical derivation. Titles do not determine tiers; hypotheses and exit certificates do.

# Overlaps and Shadow Bridges

## A lawful overlap

An overlap between encodings $`\mathfrak C_1`$ and $`\mathfrak C_2`$ requires:

1.  a common source domain or an explicit comparison span;

2.  typed maps into both encodings;

3.  a commuting relation on the declared domain;

4.  preservation of the relevant dynamics or constraints;

5.  an observable comparison and an error budget.

For example, if $`J_i:\mathcal U\to\mathcal E_i`$ and the encoded evolutions are $`F_i`$, a dynamics-preserving overlap requires a source evolution $`F_{\mathcal
U}`$ such that
``` math
J_iF_{\mathcal U}=F_iJ_i
```
exactly or within a declared controlled error. Similar words in two papers do not supply this diagram.

## Duality and equivalence

A duality requires an invertible comparison on its declared physical quotient and preservation of dynamics and observables. A common rank count, shared circle, matching spectrum fragment, or common low-energy limit is weaker.

## Shadow-bridge status

A shadow bridge can be useful at L1 or L2 when it identifies a common constraint or diagnostic. It must be labeled accordingly. It becomes a physical equivalence only after its source, dynamics, state, observables, and inverse properties are proved.

# Fixed Points, Actions, and Physical Promotion

## Fixed points

The corrected fixed-point sequence distinguishes:

- a fixed point of an auxiliary stabilization map;

- a fixed point of a time-$`\tau`$ map;

- a stationary solution of a physical evolution;

- an attracting state under a Lyapunov or contractive law.

These are not equivalent without explicit hypotheses. Banach arguments require complete invariant basins; Schauder and Darbo give existence under different compactness or condensing conditions; uniqueness needs coercivity, strong monotonicity, or another declared mechanism.

## Action and source promotion

To promote a geometric or operator realization physically, supply:

1.  a selected action, Hamiltonian, generator, or covariant field equation;

2.  the state space, measure, or positive functional;

3.  gauge constraints and anomaly conditions;

4.  the observable map;

5.  parameter and normalization provenance;

6.  well-posedness and stability;

7.  approximation and numerical error certificates;

8.  comparison data separated into construction, calibration, and held-out sets.

<div class="proposition">

**Proposition 15** (Realization compatibility is not prediction). *If two inequivalent realizations satisfy the same stated premises but give different values for an observable, those premises do not predict that observable.*

</div>

<div class="proof">

*Proof.* Prediction requires the same value in every model of the premises, or a selector that removes the alternatives. Two admissible countermodels with different values disprove that implication. ◻

</div>

# What has been established on the selected branch?

## How to read the December 2026 results

Consider an observer given a binary record, a mass table and a bundle on a surface. Which of these can be computed without supplying the observed answer? The distinction depends on the inputs to each map. The following examples use the original Full Q79 branch, $`q=79`$, orientation F and $`m=1`$. They distinguish the December baseline from the additional results through 24 December 2026. The smaller comparison model is not used.

#### Choice of representative and quantum dynamics.

The canonical realization is fixed before the target observations at the adopted selection standard. On the chosen framed Lorentzian representative, the coframe and the equivalence of the allowed teleparallel representatives are settled. The positive internal metric alone does not choose Lorentzian signature or Newton’s constant.

The quantum-mechanics paper derives the stopped output law on the canonical binary apparatus from its normal state on the commuting Fock output. With one metrological clock anchor it supplies states, observables and reduced dynamics on the stated domain. The local field-theory construction supplies the free Dirac CAR net. These results answer concrete existence questions. They do not give a law for every instrument, an objective choice of outcome, or an interacting theory at fixed coupling.

#### Internal transport.

For the signed permutation action on the framed branch complement, *The Proto-Spinor* excludes a strict Spin lift. The obstruction is canceled in $`\operatorname{Spin}^c(3)`$ by the prescribed determinant line. This answers a question about every loop in that complement. It does not answer the period question on the spectral surface. The flux paper records 392 typed attachments and a certified connector carrying 164 relative coordinates and 248 local integrals. The number 392 counts source units, not completed paths. A separate marked test in the flux audit now gives a conditional obstruction at unbounded height. Under the period orbit and arithmetic comparison hypotheses on that member, a nonzero integer annihilating the signed class of a primitive handle must be divisible by four. Thus the unit is excluded there; the order is not known. Three of five special degree-four constructions face an additional conditional exclusion. These are not all possible constructions.

## What the numbers test

#### Profile equivalence and mass matching.

The embedded renormalized Standard Model passes all twelve obligations at the declared measured-profile standard with one shared electroweak primitive. The effective particle ledger counts thirteen non-neutrino coordinates and six neutral coordinates, $`13+6=19`$, excluding strong $`\theta`$. The first group contains nine charged magnitudes, one CKM phase, a gauge anchor, an electroweak scale and the shared primitive. The second counts three angles, a phase, a shape and a scale. This is not a parameter count for all MTT. The fifteen measured coordinates used by the precision calculation are an input list for that calculation, not fifteen further independent parameters.

The mass example shows the difference. Execution I, version 5, uses the same matching scale in both directions. The results below are in GeV; a value in the input column is not predicted.

<div class="center">

| Supplied data | Computed masses |
|:---|:---|
| Fifteen inputs including the Higgs mass | $`M_W=80.35064`$ |
| Fourteen other inputs and $`\lambda=0.12604`$ | $`M_H=125.07806`$, $`M_W=80.35070`$ |

</div>

The inverse calculation uses the direct quartic rather than the measured Higgs mass. It is conditional on the electroweak construction and external matching. The prefactor was identified after comparison with data. A blind test requires unused observations and a fixed rule.

#### Independent checks of the calculation.

The calculation roadmap, version 5, groups ten completed replays. For example, the finite family and Higgs operators share a log pseudodeterminant but not a heat trace: moving two eigenvalues from zero to one changes the full trace by $`2(e^{-t}-1)`$. A second example is the mirror search. All 58 reported exclusions were reproduced; this leaves twelve of the seventy strata outside that exclusion, not twelve demonstrated solutions.

#### Worldsheet normalization.

The perturbative coherent-sector paper uses $`\eta^{10}`$, not $`\eta^{18}`$, for the left denominator of the raw $`(10,2)`$ momentum sum. This correction does not change the separate rank-sixteen determinant. The four neutral spectators and the signed anomaly contribution each enter once. The existing five completed worldsheet requirements out of twelve and the partial W8 and W9 checks do not construct the interacting conformal theory or its full spin sum and sewing.

## What can a shared geometry remember?

The following results address a narrower question than emergence of spacetime. Suppose two interactions have the calibrated single-step readings of the original Full Q79 construction. What else can be decided before the physical equations of motion are known?

#### What the three sheets actually select.

The original spectral points live on an elliptic curve. Replacing them by three distinct scalar addresses would be an extra operation. Even with a common affine change of coordinates from chart to chart, one complex coordinate cannot separate them over the entire unbranched base. Two suffice. In *Full Q79*, evaluation of the trace-free functions realizes precisely this plane. Requiring a holomorphic embedding of the whole finite scheme in the shared trace plane selects the extension of the shared line of class $`27H`$. Requiring the fixed multiplication as well fixes the last scalar after centering. The hypotheses are different: seeing the three distinct points alone is not seeing a multiple point with its algebra.

The answer concerns information about the cover. The same plane does not by itself identify a particle detector or trivialize the marked twist. Nor is the paired internal spin lift a lift of each individual triple. These distinctions explain how a constructive global result about one part of Full Q79 can coexist with an obstruction for another.

#### One plane or all the excited directions?

In the isometric, Weyl-covariant comparison of *The Proto-Spinor*, the mixed Green entry $`1/27`$ fixes a common diagonal plane. Two separately multiplicative embeddings can still share only that plane in the traceless part. Requiring the weak bracket on the first excited column instead tests all four real planes. Together with the mixed entry it gives the original closed-word norm $`5/6`$, not the diagonal-only value $`2/3`$. A gauge variation forces the bracket on the image it actually tests. The outstanding physical question is whether the varied image contains that excitation before projection, with no omitted terms. Merely representing the centre correctly is not sufficient.

#### An equation for the displaced state.

In *Closure Geometry*, reusing one nonzero charged operation in the same positive Hermitian embedding supplies the missing normal reaction. In the stated quadratic comparison and above the repair threshold $`\kappa>a/4`$ there is one positive constrained minimum, proved on all nine Hermitian coordinates. This does not make the fixed centre stationary or rescue the separate equal-length quartic. In *Full Q79*, a moving grade-preserving restriction cannot cancel the total odd leakage by motion within the grade. Eliminating modes can still produce a frequency-dependent operator. A literal restriction and such an effective action make different claims.

#### A completed record need not end the evolution.

The measurement paper exhibits an apparatus register whose completed label persists while the active geometry continues to respond. If every tested future survival probability in its six-dimensional example must be preserved, the new recorder gets no information on that sector. The projection paper explains the more limited requirement: histories need only be distinguished when some allowed continuation can tell them apart.

#### What a measurement could settle.

The Standard Model paper calculates a nonzero ordinary ordered response of family ranks $`3,2,3,3`$ but no extra term after complete intermediate subtraction in the minimal tree product. The finite upper model admits a different test. One two-line variation can vanish where a one-line variation does not. For the specified normal motion the two cannot both vanish after a common positive average. The positive profile inversion in *Full Q79* instead tests motion within the real matching condition. It uses exact comparisons, not observations of particle masses. The transfer paper gives a three-time control after switch-off. These are possible discriminating experiments given their preparation and observation maps, not new empirical inputs.

#### What even a unique minimum leaves undecided.

The recursive closure paper gives histories with identical cost and loss information but different winding after the same optimal next form. Calibrated complex early and late maps can distinguish their transfer. The cost does not select a physical order, clock or intermediate propagation. The conditional curvature coefficient also depends on the measure. None of these results identifies a gravitational source, a dark component, or a persistent cosmological energy density.

#### Two measurements after one preparation.

*Entanglement, Locality, and Measurement* now gives a conditional construction rather than just a compatibility argument. One product input, one common matrix and two local successes before the settings suffice for a CHSH and a three-setting Leggett violation. The sheet is left unread. In the short-time family model the sharp success powers are twelve for a fixed CHSH excess and sixteen for the specified Leggett test. The tests need not use the same filter to attain their separate best powers. *Quantum Mechanics* quantifies the accuracy needed to transfer those rare outcomes. The realization of the coherent joint action and the analyzers is still missing. This is not a prediction of a Bell experiment on photons or an extension of the selected binary probability theorem.

#### A static reading and a dynamical source.

*Projection-First Dark-Sector Diagnostics* separates pressureless excess on a fixed-reading orbit from a distinct negative-pressure branch. Positive phase flux destabilizes the latter in the uncorrected comparison. A local comparison against one retained specific charge passes the linear test on an open range. It also admits finite redistributions of lower energy. Thus a comparison which leaves a homogeneous background unchanged can still matter to its perturbations. The physically selected action and its metric response, not the shape of the homogeneous orbit, would decide whether either effect gravitates.

## What would change the physical conclusion?

- Check the marked hypotheses and identify the exact boundary induced by the proposed global object. Where the unit obstruction applies, producing a multiple does not solve the unit problem. Otherwise the integral comparison and differential trivialization remain necessary. Compatible visible and hidden Hull–Strominger data and an intertwiner to the continuum operators require one common realization.

- Derive the action, its normalization and its descent on the selected fields. Reproducing the finite spectra does not determine an absolute gauge scale, a stress response or a dark matter source.

- Test the strict electroweak and flavor claims without the shared input or calibrated magnitudes. Keep the neutral and strong-CP assumptions explicit.

- Supply the physical measure and readouts for the proposed unification of measurement, radiation and cosmology. For the spin-foam comparison, specify the reference dynamics, measure and limiting estimates. Both comparisons remain conditional.

#### Finding the proofs.

The reviewed inventory contains 142 catalog papers. In 125 papers the proof map identifies 744 formal statements. For 742 it matches a central argument under stated assumptions; for the two applications just described it provides related tests. The other seventeen papers have separate prose references. These counts describe the review, not the fraction of physics explained. The six Fixed Points papers retain their one-way dependency order. For the exact editions and the scope of each link see the 20 December manuscript review and the accompanying Lean tables `papers.tsv` and `statements.tsv` in `corpus/alignment`.

These are historical proof-map counts, not a census of the current public collection. The 22 December crosswalk has 145 published records. Relative to the 21 December editorial list of 145, it excludes the grouped reference index kept for archival use and includes the separate Lean companion, then a preliminary preprint. The later local supplements *WeakReturn* and *NeutralMotion* concern specified finite probes. In particular, the formal signed variation at intermediate parameter one and the exact polynomial check at all positive parameters are different results. Neither a shared number of records nor a proof link to a conditional statement certifies all assumptions of a physical model.

In the private comparison, 22 supplementary receipts enumerate 696 module entries and 9,403 declaration records separately from the historical combined import. They are not added to it. In particular, verification of recorded inputs is distinct from a new compilation from clean dependencies. The technical companion states which of these checks has been performed.

# What changes when the geometry is allowed to respond?

The comparisons through 29 December 2026 continue to use Full Q79, $`q=79`$, orientation F, $`m=1`$. Their common question is whether two constructions that agree on a reference state must agree on what happens next. In general they need not. The advance is that several alternatives can now be separated without changing the construction or fitting a new coefficient.

## Standard Model: a field domain is not a kinetic scale

The common weak orbit already gives a real four-dimensional image. Two additional tests specify when that image matters. Forbidding a species-changing return throughout a common additive field domain tests two independent weak directions . Separately, in the unweighted trace action with the specified family data at $`M_Z`$, a stable broken minimum with effective spectral count below 16 rules out every larger invariant real linear domain of the tested type . The common seed gives about $`12.0166`$, whereas a larger domain would require at least $`16.2395`$. Neither argument permits one simply to vary all fields independently and then impose alignment on a proposed vacuum.

A different comparison asks whether the heat term fixing the gauge normalization also fixes the scalar coefficients. The specified 96-state family insertion and the separable 864-state extension fail at the calibrated SMDR point . With the colour and quartic rows fixed in the latter test, a repair confined to the kinetic row would have to supply at least $`22.461976`$ percent of its final coefficient. This is a lower bound on an attempted repair, not a fitted correction or a prediction of the Higgs mass. The quoted mass reconstruction and its inputs above are unchanged. The twelve adopted checks still pass at their declared tier. The stricter numerical programme retains two closed requirements out of nine.

## Quantum mechanics: what survives an encounter?

A distinction invisible at one instant can become visible after another interaction. In a charged comparison 51 of 72 real joint differences are invisible to the two separate state descriptions together. In a separate damped test, an ordinary restart misses a return by a bounded amount . These examples do not violate quantum mechanics. They test which reduced state is sufficient when the same geometry is reused.

The more demanding test removes the first particle and introduces a fresh one. In the mobile short-product realization of , varying the signed interaction used in propagation produces a force. A later ordinary count cannot stay unchanged for every allowed control. There is no separate recorder coupling in this argument. Yet a smooth local comparison can preserve the marked particle matrices and the canonical charge while decoupling matter from that motion. Particle identity alone therefore does not select the active comparison. The earlier record can remain protected while the geometry continues to change. These statements require specified preparations and observations; they do not supply a law for all measurement outcomes or an interacting continuum theory.

## Gravity and the dark sector: response is not stress

The curvature coefficient in the recursive comparison is conditional on a physical metric coupling and measure. The matched sheet example gives a concrete reason to test the source map: the restricted strain differential can lose rank at a point with all three edges present. Independently, a rotating profile can change a mixed reading with an individual magnitude held steady. Confinement by a maintained source is not free stability. In one constrained homogeneous test a negative pressure and a positive compression response coexist, but redistribution at the same totals lowers the energy . Neither a stored response nor this pressure test determines the stress seen by clocks, freely falling matter or light.

## The common physical question

A proposed unification must carry more than the same labels through several calculations. For example, the next test of the material response must specify the allowed variations, derive the connection and the current by varying one action, transport the interaction through the actual intermediate states and compare the resulting count with an independent observation. The same action must fix the kinetic metric before a scalar coefficient or a gravitational constant can be counted as predicted . The global period condition, common gauge realization, continuum operator bounds, interacting quantum fields and worldsheet consistency remain distinct requirements. A finite response does not discharge any of them by implication.

For the proof record see . The earlier 29 groups of additional checks cover individual mathematical implications; they are not an enlarged combined import and do not turn the experimental hypotheses into measured facts. In reading the corpus, the strongest new distinction is between a structure capable of supporting a response and a physical law requiring that response.

# Which particle properties follow, and in which direction?

As of 31 December 2026, the latest results on the fixed Full Q79 member link several papers by one question: what can be recovered from a physical description once we specify what is allowed to vary and what can be observed? The following order of reading separates the new results from the earlier December comparisons.

## From incidence to numbers

Start with the Standard Model paper . The completed endpoint action and the selected weak and colour representations restrict the independent phases. For the left-handed rows $`Q,u^c,d^c,L,e^c,N^c`$ the resulting $`6Y`$ are $`(1,-4,2,-3,6,0)`$, in the stated sign convention. The faithful quotient and the chiral anomaly test depend on these data, not on the values of the charged masses. With three copies there are 48 left-handed components, 96 slots with conjugates. The operator rank 92 additionally uses the charged ranks and the specified neutral rank two. These statements have different premises even though they describe one finite operator. Neither the number of copies nor the nine charged magnitudes can be read off from anomaly cancellation.

Now remove the three measured quark mixing angles from the solver. With the chosen corrections, singular values and family basis, the first sine is determined by a contraction. The three sines agree with the archived comparison to within $`0.000236`$ of their separate error scales for both phases tested. This is a forward calculation under a selected rule. It has a useful negative control: the bare phase $`2\pi\,79/448`$ is about $`63.48^\circ`$, below the lower edge of the archived rectangle in either of the two conversions tested. The leading and exact central comparisons are about $`65.70^\circ`$ and $`65.73^\circ`$, respectively. A joint experimental confidence statement does not follow from a rectangle. Nor does the rule select the charged masses. The input accounting and tests are given in .

## From observations back to a geometry

Read the two experiments in Full Q79  separately. In the first, the state of a persistent particle is not read directly. A sequence of fresh particles passes through. Only a final spatial question is asked, and the probabilities are compared across preparations and schedules. The two charge blocks describe exactly the information about the past needed for these futures on the tested interval. For one quark colour and for the lepton experiment the probability ranks are, respectively, $`5832`$ and $`4941`$. Fixing the trace gives continuous state dimensions $`5831`$ and $`4940`$, not that many particle species. An unread encounter is not generally the same as an omitted one .

There is also a local inverse result. Permit the two interactions to use initially independent paths for the first link and allow unknown constant family matrices of the specified ranks. Keep the ordered multiplication, active sizes and charge order, contact form, common timing convention, form of the free evolution and available tests. Agreement on the whole probability table near the regular marked experiment then requires a single first link history up to a constant change of axes, for each tested doublet. This is stronger than matching one frame at one time. It is weaker than selecting the physical experiment. The identification of left family products up to the stated freedoms uses the observations as inputs. It cannot be used a second time to claim that their numerical values were predicted.

The second experiment needs fewer controls. For two different gaps compare the fractional changes of two short-contact coefficients. The limiting quotient is $`-16/5`$ for one writer and $`-6/5`$ for the other. The unknown common scale cancels. The signal being divided is itself small, of fourth order in the short preparation parameter. An independent assignment of both preparations, access to the spatial readout and a resolution estimate must precede any empirical claim.

## What would distinguish the physical theory?

The original issue of admissibility returns at the last step. The action must determine which variations can occur before a record is read. Gauge covariance and a reciprocal vector current alone admit a local comparison with no shape response . Even a finite repair can give different attenuation laws according to the kinetic metric carried with it . The response and omitted equations of test proposed choices. To promote the finite inverse result one must derive the physical contact, the intervening propagation, the moving projection and its induced terms, and the allowed readout in a common realization. If that realization admits fewer tests, its own state and separation bounds must be established.

For verification, the new inventory in  covers 282 individually checked files and 1,500 distinct named checks in four groups, separate from the earlier inventories. It explains, for example, why checking the arithmetic of block sizes is not checking reachability. The calculation supplement supplies explicit matrix and interval tests. Neither record substitutes for a physical preparation.

The measured-profile Standard Model comparison remains twelve of twelve; the stricter numerical ledger has two closed, six partial and one blocked requirement. The selected quantum apparatus and the free field results do not give an interacting theory. The gravitational coefficient still needs an independently selected physical coupling and measure. In particular these results do not settle the signed global period, construct a common physical gauge background or establish an empirical advantage over another theory. A discriminating test would fix a common input budget and measurement procedure first and compare unused observations with errors under the competing descriptions.

# How to Read and Extend the Corpus

## Paper audit checklist

For every theorem or numerical claim, record:

1.  the selected source path, version, and hash;

2.  the exact premises and imported target structures;

3.  domains and codomains of every map;

4.  operator domains and commutation assumptions;

5.  the proof tier L0–L4;

6.  parameter provenance and units;

7.  verifier and artifact paths;

8.  open blockers and exit certificates;

9.  whether data are construction inputs, calibration, replay, or held out.

## Extension rule

New work should change a declared frontier truth value, discharge an exit certificate, prove a new conditional theorem, construct a missing typed map, or provide an independently verified calculation. Renaming an existing open packet, repeating a compatibility result, or replacing an old benchmark with another fitted replay is not frontier progress.

## Why the static paper index was removed

Version 11 contained a long paper-by-paper table with statuses such as “closed” and “mostly closed.” That table became stale as successor papers, corrigenda, and calculations changed. Version 12 replaces it with:

- stable conceptual classes in this paper;

- per-paper revision audits in the canonical paper repository;

- current A/B rows and source health in the research kernel;

- result references to the curated reproducibility repository where applicable.

This separates exposition from live authority.

# Historical note on version 12

Version 12 made the following substantive corrections:

1.  ordinary noninjectivity no longer implies absence of a right inverse;

2.  descent, representative sections, exact decoding, merger, and stable continuation are typed separately;

3.  chart failure is expressed through named margins and means loss of control for that chart, not universal termination of description;

4.  the canonical physical convention is $`\pi:M_{10}\to Y_4`$ with six-dimensional fiber $`X_6`$;

5.  vertical triplet operators, line bundles, and coordinate factors are not conflated;

6.  the shared circle is phase/holonomy data, not time or an extra coordinate;

7.  CLN is a non-exhaustive taxonomy and does not force unique physical responses;

8.  the ten-dimensional statement is replaced by the conditional transverse-curvature Proposition <a href="#prop:fourplussix" data-reference-type="ref" data-reference="prop:fourplussix">11</a>;

9.  QM, QFT, GR, SM, strings, QG, AQFT, and dark-sector relations are classified by proof tier and remaining source obligations;

10. the stale static closure index is replaced by a stable reading guide and live-ledger authority rule.

# Conclusion

The coherent core of MTT is best understood as a typed research program about conditional reduced description. Its strongest general result is not that every familiar theory follows automatically, but that projection, descent, recovery, coherent continuation, and physical selection can be separated and tested with explicit contracts.

The canonical physical realization uses a four-dimensional Lorentzian base and a six-dimensional internal fiber when that specialization is chosen. Circle-Lens-Nil organizes recurring structures but neither exhausts all obstructions nor selects gravity, gauge theory, or quantum mechanics by name. Framework reconstructions are valuable at their proved tier; they become full physical derivations only when the selected source, dynamics, state, observables, uncertainty, and held-out tests are supplied.

This roadmap therefore offers a firmer unity than the old closure language: every paper can be located by its types, dependencies, proof tier, and exit certificate. That structure preserves genuine achievements while keeping the remaining frontier visible.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

This roadmap does not supply a separate numerical fit. The earlier curated results are identified by their source papers, including . The new probability and particle comparisons are documented in . Their formal scope is described in .
<!-- END MTT MANAGED COMPUTATIONAL EVIDENCE -->
