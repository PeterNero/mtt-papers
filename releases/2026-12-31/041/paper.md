---
abstract: |
  We report the current MTT gauge, Hermitian Yang–Mills (HYM), threshold, and axion execution. The selected gauge profile is transported by SMDR v1.3 to $`Q=M_t`$ and enters an eight-row positive-definite precision object; embedded renormalized-Standard-Model equivalence closes at the adopted one-shared-physical-primitive/profile standard. Native bundle automorphisms give the faithful gauge group $`(SU(3)\times SU(2)\times U(1))/\mathbb Z_6`$, while the selected finite gauge/ghost spectrum source closes 10/10 with zero continuous parameters. The Higgs heat trace differs from the family trace despite equal logarithmic moments. Its one gauge direction cannot set both measured ratios. On the selected $`q79/F/m1`$ rank-two bundle, the literal Cech–HYM witness closes through finite cocycle and continuum-tail certificates. The internal $`K_{\mathrm{threshold}}`$ response ledger also closes, but physical threshold and mass-scheme values remain profile data. Strong CP remains open because the complete $`E_6`$ color anomaly cancels and no selected flux/threshold axion-current map supplies the required nonzero low-energy effective anomaly. The calibrated gauge comparison is consistent with the adopted profile but rejects the tested direct common normalization of the Higgs and colour terms. An additional identification of the gauge insertion with a conserved particle density fails two necessary tests on the supplied data.
current_version: "v8"
date: 31 December 2026
generated_from_main_tex_sha256: 2b9edc5f81a636c52c0b481705ce0ceebc6ce855690da82bbb9136b0cfc31451
paper_id: execution-of-modal-triplet-theory-i-gauge-hym-threshold-abc17efc
release_state: edition
title: "Execution of Modal Triplet Theory I: Gauge, HYM, Threshold, and Axion Status after Profile-Standard SM Closure"
author:
- Peter Nero
---

# Revision note: Version 8

**Supersedes.** Version 7.

**Reason.** The bosonic insertion and a conserved particle form enter different equations.

**Resolution.** Test an additional identification in the charged blocks before and during motion.

**Retained content.** The calibrated gauge targets, gauge quotient and HYM scope are retained.

**Remaining boundary.** The test assumes unchanged odd dynamics. It is not a failure of a bosonic insertion used only in its stated role.

# Status standard and authority

This paper reports two distinct closure standards:

1.  **Adopted profile standard.** MTT embeds the renormalized Standard Model on the selected branch, with one shared physical primitive and measured common-scheme profile rows. The final audit closes 12/12 obligations.

2.  **Strict source standard.** Every numerical value must be emitted from selected MTT source geometry without empirical profile rows. This stronger zero-primitive/no-knob standard remains open.

The distinction is essential: closure at the first standard must not be described as closure at the second.

The old Tier-3/Tier-4 calculation used a gauge crossing near $`5~\mathrm{TeV}`$ to fit Kahler ratios, thresholds, and axion data. That crossing is withdrawn. None of its downstream numerical geometry is retained as current authority.

# Selected gauge and precision execution

The selected common-scheme point is
``` math
Q=M_t=172.5590883453979~\mathrm{GeV}.
```
The gauge rows are
``` math
\begin{align}
g_Y&=0.3585945042\pm0.0000307251,\\
g_2&=0.6475986708\pm0.0000287665,\\
g_3&=1.163427409\pm0.004036156,
\end{align}
```
with $`g_1=\sqrt{5/3}\,g_Y`$ when GUT normalization is required. These are measured-profile coordinates transported by the selected multi-loop Standard Model pipeline; they are not first-principles MTT predictions.

The full selected precision map transports 15 common source coordinates into eight $`\overline{\mathrm{MS}}`$ output rows. Its covariance is positive definite, contains all 36 symmetric entries, and contains all 15 BCT–WZH cross-block entries. The declared reproducible baseline is the diagonal measured-input profile because no public official joint likelihood for all 15 coordinates was identified.

## Which masses are inputs?

The forward calculation includes the Higgs pole mass but not the $`W`$ mass. At the scale above it returns $`\lambda=0.12628921357`$ and $`M_W=80.35064`$ GeV in the PDG convention. The replay compares all 120 entries of the eight-by-fifteen derivative matrix and all 36 independent covariance entries. They test one input map, not 156 independent observations.

An inverse calculation asks what Higgs mass would give the direct quartic on the same branch. The retained electroweak input, angular average and radial response are respectively
``` math
P_{\rm EW}=0.06850134676250015,\quad
 s_\beta=0.004701083905943649,\quad R_H=391.39140285812 .
```
The two geometric factors use the same projected rank-two field: $`s_\beta`$ averages $`\tanh^2(2u)`$ on the uniform grid and $`R_H=\pi^4\tau_H`$ with $`\tau_H=4.018017196377423`$. The product $`P_{\rm EW}s_\beta R_H`$ gives $`0.12604`$. The interval calculation bounds the discrepancy from this decimal by $`10^{-12}`$ for the nearby exact solution of the fixed $`24^4`$ grid equation with the remaining symbols fixed. This is neither a continuum error bound nor a matching uncertainty.

Keep the other fourteen inputs $`x`$ fixed. Solve $`\lambda_{\rm SMDR}(Q;x,h)=\lambda_{\rm direct}`$ by varying the trial Higgs mass $`h`$, rather than using a tree-level mass relation. At $`h=125.07804979`$ and $`125.07806979`$ GeV the signed residuals are approximately $`-2.05\times10^{-8}`$ and $`+2.05\times10^{-8}`$. The numerical solution and its corresponding output are
``` math
M_H=125.07806\ {\rm GeV},\qquad M_W=80.35070\ {\rm GeV}.
```
Neither measured mass is imposed in this inverse run. The electroweak prefactor was found after comparison with data. That history and the external matching scheme prevent interpreting the result as a blind prediction. The two $`W`$ values differ because the two runs impose different constraints.

The Full Q79 archive `full-q79-ten-replay-2026-12-19` gives the calculation in `MASSES.md`. Check the grid estimate with `grid_bound.py` and the inverse with `masses.py` and its input file `inverse14.json`. Only the first step has the grid error bound.

# Native gauge carrier and finite spectrum

The rank-one, rank-two, and rank-three native bundle tensors have automorphism groups $`U(1)`$, $`USp(2)=SU(2)`$, and $`SU(3)`$ respectively. Their action on the selected chiral carrier has diagonal kernel $`\mathbb Z_6`$, giving the faithful low-energy group
``` math
G_{\mathrm{SM}}
=\frac{SU(3)\times SU(2)\times U(1)}{\mathbb Z_6}.
```
The associated 48-state three-family representation contains the $`Q,u^c,d^c,L,e^c,N^c`$ rows and passes the cubic, mixed, gravitational, and global Witten anomaly checks. This is an exact finite-carrier result, subject to the selected low-energy branch; it is not a derivation of the measured coupling strengths.

The gauge-fixed fluctuation complex also derives the standard one-loop coefficient vector
``` math
b=\left(\frac{41}{10},-\frac{19}{6},-7\right)
```
from the selected chiral, Higgs, gauge, and ghost representation content. At the finite spectral level, the nonabelian gauge/ghost rows are
``` math
\begin{array}{c|ccc}
 & 0 & 4\pi^2/9 & 8\pi^2/9\\
\hline
SU(2) & 3 & 12 & 12\\
SU(3) & 8 & 32 & 32
\end{array}
```
where the entries are multiplicities. Together with the abelian and matter rows, the finite spectrum-source inventory closes 10/10 exactly and adds no continuous parameter.

## Which part of the heat trace can set a gauge ratio?

Set $`a=4\pi^2/9`$. In the 27-mode normalization the A58 family and Higgs traces are
``` math
F(t)=3+12e^{-at}+12e^{-2at},\qquad
 H(t)=F(t)+2(e^{-t}-1).
```
The two nonabelian rows above give $`F/3`$ per adjoint lane. The Higgs replaces two zeros by two unit eigenvalues. They contribute zero to the log pseudodeterminant, not to the heat trace. Removing kernels first gives $`F_+=F-3`$ and $`H_+=H-1`$, so $`H_+-F_+=2e^{-t}`$. The sign of the difference depends on this choice. We do not change the subtraction scheme to obtain agreement.

#### One-loop weights.

With GUT-normalized hypercharge the complex scalar contributes $`h=(1/10,1/6,0)`$, one third of its index vector. Thus the change at fixed representation weights is parallel to $`h`$, independently of proper time. More precisely, if one weights the A57 coefficients by a common linear functional $`M`$ of the heat traces, all normalized to three lanes, the result is
``` math
M(F)b+M(H-F)h.
```
This follows by subtracting $`F`$ from the scalar row; it does not identify a beta function with a positive kinetic metric. The same identity holds for the reduced traces. For either convention the vector $`(35,-21,30)`$ annihilates both $`b`$ and $`h`$, but not the profile below. The signed response alone therefore cannot equal that metric, even up to scale.

#### Allowing a universal term.

Write $`K_i=g_i^{-2}/g_2^{-2}`$, with $`g_1=\sqrt{5/3}\,g_Y`$. For the A52 central profile at $`M_t`$,
``` math
K=(1.9568425763574,1,0.309837025907476).
```
Any vector $`u(1,1,1)+w h`$ satisfies $`5(K_1-K_3)=3(K_2-K_3)`$, contrary to these ratios. Even if the common signed contribution is kept, the decomposition
``` math
K=u(1,1,1)+v b+w h
```
is unique: taking the scalar product with $`(35,-21,30)`$ fixes $`44u`$, then $`7v=u-K_3`$ and $`w=6(K_2-u+19v/6)`$. The required values are approximately $`(1.29056,0.14010,0.91861)`$. In particular $`w/v=6.55664`$ to the shown precision. A common nonnegative measure with finite moments and $`M(F)>0`$ instead gives
``` math
-2/3 \le \frac{M(H-F)}{M(F)}\le0
```
since $`F\ge3`$ and $`-2\le H-F\le0`$. Even a common sign change cannot repair this ratio. For reduced traces the pointwise ratio $`2e^{-t}/F_+(t)`$ starts at $`1/12`$ and increases without bound since $`a>1`$. It can attain the required ratio, but choosing the time from that target is a fit. For comparison, evaluating at the existing A83 time $`0.40698621549433234`$ gives approximately $`-0.12497`$ for full traces and $`0.56632`$ for reduced traces. This tests identification of the times, not an assumption that the two operators coincide.

#### An independent test on the existing density.

The A78 index matrix, A83 sector traces and A86 contraction give the unnormalized kinetic vector $`S`$ in the order $`Q,u,d,L,e,N`$:
``` math
S=\begin{pmatrix}
 3/10&12/5&3/5&9/10&9/5&0\\
 9/2&0&0&3/2&0&0\\
 3&3/2&3/2&0&0&0
 \end{pmatrix}
 (12x,6x,6x,12y,6,6y)^{\mathsf T}.
```
Here $`x=e^{-\tau E_c}`$ and $`y=e^{-\tau E_\ell}`$ use the recorded sector eigenvalues $`E_c=7.69304898011973`$ and $`E_\ell=3.0258346667557023`$ at the A83 time $`\tau`$. The color component is $`54x`$ and $`5S_1-3S_2=54(1-x)`$. Consequently for any common rescaling $`c\ne0`$ and any scalar $`d`$,
``` math
D(cS+d h)=D(S)=x^{-1}-1,\qquad
 D(z):=\frac{5z_1-3z_2}{z_3}.
```
Both the Higgs term and the lepton weight disappear. This is a prediction of one combination, not of both ratios by the Higgs. The recorded source gives $`21.89606107`$, against $`21.89606895`$ for the calibrated profile. The small central difference cannot be removed exactly by adding that scalar direction. It is not evidence of experimental exclusion. The existing density already gives close ratios without a new Higgs fit.

All tests here are conditional on the displayed weights and common normalizations. Multiplying the whole kinetic term by a constant preserves the ratios. Absolute normalization requires an independently selected action coefficient. The tests do not alter the accepted one-primitive result or exclude other continuum threshold mechanisms.

# HYM and bundle execution

The selected literal bundle result is stronger than the legacy string-lift ansatz. On the selected $`q79/F/m1`$ rank-two bundle:

- the finite Cech witness contains 81 table entries and all 729 cocycle triples;

- the projected HYM solution has residual $`8.21\times10^{-13}`$, coercivity margin $`26.02`$, and error indicator $`3.15\times10^{-14}`$; and

- the weighted-theta Fourier-tail/Wiener certificate has $`Z=0.38508`$ and $`Y+Zr=0.00932703<r=0.01`$.

Together these close the selected rank-two literal Cech–HYM witness families 2/2, including continuum existence and local uniqueness in the certified ball. They do not prove uniqueness over all HYM branches or rank-three continuum bundle transfer. The finite rank-three color spectrum is closed, but that result is not yet an evaluation of a nonzero-Chern physical rank-three HYM connection.

This q79/Fu–Yau bundle result is not an identification with the auxiliary $`L(3,1)\times\mathrm{Nil}_3`$ overlap model used in the Theta papers. The shared circle is common $`U(1)`$ phase/holonomy data in the q79 carrier and is not an extra Cartesian factor. A same-source world-in-world/strain-to-q79 intertwining theorem remains a separate globalization target. The physical visible and hidden holomorphic bundles in one Hull–Strominger/HYM chamber, and the continuum gauge Hessian evaluated on them, remain open source objects.

## A different use of the fixed family matrices

For an execution check independent of the order in which the channels are displayed, take the published Yukawa matrices in their common family basis. Apply the incoming matrix and its positive resolvent, then the resolvent of the weak partner, then the adjoint incoming factor. As shown in the Standard Model paper (working version 11), the ranks are $`3,2,3,3`$ for the down, neutral Dirac, up and charged-lepton inputs. In particular the zero residual after a complete intermediate subtraction must not be interpreted as a zero incoming family rank. At $`x=1,z=2`$ the charged-lepton family trace per particle sector is $`5.157806516230\,10^{-5}`$ in the profile units. This control has no CKM rotation in addition to the one already encoded by the matrices. It adds no mass input and fixes no absolute energy scale.

When the entire ordinary intermediate space is retained, no additional sequential term is left in that linear tree model. The positive complement calculation of *The Q79 Construction*, manuscript 10, is not a correction to add to that table. It requires different propagation and preparation hypotheses. Likewise, a physical endpoint using one twisted line on the marked member would have to survive the separate signed unit test of the flux audit. Under that test’s period and marking hypotheses it cannot do so. The rank-two execution above does not use that line.

# Threshold execution

Two threshold layers must be kept separate.

## Internal response layer

The selected internal $`K_{\mathrm{threshold}}`$ ledger closes 10/10. The direct $`K_{\mathrm{threshold}}.\Omega_H.\lambda`$ row is locked, and the charged $`K`$-to-$`\Omega`$ construction is available through the selected source rule
``` math
\Omega_i^{\mathrm{src}}
=D_{\mathrm{fin}}[\mathrm{class}(i)]\,
K_{\mathrm{threshold}}.\Omega_i\,e^{-2\pi n_i}.
```
This is a closure statement about the finite internal response machinery.

## Physical matching layer

Seven physical threshold rows and three mass-scheme rows are closed only at the admitted-external/profile tier. Their strict MTT-emitted value count remains zero. The selected multi-loop transport and covariance therefore make the profile execution reproducible, but they do not convert measured matching rows into source-derived constants.

The legacy one-loop bulk logarithm, exceptional-cycle vector, and minimum-norm threshold fit are withdrawn as numerical results. They may be retained only as historical ansatz templates for a future source-selected compactification.

# Axion and strong-CP status

The current corpus supports a conditional Peccei–Quinn mechanism and selected axion decay-constant ratios. It does not select the absolute axion normalization or solve strong CP.

For the complete $`E_6`$ $`Q_\psi`$ current, the exact color-anomaly audit gives
``` math
\mathcal A_{\mathrm{matter}}=+12,
\qquad
\mathcal A_{\mathrm{complete\mbox{-}27\ exotics}}=-12,
\qquad
\mathcal A_{\mathrm{total}}=0.
```
The matter-only/singlet diagnostic $`N_{\mathrm{DW}}=3`$ is not the anomaly of the complete spectrum. A strong-CP theorem therefore requires a selected flux/threshold decoupling and axion-current anomaly-matching map, followed by quality and electric-dipole-moment control. That map remains open.

# How the layers fit together

The finite carrier fixes which gauge transformations and representation channels exist. The finite gauge/ghost spectra then determine exact internal mode shapes and multiplicities. The rank-two HYM theorem proves that one selected continuum connection exists and is locally controlled. Finally, the SMDR profile transports measured physical coordinates in a declared renormalization scheme. These layers are compatible, but they answer different questions.

In particular, exact multiplicities do not fix a dimensionful normalization, and one HYM connection representative does not yet provide all physical visible–hidden overlap coefficients. The profile execution demonstrates that the architecture can carry the renormalized Standard Model. A strict prediction would additionally require the same selected continuum action to emit the relative gauge metrics, electroweak primitive, and matching rows without using those observables in source selection.

# Retired Calabi–Yau benchmark

The former values $`\zeta_2/\zeta_1\simeq0.560`$, $`\zeta_3/\zeta_1\simeq0.229`$, their derived Kahler ratios, the fitted internal volume, exceptional-cycle coefficients, and corresponding axion decay constants all depended on the withdrawn gauge profile. They are not updated by substituting new ratios into the old formulas because topology, stability, warping, normalization, and degeneracy were not independently selected.

A future geometric execution must publish:

1.  the compactification topology, intersection form, bundle, flux and stability chamber;

2.  all priors, constraints, discrete branches, flat directions and degeneracies;

3.  the absolute-unit bridge and threshold scheme; and

4.  a held-out comparison not used to select the geometry.

# Can the gauge normalization be used twice?

The transported profile fixes the comparison point for a consistency test. It is not a second, independent determination of the gauge couplings. At $`172.5590883453979`$ GeV use the SMDR 1.3 values $`g_3=1.163427409`$, $`y_t=0.9318566041`$ and $`\lambda=0.126289214`$. In the convention $`\lambda(H^\dagger H)^2`$, the direct 96-state constant heat term with the family weights in requires $`\lambda\ge 3y_t^4/(8g_3^2)`$, about $`0.2089051`$. The discrepancy is already present before imposing the remaining scalar moment conditions.

The nine-component extension tested there gives a different inequality, not a division of this discrepancy by nine. The separable test with absolute colour normalization requires at least about $`0.16953`$. Both results concern an attempted common source for the gauge and scalar coefficients, not the consistency of transporting a measured input. In the specified one-loop continuation with no thresholds a change of matching scale also fails. To use a nonzero threshold instead, the spectrum, signs, scheme conversion and effect on the fermion vertex would have to be supplied by the same construction. The measured discrepancy cannot itself be used as that threshold.

# Can a fitted gauge weight also be carried by a particle?

The calculation of a gauge kinetic coefficient in uses a positive insertion. Commutation with the gauge action is not commutation with the interaction that changes the grade. One can test the additional identification, using the same particle and one clock, without solving for the weight.

Let $`q,l,u,d,e`$ denote traces on the multiplicities of $`Q_L,L_L,u_R,d_R,e_R`$, before weak and colour dimensions. Use the fundamental squared norm $`1/2`$ on each simple factor, ordinary hypercharge for $`Y_*`$, and the convention $`K_1=3Y_*/5`$. Counting the rows gives
``` math
Y_*=\frac{q}{6}+\frac{4u}{3}+\frac{d}{3}+\frac l2+e,\quad
 W=\frac{3q+l}{2},\qquad C=q+\frac{u+d}{2}.
```
The neutral singlet does not enter. Three unweighted families give $`10:6:6`$ before, and $`6:6:6`$ after, normalization. Write $`a=K_1/W,\ b=C/W`$, with $`W>0`$.

For a positive grade-preserving density $`D`$ to be conserved by the signed Hamiltonian $`H`$ on every solution requires $`\dot D+i[H,D]=0`$ in material frames. The odd part alone requires $`D_L M=M D_R`$ for each charged link $`M`$. The supported parts are unitarily identified by its polar factor: take the adjoint, obtain commutation with $`M^*M`$ and cancel the positive part on its support. Traces can thus differ only through the two kernels. In particular
``` math
\begin{align*}
 Y_*-3W+4C/3&=2(u-q)+(d-q)+(e-l),\\
 Y_*-3W-2C/3&=(u-q)+(e-l)-4q .
\end{align*}
```

On the 96 slots at nonzero alignment the three charged links are invertible. This requires $`5a+4b=9`$. On the moving family times sheet product the up and charged lepton phase links are invertible at a regular time, giving $`u=q,\ e=l`$; even leaving the down trace free gives $`5a-2b\le9`$. The latter test uses the ordered dynamics of : at the first launch witness the sheet determinant has derivative $`3i/16`$ by the adjugate formula. The time at which invertibility is used must be part of the tested motion. In a common transported frame the even equation keeps the traces fixed.

At the selected $`a\simeq1.95684370447,\ b\simeq0.30983739500`$, the first condition would give $`a\simeq1.552130084`$; the second gives $`a\le1.923934959`$. No common rescaling repairs either failure . This is not a positivity obstruction. At an exactly singular mark the unsupported weights matter, so one must not extend the invertible test there by fiat. Nor is the inserted bosonic trace required to solve a particle conservation equation. An independent physical relation between the two quantities is still needed. The effect of spreading the heat times is tested separately in .

# Conclusion

Execution I now has a clean split. Gauge/precision profile execution, the native faithful gauge group, 10/10 finite gauge/ghost spectra, selected rank-two literal Cech–HYM witness, and internal $`K_{\mathrm{threshold}}`$ machinery are closed at their declared standards. Physical coupling, threshold, and mass-scheme values remain admitted profile rows, and the old Calabi–Yau numerical lift is retired. Axion ratios and a conditional PQ lane survive, while absolute normalization and strong-CP selection remain open.

The result supports embedded renormalized-SM equivalence at the adopted profile standard. It does not establish a zero-knob compactification, derive the measured gauge rows, identify the complete physical visible–hidden HYM background, or solve strong CP.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

This execution paper directly reports the gauge, HYM, threshold, finite-matrix, anomaly, and precision packets listed below. Flavor and neutral-sector rows are included only to locate this paper inside the common profile-standard closure. The strict no-knob upgrade remains open.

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

#### Rows used directly in this paper.

- (*profile replay*).

  Current non-looping global status and source-certificate map.

- (*derived exact*).

  Promoted direct K_threshold.Omega_H.lambda row.

- (*derived exact*).

  E6 Qpsi matter/exotic QCD anomaly cancellation audit.

- (*profile replay*).

  Twelve-obligation embedded renormalized-SM equivalence audit.

- (*numeric certified*).

  Weighted-theta Fourier-tail and Wiener contraction certificate.

- (*profile replay*).

  Fifteen measured source coordinates, Jacobian and covariance transport.

- (*profile replay*).

  Eight-coordinate SMDR output with positive-definite 8x8 covariance.

- (*derived exact*).

  Sparse 27x27 qutrit-Weyl left-action realization.

- (*derived exact*).

  Promoted P_EW source row at the declared one-shared-primitive standard.

= by -

#### Corpus-state cross-checks.

- (*profile replay*).

  Versioned Yu, Yd, Ye and lambda_H profile packet.

- (*numeric certified*).

  Three selected CKM profile rows and uncertainty comparison.

- (*profile replay*).

  Measured two-splitting neutrino profile, masses and Dirac Yukawa rows.

= by -

#### Open boundary (not evidence of closure).

- (*open*).

  Current 2/9 strict no-knob upgrade ledger.

No imported row changes theorem ownership or promotes a neighboring claim: all local statements retain their stated hypotheses, domains, and limitations.

<div class="thebibliography">

99

P. Nero, *Modal Triplet Theory: Admissibility, Encodings, and the Structure of Physical Description A Typed and Tiered Corpus Roadmap*, v15 (2026). <https://doi.org/10.5281/zenodo.25507687>

P. Nero, *Modal Triplet Theory: Foundations*, v13 (2026). <https://doi.org/10.5281/zenodo.25501954>

P. Nero, *Fixed Points I–VI*, Zenodo preprints (2026): I <https://doi.org/10.5281/zenodo.25500733>; II <https://doi.org/10.5281/zenodo.25503952>; III <https://doi.org/10.5281/zenodo.25500917>; IV <https://doi.org/10.5281/zenodo.25500976>; V <https://doi.org/10.5281/zenodo.25501067>; VI <https://doi.org/10.5281/zenodo.25501094>.

P. Nero, *The Projection–Admissibility Principle Descent, Recovery, and Structural Constraints on Effective Description*, v4 (2026). <https://doi.org/10.5281/zenodo.25504457>

P. Nero, *Conditional Closure Relations in Modal Triplet Theory*, v3 (2026). <https://doi.org/10.5281/zenodo.25500306>

P. Nero, *Coherence Capacity as a Control Budget for Effective Descriptions: Robustness, Composition, and the Limits of Resource Language*, v5 (2026). <https://doi.org/10.5281/zenodo.25500317>

P. Nero, *Dynamics of Coherence Capacity: Constitutive Transport, Balance Laws, and First Exit*, v5 (2026). <https://doi.org/10.5281/zenodo.25500387>

P. Nero, *Modal Triplet Theory and Nonrelativistic Quantum Mechanics: A Coherent-Sector Reconstruction and the Born-Source Boundary*, v6 (2026). <https://doi.org/10.5281/zenodo.25502364>

P. Nero, *Modal Triplet Theory and Quantum Field Theory on Curved Spacetime: A Selected Free CAR Net and the Interacting Reconstruction Boundary*, v6 (2026). <https://doi.org/10.5281/zenodo.25502330>

P. Nero, *Controlled Coherent Reduction to Four-Dimensional Einstein Gravity*, v5 (2026). <https://doi.org/10.5281/zenodo.25502121>

P. Nero, *An SPT-Filtered Euclidean TT Model and Its Conditional Perturbative Properties*, v6 (2026). <https://doi.org/10.5281/zenodo.25502040>

P. Nero, *Measurement as Physical Disturbance, Outcome Completion, and Record Stabilization in Modal Triplet Theory*, v8 (2026). <https://doi.org/10.5281/zenodo.25501621>

P. Nero, *Projection, Probability, and Irreversibility: A Descent, Recovery, and Measure-Separation Framework for MTT Shadow Bridges*, v6 (2026). <https://doi.org/10.5281/zenodo.25503153>

P. Nero, *Modal Fixed Points, Bell’s Beables, and the Limits of Factorization: Upper-Local Dynamics, Nonseparable States, and Operational No-Signaling in MTT*, v3 (2026). <https://doi.org/10.5281/zenodo.25501774>

P. Nero, *Temporal Bell Inequalities and Global Consistency in Modal Triplet Theory: A Conditional Sequential-Instrument Analysis*, v4 (2026). <https://doi.org/10.5281/zenodo.25503508>

P. Nero, *Modal Triplet Theory and History-Dependent Stochastic Processes: Fixed-State Indivisibility, Markov Order, and the Quantum Boundary*, v4 (2026). <https://doi.org/10.5281/zenodo.25502168>

P. Nero, *From Modal Triplet Theory to a Standard-Model Sector Exact Finite Structure, Profile-Level Equivalence, and the No-Knob Boundary*, Zenodo, version 13 (2026). <https://doi.org/10.5281/zenodo.16950516> P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468> P. Nero, *Theta Closure in Modal Triplet Theory I: Gauge-Profile Targets from Multi-Loop Common-Scheme Transport*, Zenodo, version 7 (2026). <https://doi.org/10.5281/zenodo.18255244> P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>

</div>
