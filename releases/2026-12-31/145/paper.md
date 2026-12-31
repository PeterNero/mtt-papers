---
abstract: |
  A calculation can preserve a quantity while changing the space on which the quantity is interpreted. This is the central verification problem in connecting projected dynamics, recursive comparisons and the Q79 construction. We present an atlas that links claims in a dated manuscript collection to named Lean declarations, their hypotheses and the mathematical inputs that still require separate justification. Three examples illustrate the distinction. A fixed projected step yields recurrence under invariance. A three-phase stationarity test selects a cubic only for a specified class of variations. A reduced Q79 energy can remain matched while 77 complex extension directions disappear. These examples give concrete checks for a proposed physical completion. After resolving three naming collisions, we imported 2,890 modules together using cached dependencies. The axiom check found only the three permitted Lean axioms. A separate set of proofs distinguishes a charged response from a neutral test of the same motion. Two separate inventories, of 503 and 282 individually checked modules, distinguish material response bounds and reconstruction from terminal counts from their experimental inputs. In particular we explain which dimension tests are arithmetic and which require a separate proof of reachability.
current_version: "0.6"
date: 31 December 2026
generated_from_main_tex_sha256: 09259d61f4b895afdcc0b8976991570e7d8bf5e195921ae911987e0acfe9648c
paper_id: lean-companion
release_state: edition
title: "Machine-Verified Foundations of Modal Triplet Theory: From Recursive Fixed Points to the Q79 Construction and Its Physical Completion Conditions"
author:
- Peter Nero
---

Machine-Verified Foundations of
Modal Triplet Theory

From Recursive Fixed Points to the Q79 Construction
and Its Physical Completion Conditions

Peter Nero Preprint 0.6, 31 December 2026

# Revision note: Version 0.6

**Supersedes.** Version 0.5.

**Reason.** The reconstruction from terminal probabilities involves arithmetic, matrix certificates and assumptions on the experiments.

**Resolution.** Give an example from each layer and register the individual and combined checks for the four new proof groups.

**Retained content.** The historical manuscript atlas, the cached combined import and the separate earlier inventory keep their original scopes.

**Remaining boundary.** No new single combined import, complete formal inverse theorem or physical identification is asserted.

# What has been verified?

Take a positive time step, evolve a coherent state and project it back. Even if the projected state agrees with the original, information may have been lost. The same issue arises later when a phase is read through a detector or an energy is evaluated after reducing the fields. In each case one must state what is being preserved, which changes are permitted and which hypotheses the model supplies.

The companion addresses this question at the level of individual claims. For example, entry `C0301` links the projected-step proposition in Fixed Points II to eight Lean declarations. One of them uses only a set and two maps. Others use an energy identity or spectral data. A reader checking a proposed application can distinguish these requirements without importing the entire physical interpretation of Paper II.

The edition register contains 144 entries approved for release and one archive-only reference. This working paper accompanies that selection. It has its own review status. The atlas identifiers used below refer to the enclosed snapshot.

# Three kinds of dependency

Let $`C`$ be a set of manuscript entries, $`D`$ a set of Lean declarations and $`M`$ a set of modules. For $`c\in C`$, let $`A(c)\subset D`$ denote the declarations cited by the correspondence table. For each declaration take directed edges to the local constants occurring in its type or body. Module imports form a separate graph on $`M`$. A proof can import a large library while using a small fraction of it.

For a declaration $`d`$, the review set for the recorded proof is
``` math
I(d)=\{c\in C\mid d\in\operatorname{Reach}(A(c))\}.
```
Reachability includes paths of length zero. Starting at $`d`$, traversing the reversed edges and collecting the entries citing visited declarations yields exactly $`I(d)`$. Reversing a finite path proves both inclusions. This gives a review procedure for a changed lemma. Membership establishes use in the recorded derivation. Another derivation could avoid the lemma.

## Which entries carry a proof claim?

<div class="center">

| Source layer | Rows | Interpretation |
|:---|---:|:---|
| Earlier statement table | 744 | 742 core arguments and two related-only entries |
| Passages and extracts | 33 | Context and supporting arguments, including two entries without Lean links |
| Additional statement blocks | 10 | Two section mappings, one partial argument and seven written arguments |
| Q79 topic entries | 2 | Indexes into the transport and defect analyses |

</div>

The earlier 744 statements occur in 125 papers. They give 5,581 links before combining identical targets across entries. We also include the passages and extracts when computing the prior proof graph. A core label means that the central argument has a correspondence under the listed assumptions. It gives no automatic certificate of the application. In particular `C0456` leaves the selection of an EPRL/FK amplitude open, and `C0537` leaves the physical source of the proposed measures open.

The extraction rule recognizes explicit theorem, lemma, proposition and corollary environments. It misses mathematics written in running text. The Q79 entries address an important instance of that limitation. The atlas separately indexes 305 research results assigned to 15 manuscript owners. Their evidence tiers remain those of the source register. An assignment never enters the proof graph as an axiom.

# From projected recurrence to equilibrium

The first example joins Papers I, II and VI . Write $`S=\Phi_\tau`$ for a step of a forward semigroup and let $`C`$ be a coherent set. For $`x\in C`$, assume $`P|_C=\mathrm{id}`$, $`S(C)\subseteq C`$ and $`P(Sx)=x`$. Then $`Sx=P(Sx)=x`$. This is the content of `timeStep_fixed_of_projected_fixed` in `FixedPoints.ProjectedEquilibrium`. If $`C=\{0\}`$, $`P`$ is the constant zero map and $`Sx=x+1`$, the projected equation holds at zero while recurrence fails. The missing hypothesis is invariance.

A full rotation of a circle gives recurrence without stationarity. To exclude this possibility, one route in `C0277` and `C0301` takes $`\tau>0`$, an orbit $`u(s)=\Phi_s x`$, a velocity $`v`$ and an energy identity
``` math
E(u(\tau))+c\int_0^\tau \|v(s)\|^2\,ds=E(x),\qquad c>0.
```
Recurrence makes the integral zero. With the stated measurability and integrability, $`v=0`$ almost everywhere. If every prefix satisfies the displacement identity $`u(t)-x=\int_0^t v(s)\,ds`$, then the orbit is constant on the interval. The semigroup law propagates this conclusion. A pointwise equation involving an unbounded generator still needs domain membership. The atlas separates the absolutely continuous argument in `AcReturn` from the mild-flow results in `MildFlow`.

## Where a change would propagate

In the earlier proof trace the set $`I(d)`$ for the set-theoretic lemma above has exactly six entries. They are `C0135`, `C0301`, `C0305`, `C0488`, `C0747` and `C0750`. The last two are passages in Paper VI. The absolutely continuous route in `C0277` does not use this particular declaration. Identical mathematical ideas need not have identical formal dependencies.

A small fragment from Paper II shows the entire use of invariance.

      (hP (step x) (hinv hx)).symm.trans hfixed

Here `hinv hx` places the new point in the sector. The identity `hP` can then be applied there. No differentiability or energy assumption occurs in this step.

The six foundational papers contribute 60 statement rows and four passages. Paper III separates deterministic and stochastic stability. Paper IV distinguishes first exit from selection. Paper V distinguishes covariance from propagation. Paper VI tests locality and the assumptions needed for a mediator. The proof trace checks the order of explicitly named paper dependencies. Unlabelled shared lemmas and the physical reading still require inspection.

# What an angular variation can select

Consider three complex marks $`s_j`$ with $`|s_j|\leq1`$, indexed modulo three. On edge $`j`$ use the supplied kinetic comparison or the binary log-determinant gap with fixed strictly positive weights summing to one. Fix the surviving fractions $`0<d_j\leq1`$. For these comparisons the dependence on the phases is through
``` math
\operatorname{Re}(s_j s_{j+1}^{\,2})
```
with positive derivative in this real argument. The kinetic comparison uses squared Hilbert–Schmidt distance between positive square roots. The two comparisons may be tested separately or chosen edge by edge .

Let $`b_j`$ be the derivative of edge $`j`$ with respect to the angle at its earlier mark. The later angle contributes twice this derivative. Independent variation of all three angles gives $`b_j+2b_{j-1}=0`$. After one circuit $`b_j=-8b_j`$, so all three vanish. Equivalently all three products are real. This is the test in `C0781`, with `MTT.CircuitRecord.allEdges` and `commonCriterion`.

Now evaluate this test on the periodic profile
``` math
s_{j+1}=\rho s_j+\omega^{j+1},\qquad
 s_j=\frac{\omega^j}{1-\rho\bar\omega},\qquad
 \omega=e^{2\pi i/3},\quad 0<\rho<1.
```
The common imaginary part is
``` math
\frac{\operatorname{Im}(\omega)(\rho^3+3\rho^2-1)}
                  {(1+\rho+\rho^2)^3}.
```
The cubic is strictly increasing on this interval and changes sign. It selects a unique value for this test. If the drive and $`\rho`$ are held fixed throughout the variation, the difference of two periodic solutions obeys $`h_0=\rho^3 h_0`$. The profile is then unique already. A phase allowed to move against the reference gives a further alternative. These are different variational questions.

## A diagnostic for the observable

For the specified matrices, conjugation by $`S=\operatorname{diag}(-1,1,1)`$ takes $`Y(z)-H(w)`$ to $`-[Y(z)-H(-w)]`$. Unitary invariance and invariance under an overall sign give equal trace norms. Yet the real part of $`wz^2`$ changes sign. Ordinary quantum trace distance cannot replace the square-root cost in this argument. The matrix identity is a written check in the selected editions.

# One recorded event and two competing times

A successful angular test does not determine the number of recorded operations. In the trial family of the Proto-Spinor manuscript , choose an earlier orbit mark, permit a wait before translation and require the final state to be fixed by the specified readout. The survival factor is $`d=448^{-t}`$, including the erased limit $`d=0`$. The available counts include zero and repetitions. The repeated translation and the idempotent readout play different roles.

The section evidence in `C0787` compares the blank, the full previous mark and the interior optimum. Put $`w=s_j`$, $`z=s_{j+1}`$, $`h=|w|=|z|`$, $`a=h^2/2`$, $`k=\sqrt{2+2\sqrt{1-a}}`$, $`A=2+k`$ and $`C=-2\operatorname{Re}(wz^2)/(h k^2 A)`$. The surviving fraction is
``` math
d_*=\frac{4AC}{h(A^2+C^2)}\in(0,1).
```
The selected trial uses one translation with the previous mark. The comparison is strict against erasure, which itself beats the full unattenuated mark. The declarations `admissibleCounts` and `finiteAttainment` separate the optimization over trial outputs from the existence of the corresponding finite delay.

A stronger restriction illustrates why the qualification matters. Suppose the attenuation at the stationary cubic must use that same interval, with $`\rho=e^{-6t}`$. The resulting surviving fraction exceeds $`3/8`$. In this regime an erasing count is cheaper than one translation. The separate `sameInterval` test prevents identifying the two times solely because both occur on one circuit.

## What the comparison leaves to the physical action

The distinction is experimentally consequential. A fixed projection repeated twice is indistinguishable from that projection applied once. A translated operation followed by a prescribed readout can lose the signal on repetition. Deriving an event count from the second calculation requires a reason to admit that operation, a preparation and a time convention. The cubic alone supplies none of these.

The same discipline applies to the log-determinant comparison. Entry `C0778` points to `RCC.selection` for the scalar interval step. The extension to noncommuting Hermitian matrices is separate. Entries `C0779` and `C0780` retain the written grid-error and curvature arguments. A common angular ordering does not fix a gravitational coefficient.

# Matched energy and transport in Q79

The split Q79 example tests a stronger inference. Suppose a smooth instanton and torsion match in the compact constant-profile reduction has been supplied, with the signed differential Bianchi identity. Use the specified split representative and local character chart. For uniform central shifts $`x,y`$, the dimension of the complex extension space is
``` math
\dim N(x,y)=15+24\,{\bf1}_{x=-2y}
                  +28\,{\bf1}_{y=-2x}+25\,{\bf1}_{x=y}.
```
The three indicators total 77 at the origin. The finite count uses the stated bundle decompositions and the supplied on- and off-diagonal cohomology rules. These geometric inputs must be checked in their own setting.

On the matched path take $`x=t`$, $`z=\sqrt{1+2t^2}`$, $`y=z-1`$. The signed source change and the cylinder transgression have the common factor $`z^2-1-2t^2`$, which vanishes. For $`0<|t|<1/2`$ one has $`0<y\leq t^2`$, so $`2y<|t|`$. None of the indicator equalities survives. The extension dimension falls from 92 to 15. Including the persistent diagonal of dimension 19 takes the total from 111 to 34.

The local finite complex resolves the loss more finely. For $`s=2t/(z+1)`$, $`y=ts`$, its lower differential has determinant in the specified bases
``` math
t^{49}(-1-2s)^{24}(2-2s)^{25}.
```
The coefficient after removing $`t^{49}`$ tends to $`2^{25}`$. The other 28 lost directions come from the upper entry. The lower determinant order and the full dimension change measure different effects. Entry `C0788` links the finite results including `matchedJump`, `order49` and `leading49` in `MTT.LinkTransport`.

## Which coefficient moves?

Entry `C0789` indexes the companion reduction. For fixed paired coefficient $`P L^3`$, zero moment coupling, positive Dolbeault and composition penalties and a nonzero composition target, the written reduction bounds the relaxed local infimum above and below by positive multiples of $`t^4`$. The bounds give neither a quadratic mass nor an exact quartic coefficient. Transporting $`L^3`$ with the odd connection at no further cost preserves the zero family. A separately admissible flat even shift $`x\ne0,y=0`$ still loses 77 directions. Thus the action must specify the allowed transport and the states to be preserved.

# Reproducing the audit

The project has two distinct checks. A file can compile with its own imports while two such files use the same name for different declarations. A single Lean environment tests whether the modules can be used together.

<div class="center">

| Inventory | Count | Scope |
|:---|---:|:---|
| Source files | 2,932 | Original isolated compilation, including standalone audits |
| Local import edges | 5,128 | Acyclic, with external imports separated |
| Combined modules | 2,890 | Repaired import using cached dependencies |
| Declaration records | 48,981 | Includes generated declarations |
| Local references | 313,545 | Type and body occurrences, before deduplication |

</div>

**Declaration names.** All individual compilations completed. The combined import stopped because two modules defined `MTT.Alignment.flipTrace`. A review found two further collisions, `traceWeight` and `weightedExchange`. We renamed the three continuation declarations and their uses. The mathematical statements were unchanged up to renaming.

**Verification scope.** We compiled the three edited files and ran the unchanged `Union.lean` check with local cached dependencies. The module list matched exactly. The axiom traversal reached 139,994 constants and reported only `propext`, `Quot.sound` and `Classical.choice`. The cache included the earlier object for `ExternalChoice`, which imports a renamed module.

**How to read the counts.** The original atlas records 33,295 earlier proof edges and 215,496 resolved cached edges. Its counting rules differ from the raw references above. None of these counts measures the number of physical claims proved. The 36 additional proofs in Sections 8 and 9 have their own checks outside the combined import.

Run `python -B verify.py` in the review package to check the source inventory, module list and saved evidence. The accompanying instructions give the separate clean rebuild procedure.

# Can an invisible difference return?

The private revision of *Recursive Closure Consistency* (0.7, Sections 6.5 and 9) distinguishes two experiments. A comparison can obey the same regrouping rule whether an intervening operation resets the state or retains it. The difference becomes observable only if a common later probe distinguishes histories with the same first reading.

Let $`B:\mathbb C^7\to\mathbb C^9`$ be an isometry and let $`J=J^*`$ satisfy $`J^3=J`$, $`\dim\ker J=5`$ and $`B^*JB=0`$. Suppose the two updates differ by $`T_x-T_z=\delta J`$ with $`\delta\ne0`$. At one step their compressions coincide. With the same intervening map $`K`$ in every history, the contrast between repeating and switching is
``` math
B^*(T_x-T_z)K(T_x-T_z)B=\delta^2 U^*KU,\qquad U=JB .
```
The image of $`U`$ lies in the two-dimensional readout kernel. Rank-nullity forces it to fill that kernel. With $`K=I`$, the normalized contrast is a rank-two orthogonal projector. Any fixed linear realization matching the empty, one-step and two-step maps needs at least nine coordinates. The original model attains nine. Resetting with $`BB^*`$ gives zero contrast and seven coordinates suffice.

**Which interventions preserve the return?** A lower bound $`\langle Ky,y\rangle\ge c\|y\|^2`$ with $`c>0`$ on the range of $`U`$ suffices for $`\ker(U^*KU)=\ker U`$. An invertible swap can instead move both directions out of that range and erase the reading. The bound for a finite exponential repair is a spectral input. Whether the action supplies this repair and gives access to all seven inputs and outputs remains open.

**Lean evidence.** In namespace `RCC06`, see `rankTwo`, `symmetric`, `atLeastNine`, `detectable`, `positiveKernel` and `swapErases`. The atlas records the premises of each statement. The displayed operators come from the paper’s linear model. A nonlinear controller or a scalar intensity experiment falls outside the dimension argument.

# What changes the curvature coefficient?

For $`a=3\mu^2>0`$ let $`J_0=2a\log2`$. The earlier Lean gap sums to $`2J_0`$ and its spin normalization divides by $`96\pi^2`$. The manuscript divides $`J_0`$ by $`48\pi^2`$. Both give $`C_4=\mu^2\log2/(8\pi^2)`$.

In the separate real gauge comparison, the following coefficients multiply $`\int R\,dV`$ in units of $`C_4`$ as the axis mixing $`u`$ decreases to zero.

<div class="center">

| Tangent choice         | Normalized overlap | Gauge comparison |
|:-----------------------|:------------------:|:----------------:|
| Four independent links |      $`1/4`$       |      $`0`$       |
| Two inverse links      |      $`-1/4`$      |     $`-1/2`$     |

</div>

For fixed $`0<u<1/2`$ and no extra stiffness, multiply every entry by
``` math
\eta(u)=1+\frac{u\log u+(1-u)\log(1-u)}{\log 2},\qquad 0<\eta(u)<1 .
```
Thus mixing changes the magnitude and preserves the sign. The columns use alternative measures. The gauge calculation already includes the ghost. A factor common to all unnormalized weights at a fixed metric cancels in the conditional probabilities but can shift the curvature term in the effective action.

**Limits of the variation argument.** For positive times let $`T(v)=v\,\partial_u F(0,v)`$, where here $`u`$ parametrizes a metric variation. Given $`|T(v)-k|\le C\min(v,1)`$ and an integrable weight $`f`$, dominated convergence gives $`\int T(t/s^2)f(t)\,dt\to k\int f(t)\,dt`$ for measurable integrands. This step requires the differentiated heat bound. The geometric identification of $`k`$, differentiation under the integral and the physical choice of fields remain separate obligations.

**Lean evidence.** See `normalization`, `finiteRatio`, `regularizedTable`, `normalize`, `projectedMoment` and `derivativeLimit`. The 36 new proofs in four files use the pinned dependencies. They supplement the original inventory and have a separate verification record.

# Two tests of the same motion

Consider a detector whose response is nonzero at the reference state. Does it follow that it detects small changes to first order? The question has a negative answer even when there is no freedom to choose the relative normalization of the two arms. There is also a second experiment that resolves this ambiguity.

## The common preparation

Use complex $`3`$ by $`3`$ matrices with Hilbert–Schmidt inner product, linear on the right, and $`T_M u=(Mu+uM)/2`$. The two fixed matrices are
``` math
R=\begin{pmatrix}0&0&1\\1&1&0\\0&0&1\end{pmatrix},\qquad
 S=\operatorname{diag}(0,(1+i\sqrt3)/2,(1-i\sqrt3)/2).
```
Move the two retained grades together. With zero-based indices set
``` math
m=(E_{01}+E_{10}+E_{02}+E_{20})/2,\qquad
 v(t)=(I/\sqrt3+t m)/\sqrt{1+t^2}.
```
Write $`P=1-vv^*`$ for the orthogonal projection in matrix space, $`L_M=P T_M P`$, and set
``` math
W_M(r)=P(r+L_ML_M^*)^{-1}P,\qquad U_M(r)=W_M(r)T_M v.
```
We compare two spin-reduced coefficients at positive incoming squared parameter $`q`$ and second squared parameter one:
``` math
F=\tfrac12\operatorname{Re}\big(\langle U_R(1),U_S(q)\rangle^2\big),\qquad
 H=\langle U_S(q), W_R(1)U_S(q)\rangle .
```
The first uses two lines with the stated Pauli contraction. The second uses two ordered insertions on one line after subtracting ordinary sequential propagation. In particular $`P T_R T_R^*P`$ cannot replace $`L_RL_R^*`$: it leaves an intermediate contribution through $`v`$. These are two tests, not two terms added to one current.

## A nonzero signal with zero derivative

In `WeakReturn`, `blind_exactly` gives a zero first variation of the specified charged response, with nonzero fixed coupling, exactly at
``` math
q_*=\frac{2534393}{10418228}.
```
The central signal there is nonzero. In `NeutralMotion`, `neutral_inverse` identifies the variational response with the projected inverse. For $`a=U_S(q)`$ the optimized expression is
``` math
2\operatorname{Re}\langle a,y\rangle-\|y\|^2-\|T_R^*y-bv\|^2,
 \quad y\perp v,\quad b\in\mathbb C.
```
For $`s\perp v`$ and $`\lambda\in\mathbb C`$ the upper bound is $`\|a-T_Rs-\lambda v\|^2+\|s\|^2`$. Subtracting the expression from this bound leaves
``` math
\|a-T_Rs-\lambda v-y\|^2+\|T_R^*y-bv-s\|^2.
```
The exact columns solve the two equations at the centre. Projecting the columns into the moving spaces makes the derivative of this gap zero there. This differentiates the value without requiring a differentiable choice of optimizers.

With $`D=9q^2+7q+1`$ the result of `neutral_derivative` is
``` math
H'(0)=-\frac{36\sqrt3(q+1)(1670034249q^2+1130974430q+137980581)}
 {2581216525(4q+1)D^2}<0 .
```
Thus `charged_blind_neutral_live` detects the change at $`q_*`$ by the second experiment. For a finite sum with constant nonnegative early weights and the specified post-clock readouts, `only_late` gives zero derivative precisely when all early weights vanish. Changing the preparation can defeat this inference: `frozen_case` tests a fixed external state. There is no claim that the action excites $`m`$ or that it is tangent to every permissible constraint.

## What the records cover

<div class="center">

| Extension records | Files excluding audits | Declaration records | Audits |
|:------------------|-----------------------:|--------------------:|-------:|
| `WeakReturn`      |                     24 |                 381 |      1 |
| `NeutralMotion`   |                      9 |                 123 |      1 |
| Other extensions  |                    663 |               8,899 |     20 |
| Local totals      |                    696 |               9,403 |     22 |

</div>

Each local count excludes earlier imported modules. In particular the 623 and 647 earlier modules used in the two displayed audits are not extra new files. The corresponding records contain 137 and 47 named axiom checks. The numbers in this table sum the entries of separate receipts; they do not enlarge the combined import in Section 7. Checking the recorded source hashes and reference lists is not recompiling the proofs.

For general positive second parameter $`z`$, two independent symbolic calculations compare the two derivatives. They find a strict sign for $`F'-cH'`$ at $`c=1/2,6`$ after matching the same preparation and parameters. The Lean result `joint_separation` takes pointwise inequalities as hypotheses and proves the finite-sum consequence. It does not certify the polynomial expansion for all $`z`$. Spin, spatial support, the physical choice of external states and the timing of the final readout are separate inputs.

# How far does a formal response bound reach?

A calculation in asks whether changing a frame can conceal the effect of a geometric displacement on a later particle. The question has three parts: produce a concrete matrix witness, prove an implication from its pairings and show that the particle experiments realize the maps. A formal check of the second part is not a shortcut through the other two.

#### Counting rule for the separate inventory.

The Full Q79 supplement to this comparison contains 29 groups, 503 individually checked Lean modules and 3,319 distinct named theorem checks. The inputs are the source files, individual compiler receipts and axiom reports, checked against each other with Lean 4.27.0-rc1 as the recorded toolchain. Only the three axioms listed above occur. The inventory counts requested theorem checks, not all auxiliary declarations. These counts are not added to the 2,890-module cached import. The audit of the saved records is not a combined compilation of this new set.

#### What a witness buys.

In the namespace `MTT.MaterialTransport`, write $`D`$ for a derivative with the specified tangent metric absorbed and $`U`$ for the corresponding dual witness. The declarations `short_vertex_signed` and `short_vertex_forward` check respectively
``` math
\begin{array}{c|c|c}
 \langle U,D\rangle & \|U\|^2 & \text{consequence}\\\hline
 52&4950&\|D\|^2\ge1352/2475\\
 26&1368&\|D\|^2\ge169/342 .
 \end{array}
```
The proof is Cauchy–Schwarz. The difficult identification is what the two numbers in each row mean. Products of the marked links must give the first pairing independently of the allowed simultaneous rotation. The metric on the four relative directions fixes the second. The matrix calculations and attainment test are given separately in . Replacing the metric or extending the class of products can invalidate the inputs without disturbing the formal proof.

Another example is `phase_vertex_kept`. If the two normalized readings have values $`79(-1+2b)`$ and $`79(-1-2b)`$, their sum is $`-158`$ and they cannot both vanish. The opposite signs, common $`b`$, calibration and availability of the motion have to be justified before using the lemma. It is not a theorem that two different particles share a material connection.

#### Reciprocity.

The declaration `short_vertex_reciprocal` uses spanning response covectors, a nonzero map, adjointness of the two couplings and positivity of the inverse kinetic response. The algebraic obstruction to silence uses the pairing of a nonzero force with that response. Actual release of the first particle, availability of fresh inputs, frequency separation and the spatial transfer are additional arguments. The counterexample with locally constant matter on a moving slice shows why those qualifications matter.

In the scalar question , the distinction is similar. In `MTT.ElectroweakOrigin` the declaration `profile_cap` checks a scalar inequality about sector shares. Neither the physical selection of a trace nor a measured family spectrum is proved by that inequality.

#### Inventory identity.

At revision `930d00e71915` the list of checks is in . Its SHA-256, in two consecutive halves with LF line endings in the file, is

<div class="center">

3d5009b957267f89135d3ff754899896
dfa96851f5f5349abda4b2e06748e938

</div>

For a holder of the source tree, `python -B extensions/FullQ79v11/verify.py` with `--original` checks the saved evidence for each group. The public calculation examples accompanying can be run separately and are not substitutes for Lean builds.

# How many states does a last encounter distinguish?

A calculation in Full Q79  follows one target while other particles visit it. Only a terminal probability is observed. Rows specify earlier visits and columns specify possible continuations. The issue is whether distinct histories require distinct future descriptions. Two examples show where machine verification enters.

#### What can be lost at an intermediate cut?

In consider elements of an associative ring, with placement $`e`$, readout $`d`$, insertion $`f`$, intermediate propagation $`y`$ and a proposed intervening operation $`b`$. Put $`g=y-yebdy`$. The checks `hidden_excursion` and `omitted_iff` give
``` math
dzfyfxe - (dzfye)b(dyfxe)=dzfgfxe .
```
Thus the comparison needs the vanishing of the right side, not of the entire middle operator. This computation uses no commutation of the factors. One must still obtain them from the physical experiment, including any contribution to a coincident insertion.

#### What can be recovered from rank?

For two full Hermitian blocks of sizes $`a,b`$, the real dimension before fixing trace is $`a^2+b^2`$. Suppose a minimal realization of precisely that form has the probability rank established by the separate calculation. In `MTT.BeforeRecord.Labels`, `quarkSquares` and `leptonSquares` yield
``` math
\begin{aligned}
 a^2+b^2=5832 &\ \Longrightarrow\ (a,b)=(54,54),\\
 a^2+b^2=4941 &\ \Longrightarrow\ (a,b)=(54,45)
                           \ \text{or}\ (45,54).
 \end{aligned}
```
Indeed a sum of two squares divisible by three has both entries divisible by three. Dividing twice reduces the right sides to $`72`$ and $`61`$, with just the indicated possibilities. In `MTT.BeforeRecord.SpatialRank`, `rankOnPassive` also locates the ranks between consecutive squares. These statements do not assert that every realization has two full blocks. Nor do they identify the smaller block with a species from arithmetic alone.

For the converse direction one needs the two spans, of states that can be prepared and effects that can be read, and a nondegenerate pairing between them. The proof in  uses the actual profiles, schedules, the generators on the two corners, and continuation to small positive durations. The finite calculations in  test matrix ingredients of that proof. A number of available matrix entries, on its own, would only give an upper bound. The numerical choice of the family profiles has the separate status explained in .

#### The four new proof groups.

This is an inventory of requested, distinct named checks within the new set, not a count of theorems about nature.

<div class="center">

| Group                         | Files | Named checks | Combined checks |
|:------------------------------|------:|-------------:|----------------:|
| Recursive gauge               |    33 |          226 |               0 |
| Shared transport and currents |    89 |          482 |               4 |
| Weak transfer                 |    19 |          134 |               1 |
| Before the record             |   141 |          658 |              12 |
| Total                         |   282 |        1,500 |              17 |

</div>

The last column counts separate combined compiler receipts covering 249 of the individual files. It does not supply another 249 files or one combined import. The 282 individual checks use Lean 4.27.0-rc1, cached Mathlib, automatic implicit parameters disabled and warnings as errors. Only the three axioms listed above occur in the recorded checks. In the proof repository, has SHA-256 with line feeds

<div class="center">

5732fe8bfba238f76a80e4579b37c30b
eaf84926fdf00ecaa00ace3ee833b611

</div>

The command `python -B extensions/FullQ79v12/verify.py` with `--original` verifies the individual records and the indexed inputs. It does not recompile the historical foundation or certify that the action supplies all these tests.

# What would complete the argument?

A proposed completion must specify which mathematical objects survive the descent from common geometry to measured quantities. The examples identify three decisions that can be investigated independently.

**Return.** Give an invariant sector for the actual evolution. Supply a dissipative identity and the trajectory regularity needed to recover displacement. If an operator equation is claimed, verify its domain.

**Observation.** Derive the permitted variation and the readout from a single action. In particular, specify whether the drive can vary and whether the recording delay is tied to the relaxation time. The two timing choices above lead to different preferred counts with the same comparison formula.

**Transport.** Specify the required cohomology and its comparison maps. Test that they take closed representatives to closed representatives and boundaries to boundaries. Check the physical trace and global matching on the selected Q79 spectral surface independently. Equality of reduced energies by itself leaves room for dimension loss.

These are testable mathematical conditions on a proposed construction. The present results do not settle the global Q79 lift, identify a physical matter spectrum or derive the observed gravitational response. The companion provides a way to locate which argument would change if one of these conditions were resolved.

# Source and version note

Version 0.3 was a preliminary preprint of the repaired cached import. Version 0.4 added separate extension records. Version 0.5 distinguishes the later individual checks from the historical combined import. Version 0.6 gives a separate account of the particle and return tests. The atlas and its edition list are historical: a later manuscript does not acquire a proof simply by keeping its title.

<div class="thebibliography">

9 P. Nero. *Modal Triplet Theory, selected editions*. Register of 21 December 2026. Companion data file `editions.tsv`. P. Nero. *Fixed Points I–VI*. Selected versions 10, 9, 9, 8, 10 and 10, respectively. See entries `C0277`, `C0301` and `C0747`–`C0750`. P. Nero. *Recursive Closure Consistency in Modal Triplet Theory*. Version 0.4, Section 8 and its subsections. P. Nero. *The Proto-Spinor*. Version 13, Section 10.3. P. Nero. *The Q79 Construction in Modal Triplet Theory*. Manuscript 4, Sections 4.1–4.2. P. Nero. *MTT Lean verification materials*. Source snapshot, alignment trace and supplement audits in the accompanying reproduction package. P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468> P. Nero, *From Modal Triplet Theory to a Standard-Model Sector Exact Finite Structure, Profile-Level Equivalence, and the No-Knob Boundary*, Zenodo, version 13 (2026). <https://doi.org/10.5281/zenodo.16950516> P. Nero, *Closure Geometry and a Regime-Local Ten-Dimensional Action Ansatz*, Zenodo, version 13 (2026). <https://doi.org/10.5281/zenodo.19535591> P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>

</div>
