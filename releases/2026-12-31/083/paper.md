---
abstract: |
  This paper asks what Modal Triplet Theory (MTT) presently establishes about nonrelativistic quantum mechanics. We separate four questions that are often conflated: whether MTT can encode a quantum model, whether a coherent sector reconstructs its Hilbert-space dynamics, whether one selected MTT source emits the required operators and instruments, and whether the probability law is derived for every apparatus. A complete quantum-mechanical record is defined, including the complex Hilbert space, state cone, operator algebra, self-adjoint Hamiltonian and domain, unitary evolution, clock convention, composition rule, effects, instruments, and source certificates. The main theorem is conditional: if one selected upper MTT state emits this record and the evaluation diagram commutes, then MTT reconstructs the corresponding quantum theory on the declared domain. Projection alone does not create a complex structure, noncommutative observable algebra, self-adjoint Hamiltonian, tensor product, or probability law. We give sufficient closed-form and reducing-subspace conditions for an exact coherent-sector Hamiltonian, and we show why reproducing an arbitrarily supplied Schrodinger potential is an expressiveness result rather than a prediction. Time is treated as an evolution or clock parameter; the valid Mandelstam–Tamm relation replaces the former unsupported universal self-adjoint time operator. Gleason- and Busch-type theorems characterize probability assignments after Hilbert/effect structure and additivity are assumed; they do not source those assignments. A stronger positive result is available on one selected domain: the canonical $`q=79`$ finite-symbol Cauchy quantum model fixes its reduced semigroup and minimal dilation, and its binary one-anchor recorder gives an exact stopped output measure and second-moment Born descent on its commuting Fock output algebra, with no fitted probability or additional classical noise. General apparatus contexts, finite-bandwidth and non-Markov control, pre-quantum probability semantics, and objective single-history selection remain open. The result is therefore a rigorous coherent-sector reconstruction with one exact selected operational model, not a complete first-principles derivation of all quantum mechanics. Contextual imports explain the exact projector and strain compilers, conditional physical-Hessian interface, free local field net, and formal quantum master equation without promoting them to a selected interacting continuum theory. A finite repeated-use test separates the law on a larger space from the law obtained by restarting an ordinary particle operation. For a signed pair, reproducing the ordinary return for all launch and read times through a fixed positive quantum channel forces recovery on the reachable space under the stated hypotheses.
bibliography:
- main.bib
- frozen-qm.bib
- consumer-qm.bib
current_version: "v9"
date: 31 December 2026
generated_from_main_tex_sha256: 136a0bcdeb470da759fda5a0a3818236e38ef0ff00a652291086fb37fffdcf91
paper_id: modal-triplet-theory-from-mtt-to-quantum-mechanics
release_state: edition
title: "Modal Triplet Theory and Nonrelativistic Quantum Mechanics: A Coherent-Sector Reconstruction and the Born-Source Boundary"
author:
- Peter Nero
---

#  Modal Triplet Theory and Nonrelativistic Quantum Mechanics: A Coherent-Sector Reconstruction and the Born-Source Boundary

Peter Nero. 31 December 2026

## Abstract

This paper asks what Modal Triplet Theory (MTT) presently establishes about nonrelativistic quantum mechanics. We separate four questions that are often conflated: whether MTT can encode a quantum model, whether a coherent sector reconstructs its Hilbert-space dynamics, whether one selected MTT source emits the required operators and instruments, and whether the probability law is derived for every apparatus. A complete quantum-mechanical record is defined, including the complex Hilbert space, state cone, operator algebra, self-adjoint Hamiltonian and domain, unitary evolution, clock convention, composition rule, effects, instruments, and source certificates. The main theorem is conditional: if one selected upper MTT state emits this record and the evaluation diagram commutes, then MTT reconstructs the corresponding quantum theory on the declared domain. Projection alone does not create a complex structure, noncommutative observable algebra, self-adjoint Hamiltonian, tensor product, or probability law. We give sufficient closed-form and reducing-subspace conditions for an exact coherent-sector Hamiltonian, and we show why reproducing an arbitrarily supplied Schrodinger potential is an expressiveness result rather than a prediction. Time is treated as an evolution or clock parameter; the valid Mandelstam–Tamm relation replaces the former unsupported universal self-adjoint time operator. Gleason- and Busch-type theorems characterize probability assignments after Hilbert/effect structure and additivity are assumed; they do not source those assignments. A stronger positive result is available on one selected domain: the canonical $`q=79`$ finite-symbol Cauchy quantum model fixes its reduced semigroup and minimal dilation, and its binary one-anchor recorder gives an exact stopped output measure and second-moment Born descent on its commuting Fock output algebra, with no fitted probability or additional classical noise. General apparatus contexts, finite-bandwidth and non-Markov control, pre-quantum probability semantics, and objective single-history selection remain open. The result is therefore a rigorous coherent-sector reconstruction with one exact selected operational model, not a complete first-principles derivation of all quantum mechanics. Contextual imports explain the exact projector and strain compilers, conditional physical-Hessian interface, free local field net, and formal quantum master equation without promoting them to a selected interacting continuum theory. A finite repeated-use test separates the law on a larger space from the law obtained by restarting an ordinary particle operation. For a signed pair, reproducing the ordinary return for all launch and read times through a fixed positive quantum channel forces recovery on the reachable space under the stated hypotheses.

# Revision note: Version 9

**Supersedes.** Version 8.

**Reason.** A return at one delay does not test the information discarded by the intervening channel.

**Resolution.** Use positivity at coincident endpoints and two finite family commutators to test exact recovery.

**Retained content.** The quantum channel and probability assumptions are explicit, not derived from projection.

**Remaining boundary.** This is a fixed finite signed pair with a calibrated law and no bypass, not a reconstruction of quantum mechanics from geometry alone.

<a id="sec:question"></a>

# The question in its correct order

Nonrelativistic quantum mechanics is not one equation. It is a coordinated mathematical structure. A state belongs to a complex Hilbert space or a density-operator cone; observables are represented by a generally noncommutative operator algebra; dynamics is generated by a self-adjoint Hamiltonian; composition uses a tensor product; and experiments are described by effects or instruments. These pieces constrain one another, but no one of them is identical to the others \[[1](#ref-ReedSimon1972),[2](#ref-Kato1995),[3](#ref-DaviesLewis1970)\].

MTT begins with an upper state, admissibility conditions, reduction maps, and coherent or fixed sectors \[[4](#ref-MTTFoundation2026)\]. It is therefore natural to ask whether a coherent sector can carry quantum mechanics. Four logically distinct questions must be kept apart:

1.  *Encoding.* Can a chosen quantum model be represented inside an MTT carrier?

2.  *Reconstruction.* If the required lower data are present, does MTT evaluation reproduce the same states, dynamics, and experiments?

3.  *Selection.* Does one selected MTT source emit those lower data without inserting the target theory by hand?

4.  *Universality.* Does the same source construction cover every allowed preparation, apparatus context, and limiting regime?

An exact answer to the first question can coexist with an open answer to the third. This is what happens when an arbitrary potential $`V`$ is placed upstairs and then recovered downstairs: the construction proves expressive capacity, not why nature selected $`V`$. Conversely, a selected result on one detector context is genuine source progress even when the universal apparatus theorem remains open.

The paper’s positive claims occupy two levels. The general theory is a conditional reconstruction. The selected $`q=79`$ finite-symbol Cauchy model also supplies a complete operational model on its declared domain, including its reduced dynamics, minimal dilation, and binary probability and capture result. The conditional formulation is not a reopening of this established model. Sections [13](#sec:geometry-interface) and [14](#sec:field-interface) explain which further source and field constructions extend that domain and which remain conditional.

<a id="sec:record"></a>

# The complete quantum record

It is useful to say explicitly what must be supplied before a lower quantum theory exists. This prevents a projector, a spectrum, or a formal Schrodinger equation from silently standing in for the entire theory.

<div id="def:record" class="definition">

**Definition 1** (Nonrelativistic quantum record). A nonrelativistic quantum record is a tuple
``` math
\mathcal R_{\mathrm{QM}}
=
\bigl(
\mathcal H,\mathcal S,\mathcal A,\mathcal D,H,\hbar,U,\mathcal T,\mathcal E,\mathcal I,\boxtimes,\mathcal L,\mathcal X
\bigr)
```
with the following typed rows.

1.  $`\mathcal H`$ is a complex separable Hilbert space.

2.  $`\mathcal S`$ is a declared state space, for example the positive trace-class operators $`\rho`$ with $`\operatorname{Tr}\rho=1`$.

3.  $`\mathcal A`$ is a unital $`C^*`$- or von Neumann observable algebra represented on $`\mathcal H`$; unbounded observables are supplied with domains and affiliation data.

4.  $`\mathcal D\subset\mathcal H`$ is the dense form or operator domain needed below, and $`H`$ is a self-adjoint Hamiltonian, normally bounded below.

5.  $`\hbar>0`$ is the action normalization and $`U(t)=\exp(-itH/\hbar)`$ is the strongly continuous unitary evolution.

6.  $`\mathcal T`$ declares how time is used: as an external evolution parameter, as readings of a physical clock, or through a specified covariant clock POVM.

7.  $`\mathcal E`$ contains the effects or POVMs used by the allowed experiments, while $`\mathcal I`$ contains their completely positive instruments and record spaces.

8.  $`\boxtimes`$ is the composition rule, ordinarily $`\mathcal H_{AB}=\mathcal H_A\otimes\mathcal H_B`$, together with the corresponding local algebras.

9.  $`\mathcal L`$ records locality, symmetry, superselection, and boundary conditions appropriate to the model.

10. $`\mathcal X`$ contains source and error certificates: which rows are selected by MTT, which are imported lower data, the domain on which the comparison is exact, and any residual or approximation bound.

</div>

The record is deliberately larger than $`(\mathcal H,H)`$. A Hamiltonian does not specify which instruments exist. A POVM does not specify the post-record state change. A real inner-product space does not yet specify multiplication by $`i`$. A tensor-product notation does not prove that the MTT source map respects subsystem locality.

Let $`\mathcal U_{\mathrm{adm}}`$ be the declared upper MTT domain. A partial source map
``` math
\mathcal S_{\mathrm{QM}}\colon
\mathcal U_{\mathrm{adm}}\dashrightarrow
\{\text{quantum records}\}
```
is allowed to be undefined when one or more rows cannot be emitted. This is preferable to filling a missing row with the desired lower object and calling the result a derivation.

<a id="sec:reconstruction"></a>

# Conditional coherent-sector reconstruction

Suppose an upper MTT state $`z`$ has a coherent sector $`\mathcal H_{\mathrm{coh}}(z)`$, and let
``` math
\mathcal P_z\colon\mathcal H_{\mathrm{up}}(z)\longrightarrow
\mathcal H_{\mathrm{coh}}(z)
```
be its orthogonal coherent projector. The notation alone says only that $`\mathcal P_z^2=\mathcal P_z=\mathcal P_z^*`$. It does not say that the coherent range is complex, invariant under an upper Hamiltonian, closed under a chosen observable algebra, or equipped with a probability interpretation.

Let $`\operatorname{Eval}_{\mathrm{MTT}}(z,C)`$ denote the MTT prediction for an allowed preparation-and-apparatus context $`C`$. Let $`\operatorname{Eval}_{\mathrm{QM}}(\mathcal R,C)`$ denote the standard quantum evaluation of the record in Definition [2.1](#def:record).

<div id="thm:conditional" class="theorem">

**Theorem 2** (Conditional MTT–QM reconstruction). *Fix an upper state $`z\in\mathcal U_{\mathrm{adm}}`$ and a declared family $`\mathfrak C_z`$ of contexts. Assume:*

1.  *$`\mathcal S_{\mathrm{QM}}(z)=\mathcal R_{\mathrm{QM}}(z)`$ is defined and every row of Definition [2.1](#def:record) needed by $`\mathfrak C_z`$ is present;*

2.  *the Hilbert identification $`J_z\colon\mathcal H_{\mathrm{coh}}(z)\to\mathcal H`$ is unitary and intertwines the declared state and observable maps;*

3.  *coherent evolution is exact, or carries a stated error:
    ``` math
    J_z\mathcal P_zU_{\mathrm{up}}(t)\iota_z
          =
          U(t)J_z+\mathcal E_t,
          \qquad \|\mathcal E_t\|\leq\varepsilon_t;
    ```*

4.  *every allowed upper instrument descends to the corresponding lower instrument, including its subnormalized outcome maps, either exactly or with a declared norm bound on their errors. Conditional states are compared only for outcomes of positive probability in both records. For finite chains assume the declared domain is preserved at each step and specify the amplification bounds used below; and*

5.  *MTT evaluation factors through the lower record:
    ``` math
    \operatorname{Eval}_{\mathrm{MTT}}(z,C)
          =
          \operatorname{Eval}_{\mathrm{QM}}
          \bigl(\mathcal R_{\mathrm{QM}}(z),C\bigr)+r_C
    ```
    with $`|r_C|\leq\delta_C`$.*

*Then MTT reconstructs the declared states, observables, dynamics and instrument records on $`\mathfrak C_z`$ exactly if the transports in (R3) and (R4) and the evaluation in (R5) are exact. Zero error bounds for all three suffice. In the approximate case (R3) and (R5) give their displayed bounds. For a finite chain, let $`\eta_i`$ bound the discrepancy of step $`i`$ on matched inputs, and let $`L_i\ge0`$ be a Lipschitz bound for the lower step in the chosen state norm. A valid error budget evolves by
``` math
e_{i+1}=\eta_i+L_i e_i .
```
This recursion compares the unnormalized branches. A positive budget can also bound a vanishing discrepancy.*

</div>

<div class="proof">

*Proof.* The source map supplies a well-typed lower record by (R1). Conditions (R2) and (R3) transport states, observables, and dynamics to the lower Hilbert space. Condition (R4) transports the operational contexts, including their subnormalized states. At each step insert the lower operation applied to the transported upper input. The triangle inequality gives the one-step discrepancy plus at most $`L_i e_i`$ from the input difference. Induction gives the stated budget and exact transport for initially matching inputs and exact steps. A bounded linear final test $`T`$ adds at most $`\|T\|e_n`$ to its own readout error. When (R5) already compares the final predictions directly, its $`\delta_C`$ bounds that difference without adding the step errors a second time.

For positive trace-class outputs $`X,Y`$, put $`p=\operatorname{tr}X`$ and $`q=\operatorname{tr}Y`$. If $`\|X-Y\|_1\le e<p`$, then $`|p-q|\le e`$ and $`q>0`$. Since $`\|Y/q\|_1=1`$,
``` math
p(X/p-Y/q)=(X-Y)+(q-p)Y/q,\qquad
 \|X/p-Y/q\|_1\le 2e/p .
```
This also proves exact conditional agreement on a positive branch when $`e=0`$. No normalized state is assigned to a null branch. The estimate explains why a small absolute error may be uninformative for a rare outcome. ◻

</div>

#### Why the instrument matters.

Consider two classical states and a single outcome. Passing the input through unchanged and swapping its two entries both report probability one. On input $`(1,0)`$, a subsequent test of the first component gives one in the first experiment and zero in the second. Thus the original readout alone cannot certify (R4). If the allowed subsequent tests separate states, agreement on all of them does identify the output.

The reconstruction theorem is diagnostic. It turns the phrase “MTT gives quantum mechanics” into a finite list of diagrams that can succeed or fail separately. It also distinguishes a theorem of reconstruction from a theorem that selects the record’s numerical or operator entries.

<a id="sec:complex"></a>

# Complex, symplectic, and noncommutative structure

A complex Hilbert space can be viewed as a real Hilbert space equipped with a compatible complex structure. If $`g`$ is a real inner product and $`J^2=-\operatorname{Id}`$ with $`J`$ orthogonal, then
``` math
\omega(x,y)=g(Jx,y)
```
is symplectic, and $`g`$, $`J`$, and $`\omega`$ determine the corresponding complex inner product after a sign convention is fixed. Conversely, on a complex Hilbert space, multiplication by $`i`$ supplies $`J`$, while the real and imaginary parts of the inner product supply $`g`$ and $`\omega`$.

This equivalence explains why Hilbert and symplectic descriptions can agree. It does not explain where $`J`$ comes from. A real orthogonal projector $`P`$ has eigenvalues $`0`$ and $`1`$; by itself it does not define an operator squaring to $`-\operatorname{Id}`$. A selected MTT source must therefore emit a complex line, root-plane complex structure, polarization, or equivalent datum and prove that it descends to the same coherent sector.

The same caution applies to noncommutativity. Compression of an already noncommutative algebra can preserve noncommutativity, but projection alone does not generate the canonical commutation relations. If $`\mathcal A_{\mathrm{up}}\subset\mathcal B(\mathcal H_{\mathrm{up}})`$, the compressed operators
``` math
A_{\mathrm{coh}}=\mathcal PA\mathcal P\big|_{\operatorname{Ran}\mathcal P}
```
need not even form an algebra, because
``` math
(\mathcal PA\mathcal P)(\mathcal PB\mathcal P)
\neq
\mathcal PAB\mathcal P
```
unless suitable invariance conditions hold. The observable-algebra row in Definition [2.1](#def:record) is therefore an independent obligation, not a consequence of the word “coherent.”

<a id="sec:hamiltonian"></a>

# Hamiltonians from forms and exact compression

## The valid quadratic-form route

Closed semibounded quadratic forms are a robust way to construct self-adjoint Hamiltonians. The first representation theorem associates a unique self-adjoint lower-bounded operator with every densely defined closed semibounded form; KLMN controls suitable form-bounded perturbations \[[2](#ref-Kato1995),[1](#ref-ReedSimon1972)\]. These are imported standard theorems. MTT must still prove their hypotheses for the selected form.

There are three different issues: closedness of a pullback form, density of its domain, and identification of its operator with a reducing operator part. For a bounded map $`I`$ and a closed semibounded form $`q`$, the pullback $`q(Ix,Iy)`$ on the *full preimage* $`I^{-1}\mathcal D(q)`$ is closed and semibounded. Indeed, after shifting $`q`$ to a nonnegative form, a sequence Cauchy in $`\|x\|^2+q_\beta(Ix)`$ converges downstairs and in the upstairs form norm; boundedness of $`I`$ identifies the two limits. This norm is equivalent to a sufficiently shifted pullback form norm. Density need not follow: on $`\ell^2`$, take $`q(v)=\sum_{n\geq1}n^2|v_n|^2`$ and the bounded map $`I:\mathbb C\to\ell^2`$, $`Ic=(c/n)_{n\geq1}`$. Its preimage form domain is $`\{0\}`$. Thus the historical Version 4 objection to *closedness* was incorrect; a densely defined Hamiltonian and an exact operator restriction still require the additional hypotheses below. <span id="sec:pullback-correction" label="sec:pullback-correction"></span>

<div id="prop:closed-pullback" class="proposition">

**Proposition 3** (Closed reducing pullback). *Let $`q_{\mathrm{up}}`$ be a densely defined closed semibounded form on $`\mathcal H_{\mathrm{up}}`$. Let $`I\colon\mathcal H_{\mathrm{coh}}\to\mathcal H_{\mathrm{up}}`$ be an isometry with closed range $`M`$, let $`P_M`$ be the orthogonal projector onto $`M`$, and assume
``` math
P_M\mathcal D(q_{\mathrm{up}})\subset\mathcal D(q_{\mathrm{up}}).
```
Assume also that
``` math
I\mathcal H_{\mathrm{coh}}\cap\mathcal D(q_{\mathrm{up}})
=I\mathcal D_{\mathrm{coh}},
```
and assume $`M`$ reduces the form:
``` math
q_{\mathrm{up}}(x,y)=0
\quad
\text{for }
x\in M\cap\mathcal D(q_{\mathrm{up}}),\
y\in M^\perp\cap\mathcal D(q_{\mathrm{up}}).
```
Then
``` math
q_{\mathrm{coh}}(\psi,\phi)
=q_{\mathrm{up}}(I\psi,I\phi),
\qquad
\psi,\phi\in\mathcal D_{\mathrm{coh}},
```
is densely defined, closed, and semibounded whenever $`\mathcal D_{\mathrm{coh}}`$ is dense. Its represented Hamiltonian is unitarily equivalent to the part of the upper Hamiltonian on $`M`$.*

</div>

<div class="proof">

*Proof.* The isometry preserves the Hilbert norm and transports the form norm on $`\mathcal D_{\mathrm{coh}}`$ to the form norm on $`M\cap\mathcal D(q_{\mathrm{up}})`$. A form-Cauchy sequence downstairs therefore maps to a form-Cauchy sequence upstairs. Closedness of $`q_{\mathrm{up}}`$, closedness of $`M`$, and the domain identity return a limit in $`I\mathcal D_{\mathrm{coh}}`$. This proves closedness downstairs. Semiboundedness is inherited through the isometry. Form reduction gives an orthogonal form sum on $`M\oplus M^\perp`$, so the representation theorem identifies the lower operator with the upper operator part on $`M`$. ◻

</div>

The proposition is a sufficient theorem, not a claim that every coherent projector satisfies its assumptions. A general cost pullback need not have a dense domain or identify an operator part. A nonreducing range couples retained and discarded modes even when its pullback form is closed.

## When a compression is exact

Let $`H_{\mathrm{up}}`$ be self-adjoint and $`P`$ an orthogonal projector. If $`P`$ commutes with every spectral projection of $`H_{\mathrm{up}}`$, then $`M=\operatorname{Ran}P`$ reduces $`H_{\mathrm{up}}`$. The restriction
``` math
H_M=H_{\mathrm{up}}\big|_{\mathcal D(H_{\mathrm{up}})\cap M}
```
is self-adjoint on $`M`$, and
``` math
Pe^{-itH_{\mathrm{up}}/\hbar}\big|_M
=e^{-itH_M/\hbar}.
```
This is exact coherent-sector dynamics.

Without reduction, $`PHP`$ is not automatically self-adjoint on the naively compressed domain, and $`Pe^{-itH_{\mathrm{up}}/\hbar}P`$ need not be a unitary group on $`M`$. In block form,
``` math
H_{\mathrm{up}}
=
\begin{pmatrix}
H_{MM} & V\\
V^* & H_{\perp\perp}
\end{pmatrix},
```
the coupling $`V`$ feeds discarded modes back into the coherent sector. At a resolvent parameter $`z`$, an exact elimination, where defined, uses the Schur–Feshbach expression
``` math
H_{\mathrm{eff}}(z)
=H_{MM}
-V(H_{\perp\perp}-z)^{-1}V^*.
```
It is energy dependent and is not the same object as $`H_{MM}`$. A genuine approximation must bound the resolvent, the coupling, and the relevant time or spectral window. This is why “project and evolve” is not a universal derivation of unitary lower dynamics.

<a id="sec:representation"></a>

# Representation is not prediction

The old reconstruction theorem allowed an arbitrary target
``` math
H_{\mathrm{target}}
=-\frac{\hbar^2}{2m}\Delta+V
```
and chose MTT background or boundary data containing the same $`V`$. Under appropriate Kato or form assumptions, this can be made mathematically exact. Its logical status is nevertheless representational.

<div id="prop:embedding" class="proposition">

**Proposition 4** (Exact target embedding). *Let $`q_{\mathrm{target}}`$ be any densely defined closed semibounded form on $`\mathcal H`$. Let $`q_\perp`$ be such a form on an auxiliary Hilbert space $`\mathcal K`$. On $`\mathcal H_{\mathrm{up}}=\mathcal H\oplus\mathcal K`$, define
``` math
q_{\mathrm{up}}=q_{\mathrm{target}}\oplus q_\perp
```
and let $`P`$ project onto $`\mathcal H`$. Then the coherent restriction of $`q_{\mathrm{up}}`$ is exactly $`q_{\mathrm{target}}`$, and its represented Hamiltonian is $`H_{\mathrm{target}}`$.*

</div>

<div class="proof">

*Proof.* The direct sum is closed and semibounded on the direct-sum form domain. The first summand reduces it. Applying Proposition [5.1](#prop:closed-pullback) to the canonical inclusion gives the result. ◻

</div>

This proposition is useful. It proves that the MTT carrier is not too small to represent the target class. It can also test a proposed decoder and normalization. It does not select $`m`$, $`V`$, the boundary condition, or $`\hbar`$, because all of them entered the source record. Prediction begins only when an upstream theorem emits those entries from data that did not already contain the desired answer.

<a id="sec:time"></a>

# Unitary dynamics, clocks, and uncertainty

## Autonomous and time-dependent dynamics

For a self-adjoint $`H`$, Stone’s theorem gives the strongly continuous unitary group
``` math
U(t)=e^{-itH/\hbar}.
```
Thus unitarity follows after self-adjointness and the time parameter have been established, not from projection alone \[[5](#ref-Stone1932),[1](#ref-ReedSimon1972)\]. For a time-dependent family $`H(t)`$, a propagator requires common-domain, stability, and regularity hypotheses of the appropriate Kato theorem \[[2](#ref-Kato1995)\]. Writing $`H(t)`$ is not by itself an existence proof.

## Time is not automatically an observable

In standard nonrelativistic mechanics, $`t`$ usually labels evolution. It is not therefore represented by a universal self-adjoint operator conjugate to every semibounded Hamiltonian. If a physical clock is part of an experiment, the clock row $`\mathcal T`$ may instead contain a covariant POVM $`E_T`$ satisfying a declared covariance convention such as
``` math
U(s)E_T(B)U(s)^*=E_T(B+s).
```
The clock system, its coupling, resolution, and calibration must then be part of the source record.

The valid energy–time statement used here is operational. For a time-independent observable $`A`$, a state in the necessary domains, and
``` math
\tau_A
=
\frac{\Delta_\psi A}
{\left|\frac{\mathrm d}{\mathrm dt}\langle A\rangle_\psi\right|},
```
the Robertson inequality applied to $`A`$ and $`H`$, together with the Heisenberg equation, gives
``` math
\tau_A\,\Delta_\psi H\geq\frac{\hbar}{2}.
```
This is the Mandelstam–Tamm form: $`\tau_A`$ is a characteristic evolution time for a chosen observable, not the standard deviation of an assumed universal time operator \[[6](#ref-MandelstamTamm1945)\]. Other clock or quantum speed-limit statements require their own hypotheses.

## Ordinary observable uncertainty

For self-adjoint $`A`$ and $`B`$ on a common state domain,
``` math
\Delta_\psi A\,\Delta_\psi B
\geq
\frac12\left|
\langle\psi,[A,B]\psi\rangle
\right|.
```
This is a consequence of the Hilbert-space inner product and the supplied operators. It does not derive their commutator from an MTT projector. A complete MTT source theorem must identify the lower operators and prove that their commutator or Weyl relations descend from the same upper structure.

<a id="sec:probability"></a>

# Three probability questions

The word “Born rule” can refer to three different achievements.

1.  A *characterization theorem* says that a probability assignment satisfying specified additivity or noncontextuality assumptions has trace form.

2.  An *operational source theorem* constructs a physical instrument and its output law from selected dynamics and a supplied quantum state.

3.  A *pre-quantum or ontic theorem* explains why probability has that semantics before quantum states are accepted, or why one sample history is uniquely actual.

These are not equivalent.

## What Gleason and Busch establish

Gleason’s theorem begins with a countably additive measure on the projection lattice of a Hilbert space of dimension at least three and concludes, under its hypotheses, that the measure has density-operator trace form \[[7](#ref-Gleason1957)\]. Busch’s effect-algebra formulation similarly characterizes generalized probability assignments on effects \[[8](#ref-Busch2003)\]. These theorems are fundamental because they show how little freedom remains once Hilbert/effect structure and the relevant additivity assumptions are accepted.

They do not construct a detector, derive countable additivity from MTT closure, or explain why a physical preparation is represented by a positive normal functional. Consequently one cannot start with an arbitrary “re-coherence weight,” assume it is additive on every orthogonal partition, invoke Gleason, and then count the result as an independent MTT derivation of probability. The additivity assumption is already a major part of the probability contract.

## Effects and instruments

A POVM $`E`$ on an outcome space $`\Omega`$ assigns positive operators $`E(B)`$ with $`E(\Omega)=I`$. Given a density operator $`\rho`$, standard quantum probability is
``` math
\Pr_\rho(B)=\operatorname{Tr}\bigl(\rho E(B)\bigr).
```
An instrument carries more information: each event $`B`$ has a completely positive trace-nonincreasing map $`\mathcal I_B`$, with
``` math
\Pr_\rho(B)=\operatorname{Tr}\mathcal I_B(\rho),
\qquad
\rho_B
=\frac{\mathcal I_B(\rho)}{\operatorname{Tr}\mathcal I_B(\rho)}
```
when the denominator is nonzero. Measurement is therefore an ordinary physical interaction followed by a durable or readable record. It does not require consciousness or a fundamental observer boundary.

Naimark and Stinespring dilation theorems show that POVMs and completely positive maps admit larger-space representations \[[9](#ref-Naimark1940),[10](#ref-Stinespring1955)\]. They do not say that the required ancilla, isometry, pointer algebra, and coupling are selected by MTT. Those remain source rows.

<a id="sec:q79"></a>

# The selected $`q=79`$ binary recorder

The present research corpus contains one result stronger than abstract Gleason characterization. It constructs a selected recorder on a declared binary apparatus domain and computes its full stopped output measure. The canonical theorem and its machine-readable certificate are owned by the MTT QM source-proof repository at commit `1615da7e1b2c917556fe04a44d073b905644071e` \[[11](#ref-Q79Recorder2026)\]. We summarize the result here without transferring the theorem’s ownership.

<a id="sec:canonical-model"></a>

## Input data

The canonical-model source fixes more than a measurement effect \[[12](#ref-FrozenCanonicalQM)\]. Its finite carrier is the complexification of two real three-sheet permutation modules, with the selected shared-line complex structure. On the resulting complex six-dimensional fiber,
``` math
P=\operatorname{diag}(J_3/3,J_3/3),\qquad Q=I-P,
\qquad \operatorname{rank}P=2,\quad\operatorname{rank}Q=4,
```
where $`J_3`$ is the all-ones matrix. After the declared geometric and causal background hypotheses, this fiber supplies the Cauchy Hilbert space below, normal trace-class states, and the declared decomposable observable algebra. The Cauchy realization is not restricted to a finite-dimensional total Hilbert space. The finite symbol, rather than an arbitrarily inserted target potential, fixes the bounded internal reduced dynamics.

With one physical clock calibration $`u=t/t_0`$ and $`\gamma=\log448`$, its channel is
``` math
\Phi_u(\rho)=P\rho P+Q\rho Q+448^{-u}(P\rho Q+Q\rho P),
\qquad
\mathcal L(\rho)=\gamma(P\rho P+Q\rho Q-\rho).
```
The semigroup, its minimal Fock dilation, and comparison of instruments are established at this canonical operational scope. The clock scale $`t_0`$ is metrological input, not a newly predicted number of seconds. Nor does fixing an unread channel fix an apparatus: distinct informative and state-independent phase-flip instruments can have the same channel. The selected binary output algebra and coupling are essential additional rows of this particular model.

Let
``` math
\mathcal H_\Sigma=L^2(\Sigma,\mathrm d\mu_h;F_{q79}),
\qquad
P=P_\Sigma,
\qquad
Q=I-P,
```
with $`P`$ and $`Q`$ orthogonal. The selected one-anchor intrinsic clock has
``` math
\gamma=\log 448,
```
and the two recorder couplings are
``` math
L_p=\sqrt{\gamma}\,P,
\qquad
L_q=\sqrt{\gamma}\,Q.
```
The environment is the two-channel symmetric Fock recorder with vacuum input. The selected preparation ensemble $`\lambda`$ enters through its second moment
``` math
\rho_\lambda
=\int |z\rangle\langle z|\,\mathrm d\lambda(z).
```
The output number processes generate a commuting nondemolition algebra, so restriction of the selected normal joint state to that algebra has a classical spectral measure. This is standard quantum-stochastic machinery applied to MTT-selected projector, clock, preparation, and context data \[[13](#ref-HudsonParthasarathy1984),[14](#ref-Belavkin2005),[15](#ref-AttalPautrat2006)\].

## Exact output law

The no-count *amplitude* is $`K_0(u)=e^{-\gamma u/2}I`$, so its effect is $`K_0(u)^*K_0(u)=e^{-\gamma u}I`$. A line in the evolving status source calls the latter a propagator; it must be read as the effect, not as a Kraus amplitude \[[16](#ref-FrozenQMStatus)\]. The underlying output-measure proof has the half-exponent amplitude. This correction leaves the stopped probabilities unchanged. <span id="sec:no-count-correction" label="sec:no-count-correction"></span>

For a horizon $`u`$, let $`r_u`$ mean no count by $`u`$, and let $`(s,a)`$, $`a\in\{p,q\}`$, denote the first count at time $`s`$ in channel $`a`$. The imported selected-source result gives the effects
``` math
F_u(r_u)=e^{-\gamma u}I,
\qquad
F_u(\mathrm ds,a)
=\gamma e^{-\gamma s}P_a\,\mathrm ds,
```
where $`P_p=P`$ and $`P_q=Q`$. Therefore
``` math
\mu_{\rho,u}(r_u)=e^{-\gamma u},
\qquad
\mu_{\rho,u}(\mathrm ds,a)
=\gamma e^{-\gamma s}\operatorname{Tr}(\rho P_a)\,\mathrm ds.
```
Conditional on a count by time $`u`$,
``` math
\Pr_\rho(a\mid\text{count by }u)
=\operatorname{Tr}(\rho P_a).
```
No fitted probability vector and no independently appended classical Poisson process enter this selected output law.

The corresponding nonselective channel is
``` math
\Phi_u(\rho)
=P\rho P+Q\rho Q
+e^{-\gamma u}(P\rho Q+Q\rho P).
```
For two upper ensembles with the same second moment,
``` math
\rho_{\lambda_1}=\rho_{\lambda_2},
```
the complete stopped output measures agree. This is the exact second-moment capture descent proved on the canonical binary context.

At $`u=1`$, the no-count probability is $`1/448`$. For the first selected carrier basis preparation, the conditional label weights are
``` math
\bigl(\Pr(p),\Pr(q)\bigr)
=\left(\frac13,\frac23\right).
```
These numbers are outputs of the selected projector and clock in that context, not empirical fits.

## What this closes and what it does not

The result closes the following statement:

> Given standard normal-state operational semantics, the selected $`q=79`$ binary $`P/Q`$ recorder supplies its own stopped output measure and exact second-moment Born descent.

It does not derive the operational meaning of a normal state from a deterministic pre-quantum theory. A probability measure on the commuting output algebra is also not a distinguished character of that algebra and does not select one sample path as the uniquely actual history.

The universal source blocker therefore remains open for:

- arbitrary allowed apparatus contexts and outcome multiplicities;

- finite-bandwidth, detector-memory, and non-Markov corrections;

- a demanded pre-quantum derivation of probability semantics; and

- objective selection of one ontic history.

This boundary is not a defect in the exact binary theorem. It is the difference between a selected finite-domain result and a universal measurement theory.

<a id="sec:recorder-consumer"></a>

## Consumer boundary: continuum transport and ontology

The conditional continuum compiler is explained in the Born/record companion \[[17](#ref-BornCompanionV3),[18](#ref-FrozenContinuumConsumer)\]. A supplied positive self-adjoint continuum Hessian, invariant rank-three sector with kernel/support ranks one and two, and a selected isometry intertwining its projectors with the canonical pair transport the jump, drift, Fock cocycle, and stopped instrument when the same clock and minimal coupling are used. Approximate intertwining yields finite-horizon bounds, with a positive probability floor needed for normalized rare-event states. The physical endpoint, finite map, tail control, and clock still have to be selected. This conditional transport does not reopen the canonical Cauchy model.

The ontology result, contextualized in the Locality companion, concerns a different missing datum \[[19](#ref-LocalityCompanionV2),[20](#ref-FrozenOntologyConsumer)\]. The same operational record data admit single-record and coactual completions: the $`1,149,298`$ partition of 448 atoms realizes the canonical checkpoint, and attaching the conditional states preserves its instrument. No actuality predicate is contained in the channel or dilation. This proves non-entailment, not a selected global hidden-variable law, a refutation of many-worlds, or universal apparatus control. Measurement remains ordinary record-forming physics under either operational description.

<a id="sec:composition"></a>

# Composition, entanglement, and locality

Once the record supplies
``` math
\mathcal H_{AB}=\mathcal H_A\otimes\mathcal H_B,
```
entangled states are simply states that are not product states or mixtures of product states, according to the chosen purity level. Their existence is a consequence of the tensor-product state space. Projection may preserve, remove, or induce effective correlations depending on the embedding, but it does not by itself derive the tensor product or its physical subsystem meaning.

Local no-signalling likewise belongs to the operational algebra. If $`\Lambda_A`$ is a trace-preserving completely positive map acting only on $`A`$, then for a bipartite density operator
``` math
\operatorname{Tr}_A\bigl[(\Lambda_A\otimes\operatorname{Id}_B)(\rho_{AB})\bigr]
=\operatorname{Tr}_A\rho_{AB}.
```
Thus the statistics of $`B`$ are unchanged by an unconditioned local operation on $`A`$. Conditioning on a communicated outcome can change the conditional state, but not produce superluminal signalling.

An MTT account may seek an upper-local explanation of Bell correlations. To establish it, the source map must still show which upper variables, settings, and record algebras descend to the lower tensor factors while preserving the relevant statistical-independence assumptions. That separate Bell-locality question is not solved by merely calling the upper space local.

## Calibrating a rare joint preparation

The companion *Entanglement, Locality, and Measurement from Coherent Sector Dynamics*, section *One shared matrix before separation*, constructs a finite example. Two charged family inputs are initially independent. They use the same three-by-three matrix before separation. It is then traced out. The two calibrated local filters jointly succeed before the settings are chosen. On the specified family axes one obtains a limiting CHSH score above $`2.389`$ and a three-setting Leggett score above $`5/3+0.00049`$. The latter is a spatial test of definite unit polarization subensembles with Malus means. The common action, quantum probability interpretation and complex analyzer access are hypotheses; neither score is obtained by iterating the binary counter of this paper.

#### Which approximation has to converge?

Write $`\sigma`$ for the successful, subnormalized joint state and $`p=\operatorname{Tr}\sigma>0`$. Suppose $`\|\widetilde\sigma-\sigma\|_1\le\epsilon<p`$. Then
``` math
\left\|\frac{\widetilde\sigma}{\operatorname{Tr}\widetilde\sigma}
         -\frac{\sigma}{p}\right\|_1\le\frac{2\epsilon}{p}.
```
Indeed the error in the trace is at most $`\epsilon`$, and one may first replace the denominator and then the numerator. If instead one controls the unnormalized vectors before the final trace, with norm error $`\delta<\sqrt p`$, the same left side is at most $`4\delta/\sqrt p`$: unit normalization costs $`2\delta/\sqrt p`$, the two outer products cost a further factor two, and partial trace is contractive on Hermitian differences. A good absolute probability approximation is therefore not a uniform conditional approximation. For instance $`p|0\rangle\langle0|`$ and $`p|1\rangle\langle1|`$ have identical success probabilities and vanishing absolute difference as $`p\to0`$, yet their normalized states are perfectly distinguishable.

For fixed contractions the CHSH error is at most four times the normalized trace-norm bound, and the paired Leggett error at most twice it by the triangle inequality. If the entrance, detector or propagation is also approximate, its error must be included exactly once. In the rational three-by-two example $`p`$ is of order $`\tau^{16}`$ at short times. Thus $`o(\tau^{16})`$ in the raw successful state, or $`o(\tau^8)`$ in a common purification, suffices for asymptotic transfer at fixed rates. These are sufficient budgets, not a universal lower bound on instrument accuracy: a common gain, for example, cancels in conditioning. This is a concrete extra test for a proposed source of the joint probabilities, not an extension of the recorder theorem to arbitrary settings.

<a id="sec:extensions"></a>

# Open systems and alternative representations

## Weak-coupling master equations

Completely positive Markov semigroups have generators of Gorini–Kossakowski–Sudarshan–Lindblad form under the standard bounded or finite-dimensional hypotheses \[[21](#ref-GoriniKossakowskiSudarshan1976),[22](#ref-Lindblad1976)\]. Davies’ weak-coupling limit gives a rigorous route from a system–reservoir model to such a semigroup under spectral, correlation, scaling, and limiting assumptions \[[23](#ref-Davies1974)\]. These theorems do not imply that every MTT disturbance has a Markov limit.

The $`q=79`$ recorder in [9](#sec:q79) is a selected quantum-stochastic instrument on one declared domain. A general MTT open-system theorem would need to emit the reservoir state, interaction, correlation decay, renormalization, bandwidth regime, and approximation error. Memory effects are not failures of quantum mechanics; they indicate that a Markovian generator is not the correct reduced object.

## Path integrals and semiclassical kernels

When a self-adjoint Hamiltonian and suitable action are already available, Trotter product formulas, Feynman–Kac formulas in imaginary time, or oscillatory integral constructions can provide kernel representations. Stationary phase can then recover classical trajectories and Van Vleck-type amplitudes in an appropriate semiclassical regime. These are alternative representations or asymptotic consequences of supplied dynamics. They do not select the Hamiltonian or establish a measure for an arbitrary real-time path integral \[[1](#ref-ReedSimon1972),[24](#ref-FeynmanHibbs1965)\].

This distinction matters for MTT. A closure path or modal history can be a valuable upper description, but calling it a path integral does not make the quantum measure, phase, boundary condition, or continuum limit automatic.

<a id="sec:examples"></a>

# Two concrete tests

## A two-level recorder

Choose one normalized vector in $`\operatorname{Ran}P`$ and one in $`\operatorname{Ran}Q`$, and restrict the selected binary recorder to their span. In the resulting two-dimensional model, let
``` math
\mathcal H=\mathbb C^2,
\qquad
P=|0\rangle\langle0|,
\qquad
Q=|1\rangle\langle1|,
```
and prepare
``` math
|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,
\qquad
|\alpha|^2+|\beta|^2=1.
```
The canonical recorder formulas give
``` math
\mu_{\psi,u}(\mathrm ds,p)
=\gamma e^{-\gamma s}|\alpha|^2\,\mathrm ds,
\qquad
\mu_{\psi,u}(\mathrm ds,q)
=\gamma e^{-\gamma s}|\beta|^2\,\mathrm ds.
```
Conditional on a count, the labels have weights $`|\alpha|^2`$ and $`|\beta|^2`$. This example is useful for two reasons. First, it shows exactly how the selected output instrument turns a coherent superposition into record statistics and dephasing. Second, the Hilbert space is two-dimensional, outside the direct scope of the original projection-lattice Gleason theorem. The result here comes from the instrument calculation, not from pretending that Gleason alone supplied the detector law.

## A harmonic oscillator embedding

Let
``` math
H_{\mathrm{osc}}
=-\frac{\hbar^2}{2m}\frac{\mathrm d^2}{\mathrm dx^2}
+\frac12m\omega^2x^2
```
on its standard self-adjoint domain. By Proposition [6.1](#prop:embedding), it can be placed as a reducing block of a larger upper Hamiltonian and recovered exactly on the coherent summand. The eigenvalues and propagator then agree with ordinary quantum mechanics.

This is an excellent decoder test: a wrong normalization, domain, or intertwiner is exposed immediately. It is not a prediction of $`m`$ or $`\omega`$. Those values were part of the inserted target block. To turn the example into a selected MTT result, an upstream source theorem must emit the oscillator scale and coupling without using the target spectrum as construction data.

<a id="sec:geometry-interface"></a>

# From a geometric source to a retained operator

The following imports explain how the complete-record requirements can be met by a geometric source. They are not new local proofs of the source theorems. In particular, an exact construction acting on a *supplied* connection cannot select that connection by itself.

<a id="sec:projective-hym"></a>

## Projector realization and its domains

For a supplied compact unitary bundle with connection, the projective-HYM naturality result realizes the bundle as the range of a smooth finite-matrix projector $`p(x)`$, with an isometric module map $`U`$ \[[25](#ref-FrozenProjectiveHYM)\]. The intertwined differential and Hessian obey $`D_pU=UD`$ and $`H_p=UHU^*`$ on the range, with their metrics and operator domains transported. This is finite matrix size over an infinite-dimensional space of sections, not a finite Fourier truncation. Ambient vectors outside the range are not additional physical harmonic modes. Likewise, the external lane flag lives on a separate factor; it is not a flag of parallel subbundles inside an irreducible stable HYM bundle, whose parallel endomorphism commutant is scalar. The flat shared line and the curved bundle have different roles.

The explicit Cech compiler starts with Hermitian metrics and transitions, forms unitary transitions $`u_{ij}=h_i^{1/2}g_{ij}h_j^{-1/2}`$, and uses a partition satisfying $`\sum_i\chi_i^2=1`$. Its projector blocks are $`p_{ij}=\chi_i\chi_j u_{ij}`$ \[[26](#ref-FrozenCech)\]. The bare Grassmann connection need not be the input connection. In a local realization,
``` math
A_0=U^*dU,\qquad \Gamma=U(A-A_0)U^*,\qquad D_p=p\,d+\Gamma.
```
The correction is what makes the differential natural. Cover and partition changes give partial unitary equivalences on the range, not new physical source choices. Central phases cancel on an adjoint bundle, but not on its twisted fundamental. Thus the ordinary deformation complex may have ranks $`3+8+8+80+3=102`$; it is not the finite 27-dimensional algebra carrier. <span id="sec:cech-compiler" label="sec:cech-compiler"></span>

Cutoffs must respect this range identification. A simple winding isometry $`U(x)=(3/5,(4/5)e^{ix})`$ shifts the second Fourier component. Cutting both components at the same raw Fourier index loses squared norm $`16/25`$ on a boundary mode, although the uncut map is an exact isometry. Transporting the intrinsic finite subspace before applying the cutoff avoids confusing this presentation artifact with physical loss.

There is a separate dynamical test. A domain-preserving orthogonal projector $`R`$ gives an exact compression only when $`(I-R)HR=0`$. Otherwise the retained resolvent contains the Schur–Feshbach term of [5](#sec:hamiltonian). In the source’s rational example, a retained mode of energy 1 couples by $`1/2`$ to an eliminated mode of energy 3. At spectral parameter zero its effective coefficient is $`1-(1/2)^2/3=11/12`$, not 1. This illustrates why a closed pulled-back cost and a reducing isometry cannot be used interchangeably.

<a id="sec:spectral-strain"></a>

## Strain coordinates and the cost of eliminating modes

For a Hermitian three-by-three matrix, write the diagonal coordinates as $`d_i`$, the oriented off-diagonal entries as $`z_{12},z_{20},z_{01}`$, and $`r_e=|z_e|^2`$. The relative phase torus leaves invariant not only $`d,r`$ but also the triangle product
``` math
t=z_{12}z_{20}z_{01},\qquad
(\operatorname{Re}t)^2+(\operatorname{Im}t)^2=r_{12}r_{20}r_{01}.
```
Thus the generic invariant quotient is seven-dimensional; the six strain coordinates $`\Phi_{\rm strain}=(d,r)`$ deliberately forget a genuine triangle phase \[[27](#ref-FrozenStrain)\]. They are a nonlinear reduction, not an equivariant linear identification of the root plane with the two permutation modules. The respective $`S_3`$ characters $`(6,0,0)`$ and $`(6,2,0)`$ already prohibit that linear identification.

On the regular all-edge-nonzero stratum, the derivative $`J=d\Phi_{\rm strain}`$ has rank six. Let $`H`$ be the positive physical Hessian with a spectral gap on the declared harmonic complement and $`G_{\perp}=H^{-1}`$ its reduced Green operator. When the indicated covariance is invertible, the minimum upstairs cost compatible with a retained variation $`y`$ is
``` math
\inf_{Jx=y}\frac12\langle x,Hx\rangle
=\frac12\langle y,H_{\rm strain}y\rangle,
\qquad H_{\rm strain}=(J G_{\perp}J^*)^{-1}.
```
This is a shorted covariance, not the Hessian of an arbitrary linear slice. For a further TT sector the appropriate retained derivative and image must be used before taking the inverse. Inverting first and projecting later is not a general identity.

<a id="sec:support-strain"></a>

## What changes when an edge vanishes

The support-stratified refinement supplies the boundary missing from a single regular-chart formula \[[28](#ref-FrozenSupport)\]. The eight edge-support masks have derivative ranks $`3+|S|`$, with multiplicities $`1,3,3,1`$. The target is $`\mathbb R^3\times\mathbb R_+^3`$. At an absent edge, the first derivative of $`|z_e|^2`$ vanishes and its second jet is $`|\delta z_e|^2`$. The tangential Green shorting remains valid on its proper image, but an outward normal strain $`\eta`$ has the constrained value function
``` math
\inf\left\{\frac12\langle v,Hv\rangle:
J_Sv=0,\ |v_e|^2=\eta_e\text{ for absent edges}\right\}.
```
It is homogeneous of degree one in $`\eta`$, not an ordinary quadratic Hessian on six unrestricted boundary coordinates. For example, $`r=t^2`$ and cost $`t^2/2`$ give cost $`r/2`$, not $`r^2/2`$. This corrects the boundary consumer, not the regular-stratum theorem. A full rank-six derivative, or the proposed local full six-coordinate complex symmetry, already forces the top stratum. Regularity is therefore not an additional independent obligation once that stronger input holds.

<a id="sec:monodromy-strain"></a>

## Monodromy, the shared root, and operator symmetry

A connected three-sheet cover with full $`S_3`$ monodromy is not an $`S_3`$-Galois cover: its deck group is the centralizer of that monodromy in $`S_3`$, hence trivial. The appropriate strain object is the associated bundle with fiber $`\mathbb R^3\oplus\mathbb R^3`$, rather than six globally labeled functions \[[29](#ref-FrozenMonodromy)\]. Reynolds averaging gives parallel rank-two $`P`$ and rank-four $`Q`$. The nonsplit binary lift has a central sign acting trivially on this quadratic strain representation, so its twelve-term average equals the six-term $`S_3`$ average. This does not settle a spinor’s Spin or Spin$`^{c}`$ structure.

If a closed operator, its domain, and the harmonic complement are monodromy-natural, the reduced Green operator is natural by uniqueness of the inverse. Symbol equivariance alone does not prove those hypotheses for a physical connection and Hessian.

<span id="sec:shared-root-c4" label="sec:shared-root-c4"></span> The later shared-root refinement closes an important *symbol* question \[[30](#ref-FrozenC4)\]. The two $`\mathbb Z_{64}`$ characters with exponents 1 and 33 restrict to the same $`i^m`$ on the subgroup with elements $`0,16,32,48`$. The determinant-twisted sheet/edge identification then gives a parallel order-four map
``` math
J_{DE}(d,e)=(-e,d),\qquad J_{DE}^2=-I,
```
commuting with the $`S_3`$ action. On the two real standard TT copies an $`S_3`$-invariant symmetric covariance has the form $`\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)\otimes I_2`$. Commutation with $`J_{DE}`$ forces $`c=0`$ and $`a=b`$, leaving one positive scale. No independent TT shape fits are needed *after* this physical invariance is established.

The remaining issue is the actual nonzero-Chern HYM source and its Hessian, or a direct check of the physical TT block. The order-four map is not a global symmetry of the nonlinear positive strain orthant, nor an automorphism preserving the marked Fu–Yau branch: it exchanges the shared circle marking. A direct unital adjoint action on Hermitian matrices cannot implement a map sending their trace direction into an edge direction. These exclusions clarify how the source may realize the symbol; they do not revoke the canonical complex structure or the local order-four result.

<a id="sec:fm-hym"></a>

## Which source packages are still needed

The Fourier–Mukai/HYM dependency compression distinguishes compiler outputs from independent inputs \[[31](#ref-FrozenFM)\]. In that literal route two of eleven rows are instantiated, while the nine uninstantiated rows factor through three sequential packages: a visible same-member spectral/flat-Deligne source, a common physical HYM endpoint, and physical order-four invariance or the direct TT block. WIT concentration, a locally free rank-three transform, determinant normalization, and the stated Chern-character output are consequences once their source hypotheses hold, not nine independent searches. A full Fourier–Mukai autoequivalence is an optional stronger route, not a prerequisite for every direct operator exit.

This compression preserves the hidden rank-nine projective construction and existential HYM theorem. It does not select a common visible–hidden endpoint or the visible norm-compatible twisted line. The physical support $`9H+3D_0`$ is not the auxiliary $`3H+3D_0`$ support. Vanishing integral Dixmier–Douady class is not holomorphic or flat-gerbe triviality; integral ambient quotients must retain their dual-lattice convention rather than replace $`V^{\vee}`$ by $`V`$. An ordinary Neron model is not automatic. Finite/formal HYM and closure-repair results therefore stay closed at their scopes without becoming a physical source selector.

<span id="sec:family-cutset" label="sec:family-cutset"></span> The family-source result explains what a selected smooth family would buy \[[32](#ref-FrozenFamily)\]. Given a physical HYM/upper-action family with common Sobolev domains and a uniform spectral gap, one obtains closed operators, Riesz projectors by contour integration, and Kato transport generated by $`[\dot P,P]`$. Determinant-line connection and parallel transport are then defined on that family. A gap crossing requires additional work; these constructions alone do not furnish a transverse fermion-measure current or disconnected phase gluing. Conversely, finitely many projected coefficients cannot select an infinite-dimensional smooth connection: the projection has a kernel. The packet’s rank-four projection on eight coordinates makes this elementary failure explicit with different lifts and different operators. It is a source-nonuniqueness witness, not a new physical HYM solution or a reopening of existential HYM.

<a id="sec:field-interface"></a>

# The local field interface and its limits

<a id="sec:free-dirac"></a>

## A selected free net is already available

On the declared framed globally hyperbolic, spin-preserving category, the selected massless Dirac operator acts on spinor rank four tensored with the six-dimensional finite fiber, giving rank 24 \[[33](#ref-FrozenDirac)\]. Its causal propagator supplies the CAR algebra, graded locality, and the time-slice map; the even observables commute at spacelike separation. The commuting $`P/Q`$ sectors have ranks 8 and 16, or 4 and 8 in each chirality. These are the accepted free-field results, conditional on the declared geometric/causal background, not obligations to restart. Omitting an added mass or gauge zero-order term defines this free tier; it does not predict all physical masses to vanish. The Hadamard state space is nonempty without selecting a preferred vacuum or identifying inequivalent spin structures.

One wording in the packet needs correction: quasifree states do not in general form a convex set. For two CAR modes, the equal mixture of vacuum and double occupation has $`\langle n_1\rangle=\langle n_2\rangle=1/2`$ but $`\langle n_1n_2\rangle=1/2`$, whereas Wick factorization with its vanishing cross-correlations gives $`1/4`$. Thus one may use the nonempty quasifree Hadamard class, or a convex ordinary Hadamard state space containing its convex hull; one must not call every member of that hull quasifree. Locality, positivity, and the free-net construction are unaffected.

<a id="sec:local-qme"></a>

## Local quantum master equations are formal interacting results

The local QME result uses the accepted finite Standard Model content and declared profile-dependent coefficients on relatively compact on-shell globally hyperbolic charts in four dimensions \[[34](#ref-FrozenQME)\]. Its interactions have compact support. Time-ordered local multilinear maps are controlled inside the equicausal functional setting; this is a domain condition, not permission to multiply arbitrary singular functionals. The five perturbative anomaly coefficients $`SU(3)^3`$, $`SU(3)^2U(1)`$, $`SU(2)^2U(1)`$, $`U(1)^3`$, and $`\mathrm{grav}^2U(1)`$ vanish, and the faithful $`\mathbb Z_6`$ spin-bordism obstruction is zero in the stated model. Causal renormalization, local BRST cohomology, and the Adler–Bardeen input remove exact remainders order by order. The result is an all-orders *formal* QME, nilpotent quantum BV differential, degree-zero physical algebra, and the stated gauge-fixing independence. No finite/profile Yukawa or electroweak result is being rederived here.

The evolving status source contains later mathematical refinements and cannot be discarded on the strength of its early open-status header \[[16](#ref-FrozenQMStatus)\]. On bounded charts with the specified $`H^1=0`$ condition, quartet reduction supplies formal positive physical states: the illustrative Gram matrix $`\operatorname{diag}(1,1,0)`$ becomes positive on the physical quotient. State cones restrict contravariantly from a common parent. Equal restrictions on an overlap are necessary but not sufficient for arbitrary states to glue: two maximally entangled states on $`AB`$ and $`BC`$ have the same maximally mixed $`B`$ marginal but no common $`ABC`$ extension. This is ordinary quantum marginal compatibility, not a failure of the formal local algebra or a signal between regions.

<a id="sec:status-refinements"></a>

## What the later regulator refinements actually control

The same status source develops compact Hilbert-BV Hodge projectors and finite-shell free cycles, with Kato transport under common-boundary and gap hypotheses. Collar and ambient-isotopy changes concern presentation of the declared local model. The auxiliary sign-flipped metric $`g_E=g_L+2n^{\flat}\otimes n^{\flat}`$ organizes an elliptic construction; it is not a physical Wick-rotation theorem or a global reflection symmetry. Even matching a slice is insufficient for the latter.

For counterterms the first-order Yang–Mills complex has ranks $`1\to7\to7\to1`$; its heat-kernel construction must not be replaced by a naive quartic detour complex. A direct Lorentzian alternative smooths Cauchy data with $`R_\varepsilon=\exp[-\varepsilon(\log2)A_\Sigma]`$. At finite cutoff this smoothing is nonlocal and satisfies modified Ward identities. After local subtraction, the normalized causal-renormalization bridge recovers the formal QME. These are genuine local regulator and comparison advances, not a positive interacting continuum limit at fixed coupling. The older status numbers attached to intermediate routes are not current global completion counts.

<a id="sec:free-cstar"></a>

## Free positivity and fixed-coupling nonpromotion

The free $`C^*`$ construction combines the physical gauge Weyl algebra, four-real-component Higgs Weyl algebra, and rank-48 chiral CAR factor with the minimal tensor product, then takes the declared compact-gauge and even observables \[[35](#ref-FrozenCstar)\]. Its state/GNS and local von Neumann constructions are established at zero coupling. Quasifree local quasiequivalence applies to the stated Higgs/fermion sectors; for the gauge factor the comparison stays inside each constraint-preserving, implementable Hilbert–Schmidt orbit. It is not an arbitrary global gauge orbit theorem.

There are also literal finite interacting regulator algebras at declared nonzero coupling and a norm-Duhamel first-tangent comparison with the formal theory. The comparison transports observables through the renormalization map: a normalized first derivative does not erase its higher derivatives on composite observables. Orbitwise normalized finite chiral determinants remove a common absolute phase, but relative phases across disconnected pieces, transverse currents, crossings, and uniform limiting control are separate data. A determinant line is not by itself a full fermion measure.

The packet gives an exact reason that agreement to every perturbative order does not select a smooth fixed-coupling completion. Set
``` math
f(\lambda)=\tfrac12 e^{1-1/\lambda^2}\quad(\lambda\ne0),\qquad f(0)=0.
```
All its derivatives at zero vanish, but $`f(1)=1/2`$. Hamiltonians with diagonal entries $`(0,1)`$ and $`(f(\lambda),1)`$, with correspondingly different positive normalized states, can therefore share every formal jet and differ at finite coupling. This excludes inference from smooth formal jets alone. It does not exclude a future analytic, summability, or genuinely nonperturbative source theorem. Free positivity, formal interacting QME, and finite-regulator positivity remain distinct established statements.

<a id="sec:mtt"></a>

# Relation to the current MTT program

The canonical MTT foundation now uses a ten-dimensional bundle over a four-dimensional Lorentzian base with compact six-dimensional fiber, not a literal product of three independent internal manifolds \[[4](#ref-MTTFoundation2026)\]. The shared finite line and root-plane complex structure already supply the canonical complex operational sector. Matching dimensions or finite carriers alone does not supply the additional physical HYM-to-continuum operator-intertwining theorem.

The current authority distinguishes established canonical QM, free-field, and local formal constructions from their genuine source and interacting continuum extensions. The present paper uses that distinction:

1.  *General coherent-sector QM:* conditional reconstruction.

2.  *Canonical finite-symbol Cauchy QM:* established operational model, reduced semigroup, minimal dilation, and instrument comparison.

3.  *Selected binary output law:* exact on the canonical $`q=79`$ recorder domain.

4.  *Universal Born source:* open.

5.  *Selected free CAR net and local formal QME:* established at their declared free and formal domains.

6.  *Nonperturbative QFT and continuum physics:* separate, open obligations not promoted here.

The possible upstream “closure repair” or nonlinear stabilization program would fit one level before this paper. If a selected nonlinear repair flow has a fixed state and its linearization produces the self-adjoint or dissipative operators in Definition [2.1](#def:record), then the operator row would become a theorem rather than an input. That is a promising research direction, but no such universal source theorem is assumed in the present reconstruction.

<a id="sec:claims"></a>

# Claim disposition

**Complete derivation** Withdrawn. The general result is a conditional coherent-sector reconstruction.

**Hilbert structure** Must be emitted as a complex Hilbert space or as a real Hilbert space with a compatible selected complex structure. It is not derived from projection alone.

**Self-adjoint Hamiltonian** Retained when a selected densely defined closed semibounded form or self-adjoint operator and its domain are proved. Bounded pullback preserves closedness on the full preimage domain, but alone supplies neither density nor a reducing operator part.

**Unitary dynamics** Retained as a standard consequence of self-adjointness and Stone’s theorem. Time-dependent propagators remain conditional on their regularity hypotheses.

**Arbitrary Schrodinger models** Retained as exact representability when the target form is inserted. This is not source selection or parameter prediction.

**Noncommutativity** Part of the supplied operator algebra or a separate source theorem. It is not created by an orthogonal projector.

**Born rule** Gleason–Busch gives characterization under probability assumptions. Selected exact Born descent is established only for the canonical binary $`q=79`$ output context. The universal source theorem remains open.

**POVMs and dilations** Standard mathematical representations. MTT must separately source the ancilla, interaction, pointer algebra, and context.

**Time uncertainty** Corrected to an operational clock or Mandelstam–Tamm statement. No universal self-adjoint time operator is claimed.

**Entanglement** The specified common-matrix instrument yields a conditional pair example and a rare-success accuracy test. Projection alone supplies neither its subsystem composition nor its controls.

**Lindblad dynamics** Conditional on an explicit open-system or weak-coupling limit. Not every modal disturbance is Markovian.

**Path-integral language** An alternative or asymptotic representation after the Hamiltonian and action are supplied, not an independent source theorem.

<a id="sec:completion"></a>

# Completion contract

To upgrade the general reconstruction to a selected derivation, one upper source must emit and certify the following rows without empirical replay of the desired answer:

1.  one complex coherent Hilbert space and its state cone;

2.  one noncommutative observable algebra with domains and symmetries;

3.  one self-adjoint Hamiltonian or closed semibounded form, including $`\hbar`$, masses, couplings, and boundary conditions;

4.  a proof that the coherent range reduces the dynamics, or a controlled Schur–Feshbach/residual theorem when it does not;

5.  a clock convention and physical calibration distinct from a compact phase circle unless an explicit relation is proved;

6.  a tensor-product or algebraic composition rule with locality;

7.  selected effects, instruments, record algebras, and apparatus couplings;

8.  a same-source output-measure theorem for the entire allowed context family, including finite-bandwidth and memory error control;

9.  any requested pre-quantum probability semantics or objective-history rule; and

10. a commuting evaluation diagram with held-out predictions and an uncertainty budget.

The canonical $`q=79`$ model instantiates its own Hilbert, state, observable, clock, semigroup, dilation, and instrument rows, including item 8 on one binary context. It does not close this more general all-apparatus and physical-source contract by implication. Conversely, future progress on the upper action, operator naturality, or closure-repair flow could source several earlier rows at once. The contract makes such progress visible without changing the meaning of already closed results.

<a id="sec:discussion"></a>

# Discussion

## What has actually been achieved

MTT can host a mathematically exact coherent-sector reconstruction of nonrelativistic quantum mechanics when the full lower record is supplied and the source/evaluation diagrams commute. The form and compression analysis specifies when the Hamiltonian is genuinely self-adjoint and when coherent evolution is exact. The target-embedding result establishes broad expressiveness while explicitly separating it from prediction.

More importantly, the current selected $`q=79`$ program goes beyond a bare encoding on one measurement domain. It fixes a projector pair, intrinsic rate, recorder unitary, commuting output algebra, and stopped instrument. The resulting first-count law depends only on the preparation’s second moment and has exact trace-form label probabilities. No observed probabilities or free stochastic noise are added. This is a real selected-source achievement, but its domain matters.

## Why the narrower statement is stronger science

The former version appeared stronger because it called many standard theorems MTT derivations. In fact, it made the decisive source question harder to see. The corrected statement is more useful: it identifies which structures are standard consequences, which are MTT-selected in a finite domain, and which remain open.

The distinction also prevents two opposite mistakes. It avoids declaring victory after replaying a target Hamiltonian, and it avoids discarding a genuine finite-domain theorem merely because universality is unfinished. Scientific progress can be exact and important without being global.

## Best next theorem

The immediate mathematical target is not another abstract Gleason argument. It is a same-source extension of the selected recorder theorem. One should enlarge the apparatus class, derive the corresponding output algebra and instrument from the same upper source, and prove second-moment capture descent with explicit control of detector bandwidth and memory. In parallel, a nonlinear closure-repair flow whose linearization emits the Hamiltonian and recorder couplings would move the source boundary further upstream.

# What is the system on the second use?

A completely positive operation for one use specifies what is retained at its output. Iteration with the same operation assumes that this output is sufficient for the next use. If the operation was obtained by preparing a fixed environmental state, evolving and tracing the environment, using it again ordinarily prepares that environment again. Leaving it in place is a different experiment.

The Q79 shift comparison in \[[36](#ref-QMotion),[37](#ref-QMemory)\] makes this difference quantitative. Starting from one line, count its one-step return $`S`$, leakage $`L`$ to other retained lines, and two-step return $`H`$, without renormalizing successes. A stationary trace-nonincreasing restart on the ordinary space requires $`\sqrt H\le S+\sqrt L`$. In the specified damped evolution, final compression alone violates this bound by at least $`11/168`$ when the damping factor is at most $`1/4`$. The evolution on the larger space still composes.

There is a separate question about physical readout. A restricted geometric amplitude need not have the full strain rank of arbitrary Hermitian variations \[[38](#ref-QStrain)\]. And replacing the original particle by a fresh input tests an interaction with the surviving environment, not merely a failure of the restart assumption. Such an experiment would require an identified source, an instrument and a timing law. These are operational distinctions within quantum mechanics, not a violation of the quantum probability rule.

# Can one ordinary count protect a whole quantum state?

Take the ordered particle interaction of \[[36](#ref-QMotion)\] in a different experiment. Keep a single spin and spatial channel with a nonzero exchange $`x`$ between the two left-left arms $`(u,e)`$ and $`(d,n)`$. There is no externally imposed pulse or feedback in this comparison. The scalar stays have coefficient $`-x`$, the switch $`2x`$. The free odd flips are $`Y_i\otimes T_M`$, with the two ordered letters and their adjoints. Assume analytic evolution on a connected interval, constant family coefficients, ordinary incident sheet $`I/\sqrt3`$ on each leg, and the same ordinary return space. Let $`E`$ insert the nine family columns of the first left-left arm. At a fixed cut $`t`$, put
``` math
V_r=U(t,r)E,\quad P_r=V_rV_r^*,\qquad
 \mathcal W=\operatorname{span}_{r}\operatorname{ran} V_r .
```
An open set of earlier $`r`$’s gives the same span by analyticity.

Suppose a fixed completely positive trace-preserving encoding $`\mathcal N`$ into the proposed memory and effects $`0\le D_s\le I`$ there give
``` math
\operatorname{Tr}D_s\mathcal N(P_r/9)
             =\operatorname{Tr}P_s P_r/9
```
for all earlier launches and later readings in open intervals. No ancillary input describing $`r`$ is provided. We claim the encoding admits perfect quantum recovery on $`\mathcal W`$.

#### Positivity.

For each $`s`$, put $`A_s=\mathcal N^*(D_s)`$. Equality of the two linear readings extends analytically in $`r`$ to $`r=s`$. The trace is then saturated, so $`I-A_s`$ kills every column of $`V_s`$. Thus $`A_s=P_s+B_s`$ with $`B_s\ge0`$. Its remaining trace against every $`P_r`$ is zero, so $`B_s`$ kills $`\mathcal W`$. Consequently $`A_s=P_s`$ there. No input physically travels backwards in this step.

#### The family calculation.

Let $`A_i=Y_iY_i^*`$ and on the nine incident columns write
``` math
A=A_u\otimes I+I\otimes A_e,\qquad
 B=A_d\otimes I+I\otimes A_n .
```
A matrix on $`\mathcal W`$ commuting with the later $`P_s`$ commutes with $`P_t`$ and its restriction to the incident columns commutes with $`R(h)=E^*P_{t+h}E`$. In Taylor coefficients,
``` math
[h^2]R=-4x^2 I-\delta A,\qquad
 [h^4]R=C+(2x^2/9) B,\qquad [A,C]=0 ,
```
where $`\delta=\|T_R^*j\|^2>0`$ for the phase letter and $`j=I/\sqrt3`$, using $`R`$ as a letter only in this subscript. Indeed the scalar stay cancels in the survival probability. The losses of order two come from a switch or one odd departure. All closed paths containing only phase flips and scalar exchange entries commute with $`A`$. A down or neutral family square first enters by switching, flipping twice on that leg and switching back. Its amplitude coefficient is $`4x^2\|T_S^*j\|^2/4!`$, with $`\|T_S^*j\|^2=2/3`$. It doubles in the probability. Differentiated couplings cannot shorten that path.

The ranks on the 81 matrix units of the commutator with $`A`$ and of the two stacked commutators with $`A,B`$ are respectively 72 and 80. The finite reductions of \[[39](#ref-RecordedChecks)\] meet these upper bounds: a Hermitian matrix has at least nine commuting directions, and the identity always commutes. Thus $`A`$ has simple spectrum. Its commutant is abelian, so the incident restriction also commutes with $`C`$, then with $`B`$, and is scalar. For small $`h`$ the matrix $`V_{t+h}^*E`$ is invertible. Commutation propagates this same scalar to all ranges $`P_{t+h}E`$, which span $`\mathcal W`$.

#### Recovery.

In an isometric dilation $`L`$ of the encoding on this span, positivity on the range and kernel of $`P_s`$ gives $`(D_s\otimes I)L=LP_s`$. Hence for every environment matrix $`Z`$, $`L^*(I\otimes Z)L`$ commutes with all $`P_s`$. It is scalar. This is the exact error-correction condition \[[40](#ref-RecordedCode)\]: diagonalize the resulting environment state to give mutually orthogonal isometric copies of the input weighted by its eigenvalues. On their ranges read the copy label and apply the inverse isometry. The environment alone carries no distinction between inputs on the occupied span.

The conclusion uses the entire family of times, the same positive encoding and an actual nonzero pair exchange. It is not implied by the single value at $`r=s`$, a classical description unconstrained by quantum effects, or the bare existence of a projection. In particular it starts with the probability law whose origin is at issue in a reconstruction.

# Conclusion

Projection is not quantization, and reconstruction is not selection. Nonrelativistic quantum mechanics requires a complex Hilbert space, state cone, operator algebra, self-adjoint dynamics, clock convention, composition rule, and operational instruments. This revision makes each of these rows explicit and proves the corresponding conditional MTT reconstruction theorem.

The operator-theoretic part is rigorous once its standard hypotheses are met. Closed reducing forms give self-adjoint coherent Hamiltonians; Stone’s theorem gives unitary evolution; and arbitrary target forms can be embedded exactly. That last fact measures expressive capacity, not predictive power. Time is treated through evolution or clock observables, and the valid Mandelstam–Tamm relation replaces an unsupported universal time operator. Gleason and Busch characterize probability assignments but do not source a detector law.

The canonical $`q=79`$ model supplies a selected operational realization, including an exact stopped output measure and second-moment Born descent on one commuting Fock output domain, without fitted probabilities or extra classical noise. The universal apparatus theorem, non-Markov control, pre-quantum probability semantics, and objective actualization remain open. MTT therefore reaches a conditional reconstruction of general nonrelativistic quantum mechanics and an exact selected measurement theorem on one important domain. The projector, stratified-strain, and family compilers explain the remaining physical-source interface; the free net and local formal QME remain positive results without implying an interacting fixed-coupling continuum completion.

# Frozen contextual sources for Version 5

The thirteen contextual imports cited above use the immutable results manifest at commit `f141a20e a23c5c3f f19cc216 1c0e226e 29ade8a7`. Each artifact was read in full, including later refinements in the evolving status source, and its frozen byte hash is recorded in the accompanying review. The local revision audit distinguishes source reading and bounded illustrative checks from independent verification of the source theorems. Current authority determines scope; early packet status headings do not override later proof explanations. The earlier ledger provenance below remains historical provenance for that separately cited row.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The curated strict-upgrade ledger is used only as a corpus-state cross-check that stronger no-knob and universal-source obligations remain open. It does not prove this paper’s Hilbert, Hamiltonian, clock, instrument, or probability statements. The exact canonical q79 binary output-measure theorem is instead cited at its immutable source-proof repository commit and remains restricted to its declared P/Q Fock-output domain.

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

<a id="ref-ReedSimon1972"></a>

\[1\] Michael Reed and Barry Simon. *Methods of Modern Mathematical Physics*. Academic Press, New York, 1972. Four volumes published 1972–1978.

<a id="ref-Kato1995"></a>

\[2\] Tosio Kato. *Perturbation Theory for Linear Operators*. Springer, Berlin, 2nd edition, 1995.

<a id="ref-DaviesLewis1970"></a>

\[3\] E. B. Davies and J. T. Lewis. An operational approach to quantum probability. *Communications in Mathematical Physics*, 17:239–260, 1970.

<a id="ref-MTTFoundation2026"></a>

\[4\] Peter Nero. Modal triplet theory: Foundations. Zenodo, 2026.

<a id="ref-Stone1932"></a>

\[5\] Marshall H. Stone. On one-parameter unitary groups in hilbert space. *Annals of Mathematics*, 33(3):643–648, 1932.

<a id="ref-MandelstamTamm1945"></a>

\[6\] Leonid Mandelstam and Igor Tamm. The uncertainty relation between energy and time in non-relativistic quantum mechanics. *Journal of Physics (USSR)*, 9:249–254, 1945.

<a id="ref-Gleason1957"></a>

\[7\] Andrew M. Gleason. Measures on the closed subspaces of a hilbert space. *Journal of Mathematics and Mechanics*, 6:885–893, 1957.

<a id="ref-Busch2003"></a>

\[8\] Paul Busch. Quantum states and generalized observables: A simple proof of gleason’s theorem. *Physical Review Letters*, 91(12):120403, 2003.

<a id="ref-Naimark1940"></a>

\[9\] Mark A. Naimark. Spectral functions of a symmetric operator. *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya*, 4:277–318, 1940.

<a id="ref-Stinespring1955"></a>

\[10\] W. Forrest Stinespring. Positive functions on $`c^*`$-algebras. *Proceedings of the American Mathematical Society*, 6(2):211–216, 1955.

<a id="ref-Q79Recorder2026"></a>

\[11\] Peter Nero. Canonical q79 fock output measure and second-moment capture descent theorem. MTT QM Source Proof repository, commit 1615da7e1b2c917556fe04a44d073b905644071e, 2026.

<a id="ref-FrozenCanonicalQM"></a>

\[12\] Peter Nero. Canonical q79 quantum model.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_canonical_quantum_model/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-HudsonParthasarathy1984"></a>

\[13\] Robin L. Hudson and Kalyanapuram R. Parthasarathy. Quantum ito’s formula and stochastic evolutions. *Communications in Mathematical Physics*, 93:301–323, 1984.

<a id="ref-Belavkin2005"></a>

\[14\] Viacheslav P. Belavkin. Quantum stochastic calculus and quantum nonlinear filtering. arXiv:math/0512362, 2005.

<a id="ref-AttalPautrat2006"></a>

\[15\] Stephane Attal and Yan Pautrat. From repeated to continuous quantum interactions. *Annales Henri Poincare*, 7(1):59–104, 2006.

<a id="ref-FrozenQMStatus"></a>

\[16\] Peter Nero. Current quantum mechanics and local field source status.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/qm_current_status/artifact.md>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-BornCompanionV3"></a>

\[17\] Peter Nero. Born-Compatible Record Measures and the Classical Concentration Limit: Separate Theorems and Their MTT Interface, 2026. Current manuscript v3, Section 4, September 2026; released concept DOI 10.5281/zenodo.18261841.

<a id="ref-FrozenContinuumConsumer"></a>

\[18\] Peter Nero. Continuum Hessian-to-recorder compiler.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_continuum_recorder_compiler/artifact.json>, 2026.

<a id="ref-LocalityCompanionV2"></a>

\[19\] Peter Nero. Locality, Coherent Alternatives, and Physical Records: An Interpretive Account of Quantum Experiments in Modal Triplet Theory, 2026. Unpublished manuscript v2, Operational data do not force many actual worlds, September 2026.

<a id="ref-FrozenOntologyConsumer"></a>

\[20\] Peter Nero. q79 ontology non-entailment.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_ontology_nonentailment/artifact.json>, 2026.

<a id="ref-GoriniKossakowskiSudarshan1976"></a>

\[21\] Vittorio Gorini, Andrzej Kossakowski, and E. C. G. Sudarshan. Completely positive dynamical semigroups of $`n`$-level systems. *Journal of Mathematical Physics*, 17(5):821–825, 1976.

<a id="ref-Lindblad1976"></a>

\[22\] Goran Lindblad. On the generators of quantum dynamical semigroups. *Communications in Mathematical Physics*, 48:119–130, 1976.

<a id="ref-Davies1974"></a>

\[23\] E. B. Davies. Markovian master equations. *Communications in Mathematical Physics*, 39:91–110, 1974.

<a id="ref-FeynmanHibbs1965"></a>

\[24\] Richard P. Feynman and Albert R. Hibbs. *Quantum Mechanics and Path Integrals*. McGraw–Hill, New York, 1965.

<a id="ref-FrozenProjectiveHYM"></a>

\[25\] Peter Nero. Projective HYM realization and operator naturality.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_projective_hym_naturality/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenCech"></a>

\[26\] Peter Nero. Cech projector and connection compiler.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_cech_projector_compiler/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenStrain"></a>

\[27\] Peter Nero. Spectral strain and shorted Hessian.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_spectral_strain_hessian/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenSupport"></a>

\[28\] Peter Nero. Support-stratified strain reduction.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_support_stratified_strain/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenMonodromy"></a>

\[29\] Peter Nero. Monodromy and Reynolds descent.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_monodromy_reynolds_descent/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenC4"></a>

\[30\] Peter Nero. Shared-root order-four symbol promotion.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_shared_root_c4_promotion/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenFM"></a>

\[31\] Peter Nero. Fourier–Mukai and HYM dependency compression.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_fm_hym_dependency_compression/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenFamily"></a>

\[32\] Peter Nero. Family source and operator dependency cutset.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_family_source_cutset/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenDirac"></a>

\[33\] Peter Nero. Selected q79 free Dirac CAR net.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_free_dirac_car_net/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenQME"></a>

\[34\] Peter Nero. Local q79 quantum master equation.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_local_qme/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-FrozenCstar"></a>

\[35\] Peter Nero. Free C-star positivity and fixed-coupling nonpromotion.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_free_cstar_nonpromotion/artifact.json>, 2026. Frozen contextual source, manifest f141a20ea23c5c3ff19cc2161c0e226e29ade8a7.

<a id="ref-QMotion"></a>

\[36\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468>.

<a id="ref-QMemory"></a>

\[37\] P. Nero, *Modal Triplet Theory and History-Dependent Stochastic Processes: Fixed-State Indivisibility, Markov Order, and the Quantum Boundary*, Zenodo, version 7 (2026). <https://doi.org/10.5281/zenodo.18254862>.

<a id="ref-QStrain"></a>

\[38\] P. Nero, *Closure-Strain Geometry: Local Normal Forms and Conditional Matter Encodings*, Zenodo, version 11 (2026). <https://doi.org/10.5281/zenodo.19535510>.

<a id="ref-RecordedChecks"></a>

\[39\] P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>.

<a id="ref-RecordedCode"></a>

\[40\] E. Knill and R. Laflamme, *Theory of quantum error-correcting codes*, Phys. Rev. A 55, 900 (1997). <https://doi.org/10.1103/PhysRevA.55.900>.
