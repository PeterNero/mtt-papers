---
abstract: |
  We present a conditional $`\Theta`$–closure realization relating Standard Model gauge couplings to internal geometric overlap integrals. Measured source data are transported with SMDR v1.3 into the full-Standard-Model $`\overline{\mathrm{MS}}`$ scheme at $`Q=M_t`$. In the normalization used here, the resulting profile targets are
  ``` math
  I_2/I_1=0.5110273\pm0.0001231,\qquad
   I_3/I_1=0.158335\pm0.001098.
  ```
  They are calibrated profile coordinates, not first-principles predictions of the gauge couplings. We formulate the admissibility and spectral-gap conditions under which an internal realization may reproduce these targets. To address the normalization of nonabelian harmonics, we introduce a high–coherence (twistor) corner with declared period and gauge-kinetic normalizations. An $`O(\lambda_Q^{-1})`$ overlap estimate is conditional on explicit projector and representative perturbation bounds. The scale $`Q=M_t`$ is a renormalization and matching convention, not a physical coherence, gap, or quantum-gravity scale. The result is a calibrated target and conditional existence test; independent geometric selection remains open. A one-loop bound restricts the possible matching scale of a fixed gauge shape and tests the additional scalar normalization. A separate test shows why replacing a single heat time by a common distribution cannot turn the given insertion into a conserved particle density under the indicated motion.
current_version: "v7"
date: 31 December 2026
generated_from_main_tex_sha256: aad401226a0f21dd20bc3d2440b015d9d325e2e49774e5cd7d925fb0eb21a5f0
paper_id: theta-closure-in-modal-triplet-theory-i-gauge-profile-t-c11e7b8f
release_state: edition
title: "Theta Closure in Modal Triplet Theory I: Gauge-Profile Targets from Multi-Loop Common-Scheme Transport"
author:
- Peter Nero
---

# Revision note: Version 7

**Supersedes.** Version 6.

**Reason.** A single ground attenuation need not imply a single repair time.

**Resolution.** Allow all common nonnegative time distributions at the same ground value and test the transported density inequality.

**Retained content.** The common scheme targets and the specified overlap normalization are unchanged.

**Remaining boundary.** The conclusion tests only the identification with a conserved density. Independent bosonic weights are permitted.

# Purpose and scope

This paper presents a conditional map from a common-scheme Standard Model gauge profile to internal overlap targets in Modal Triplet Theory (MTT).

The goals are deliberately narrow:

1.  Derive gauge–coupling expressions from internal overlap integrals.

2.  Extract numerical $`\Theta`$–profile targets from measured couplings.

3.  Test whether a nonempty admissible $`\Theta`$–region satisfies the MTT gap conditions.

4.  State all assumptions and calibration choices explicitly.

No claim of uniqueness, zero-knob gauge-coupling prediction, or full unification is made. The coupling data enter upstream of the profile targets; agreement of a fitted geometry with those same targets is a realization or round-trip test, not a held-out prediction.

## The central picture

In plain language, each gauge field samples an internal harmonic profile. Its four-dimensional kinetic coefficient is the weighted cost of that profile over the internal carrier. A larger coefficient $`I_a`$ means a smaller four-dimensional coupling $`g_a`$ when the higher-dimensional normalization is held fixed. The two ratios in this paper therefore act like two calibrated rulers: they specify how the weak and color profile costs compare with the abelian one, but they do not yet explain why MTT selected those costs.

The shared circle has a precise but limited role in this picture. It supplies common phase or holonomy data used by all three lanes and is counted once. The lane labels organize operators and representatives; they are not three independent compact spaces whose dimensions should be added.

## How to read the dependency chain

The argument has four stages:

1.  reduce a declared higher-dimensional gauge action to the relation $`1/g_a^2=I_a/g_{10}^2`$;

2.  transport measured gauge data into one scale and one renormalization scheme;

3.  convert the transported coupling ratios into overlap-ratio targets;

4.  ask whether an auxiliary internal representative can realize those targets while preserving the declared spectral gap.

Only the first and fourth stages concern the geometric realization. The second and third stages calibrate it from measured Standard Model data. This ordering is why existence of a matching representative is weaker than a prediction of the couplings.

# Standing assumptions of Modal Triplet Theory

We collect here the assumptions used throughout. They are standard within the MTT corpus and are not re-derived.

<div class="assumption">

**Assumption 1** (Bounded internal geometry). The internal bundles $`B_n`$ possess bounded geometry and admit commuting vertical Laplacians.

</div>

<div class="assumption">

**Assumption 2** (Uniform spectral gap). There exists a strictly positive lower bound
``` math
\lambda_{\ast} > 0
```
separating coherent from noncoherent internal modes.

</div>

<div class="assumption">

**Assumption 3** (Bounded coherent projection). The joint Riesz projector
``` math
\Pi = \Pi_{B_1}\Pi_{B_2}\Pi_{B_3}
```
is bounded on $`H^1`$.

</div>

<div class="assumption">

**Assumption 4** (Fundamental Contractivity Condition (FCC)). The projected flow $`F=\Pi\circ\Phi_\tau`$ is contractive on the coherent sector.

</div>

<div class="remark">

*Remark 5*. If these assumptions fail, this paper loses controlled access to the stated coherent effective encoding. No claim is made that the underlying mathematical configuration, probabilities, records, or observers cease to exist in every description.

</div>

## Spectral gap as a controlled-description gate

A uniform spectral gap is assumed throughout this work as a sufficient condition for a stable finite coherent sector. If the selected cluster loses separation, the corresponding Riesz projector and truncation estimates may lose regularity, so this paper no longer controls the stated effective encoding. This does not imply that amplitudes, probabilities, records, or an underlying mathematical description cease to exist in every formulation.

The present work does not derive the gap dynamically or prove that every physical theory must possess this particular finite-cluster description. It tests consequences conditional on the declared gap and projector hypotheses.

# Internal operator structure

The physical dimensional-reduction formula is posed on one compact six-manifold $`X_6`$ with three compatible vertical sectors. A single Hermitian line bundle or principal $`U(1)`$ bundle $`L_{\mathrm{shared}}\to X_6`$ supplies the common phase/holonomy datum. It acts in every sector and is counted once.

For the calibrated Route–A computation only, write $`B_n`$ for the effective support and measure used by sector $`n`$. Locally these supports may be modeled using:

- a shared-circle phase normalization for the abelian lane,

- a round two-dimensional lens-base representative for the weak lane,

- a compact Heisenberg nilmanifold representative for the color lane.

The three $`B_n`$ are not asserted to be simultaneous Cartesian factors of $`X_6`$, and no literal $`S^1_{\mathrm{shared}}\times L(3,1)\times\mathrm{Nil}_3`$ compactification is used. The Lens–Nil data form an auxiliary calibrated operator model; the current global physical candidate is the distinct q79/Fu–Yau branch.

# Gauge couplings from internal overlaps

## Definition of gauge-kinetic overlaps

<div class="definition">

**Definition 6** (Sector gauge-kinetic coefficient). For each gauge factor $`a=1,2,3`$, fix a sector representative $`\omega_a`$ by a declared pointwise, period, or cohomological normalization and define
``` math
I_a := \int_{B_a}
 w_a\,\langle \omega_a,\omega_a\rangle\,d\mu_{B_a}.
```
Here $`w_a>0`$ contains the induced gauge-kinetic density, including any integrated spectator directions and trace factors. The representative is not simultaneously normalized to unit $`L^2(B_a,w_a\,d\mu)`$; doing so would make $`I_a=1`$ by definition and erase the coupling information.

</div>

## Reduction of the Yang–Mills action

<div class="proposition">

**Proposition 7** (Conditional coupling–overlap relation). *Assume a ten-dimensional Yang–Mills sector with common nonzero $`g_{10}`$ and a consistent truncation to finitely many gauge zero modes. Use the trace convention below. Assume the quadratic density separates into integrable spacetime and internal factors, with orthogonal internal modes and diagonal integrals $`I_a`$ as defined above. Compare each nonzero kinetic coefficient on an independently excitable test with nonzero spacetime contraction. Then
``` math
\frac{1}{g_a^2} = \frac{1}{g_{10}^2}\, I_a.
```*

</div>

<div class="proof">

*Proof.* Start from the ten-dimensional Yang–Mills action
``` math
S_{10} = \frac{1}{2g_{10}^2}\int \mathrm{Tr}(F_{AB}F^{AB})\, d\mathrm{vol}_{10}.
```
For a nonabelian field we require the separated expansion at quadratic kinetic order. A decomposition of the potential alone does not ensure that its commutator closes in the retained modes. Let $`K_{ab}(x)`$ be the spacetime contractions, possibly signed, and $`W_{ab}(u)`$ the internal Gram densities before inserting the trace factor $`1/2`$. Integrate first on the common internal space. Fubini for the finite sum gives
``` math
\frac{1}{2g_{10}^2}\int\sum_{a,b}\frac{K_{ab}W_{ab}}2
 =\frac{1}{4g_{10}^2}\sum_{a,b}
  \left(\int K_{ab}\right)\left(\int W_{ab}\right)
 =\sum_a\frac{I_a}{4g_{10}^2}\int K_{aa}.
```
The pushforward of each diagonal term includes its spectator density in $`w_a`$. In particular the norm of $`\sqrt{w_a}\,\omega_a`$ squared is $`w_a\|\omega_a\|^2`$. Comparing the isolated term with $`(4g_a^2)^{-1}\int K_{aa}`$ gives the claimed coefficient. A test on which the integral vanishes would leave it undetermined. ◻

</div>

## Normalization conventions

We adopt the following conventions:

1.  **Generator normalization:**
    ``` math
    \mathrm{Tr}(T^a T^b)=\frac{1}{2}\delta^{ab}.
    ```

2.  **Hypercharge normalization (GUT-normalized):**
    ``` math
    g_1=\sqrt{\frac{5}{3}}\, g',
    \qquad
    \alpha_1=\frac{5}{3}\alpha_Y.
    ```

With these conventions, the normalization constants satisfy
``` math
N_1=N_2=N_3=1,
```
and all group-theoretic factors are absorbed into the definition of $`g_1`$.

# Summary of this section

At this point we have established:

- Gauge couplings descend from weighted internal gauge-kinetic coefficients under the stated higher-dimensional action and truncation assumptions.

- The relation $`1/g_a^2=I_a/g_{10}^2`$ is exact within that declared reduction ansatz.

- Ratios of inverse squared couplings are ratios of those coefficients only when the same $`g_{10}`$ and compatible generator conventions apply to all three sectors.

In the next part we will:

1.  Compute $`g_1,g_2,g_3`$ explicitly from experimental inputs.

2.  Run them to a common matching scale.

3.  Extract numerical $`\Theta`$–constraints.

# Experimental inputs and gauge couplings at $`M_Z`$

In this section we compute the Standard Model gauge couplings explicitly from experimental inputs at the $`Z`$-pole and prepare them for comparison with the internal overlap formulation.

## Electroweak inputs

We use the following $`\overline{\mathrm{MS}}`$-scheme inputs at $`\mu=M_Z`$:
``` math
\begin{equation}
\alpha(M_Z)^{-1} = 127.95,
\qquad
\sin^2\theta_W(M_Z) = 0.23122,
\qquad
\alpha_s(M_Z) = 0.1179.
\label{eq:EWinputs}
\end{equation}
```

These declared illustrative inputs are retained for the elementary conversion below; the selected multi-loop profile is specified separately.

## Definition of gauge couplings

Define the electromagnetic coupling
``` math
\begin{equation}
e := \sqrt{4\pi \alpha(M_Z)}.
\end{equation}
```

Then the electroweak couplings are
``` math
\begin{equation}
g_2 = \frac{e}{\sin\theta_W},
\qquad
g' = \frac{e}{\cos\theta_W},
\end{equation}
```
and the GUT-normalized hypercharge coupling is
``` math
\begin{equation}
g_1 = \sqrt{\frac{5}{3}}\, g'.
\end{equation}
```

The strong coupling is
``` math
\begin{equation}
g_3 = \sqrt{4\pi \alpha_s(M_Z)}.
\end{equation}
```

## Explicit numerical evaluation

From <a href="#eq:EWinputs" data-reference-type="eqref" data-reference="eq:EWinputs">[eq:EWinputs]</a>:
``` math
\alpha(M_Z) \approx 0.007816,
\qquad
e = \sqrt{4\pi\alpha} \approx 0.3135.
```

Also,
``` math
\sin\theta_W = \sqrt{0.23122} \approx 0.4809,
\qquad
\cos\theta_W \approx 0.8768.
```

Thus,
``` math
g_2(M_Z) = \frac{0.3135}{0.4809} \approx 0.6517,
```
``` math
g'(M_Z) = \frac{0.3135}{0.8768} \approx 0.3576,
```
``` math
g_1(M_Z) = \sqrt{\frac{5}{3}}\times 0.3576 \approx 0.4614.
```

For QCD,
``` math
g_3(M_Z) = \sqrt{4\pi\times 0.1179} \approx 1.2172.
```

| Scale   | $`g_1`$ (GUT) |  $`g_2`$   |  $`g_3`$   |
|:--------|:-------------:|:----------:|:----------:|
| $`M_Z`$ |  $`0.4614`$   | $`0.6517`$ | $`1.2172`$ |

Gauge couplings at $`\mu=M_Z`$ computed from <a href="#eq:EWinputs" data-reference-type="eqref" data-reference="eq:EWinputs">[eq:EWinputs]</a>.

# Selected multi-loop common-scheme transport

The former one-loop evolution to $`5~\mathrm{TeV}`$ is not used in this revision. In particular, the Standard Model equations do not place the $`g_1=g_2`$ crossing there. We instead use the selected SMDR v1.3 transport, which maps fifteen measured source coordinates to the full non-decoupled Standard Model in the tadpole-free pure $`\overline{\mathrm{MS}}`$ scheme at
``` math
Q=M_t=172.5590883453979~\mathrm{GeV}.
```
This is a scheme and comparison scale, not an MTT coherence scale.

The accepted gauge rows are
``` math
\begin{align}
 g_Y(Q)&=0.3585945042\pm0.0000307251,\\
 g_2(Q)&=0.6475986708\pm0.0000287665,\\
 g_3(Q)&=1.163427409\pm0.004036156.
\end{align}
```
With the paper’s GUT normalization,
``` math
g_1(Q)=\sqrt{\frac53}\,g_Y(Q)
       =0.4629435143\pm0.0000396660.
```
These rows are outputs of a common multi-loop matching/running map. Their covariance is propagated from the declared diagonal measured-input profile; an official joint likelihood spanning all fifteen source coordinates is not claimed.

# Numerical $`\Theta`$–profile targets from gauge data

Under the coupling–overlap relation already proved conditionally above,
``` math
\frac{I_b}{I_a}=\left(\frac{g_a}{g_b}\right)^2.
```
Consequently the selected common-scheme profile gives
``` math
\begin{equation}
\boxed{
 \frac{I_2}{I_1}=0.5110273\pm0.0001231,
 \qquad
 \frac{I_3}{I_1}=0.158335\pm0.001098.
}
\label{eq:targets}
\end{equation}
```
The propagated covariance of the two ratios is $`-6.1892\times10^{-9}`$, corresponding to correlation $`-0.04578`$.

These are experimentally anchored profile targets. A geometry adjusted to reproduce them is a calibrated realization. A held-out prediction would require fixing that geometry without these gauge rows and then computing an observable not used in source, branch, scale, or model selection.

## Worked example: reading the target pair

As a concrete foothold, ignore the common normalization $`g_{10}`$ and set $`I_1=1`$ only for reading the ratios. Equation <a href="#eq:targets" data-reference-type="eqref" data-reference="eq:targets">[eq:targets]</a> then says
``` math
I_2\simeq0.5110,\qquad I_3\simeq0.1583.
```
The same information can be written as coupling ratios,
``` math
\frac{g_2}{g_1}=\frac{1}{\sqrt{I_2/I_1}}\simeq1.3989,
 \qquad
 \frac{g_3}{g_1}=\frac{1}{\sqrt{I_3/I_1}}\simeq2.5131.
```
Nothing has been predicted in this rewrite: it is the same measured profile expressed in geometric coordinates. The useful test comes next, when a specified internal ansatz must realize both numbers without violating its gap and positivity conditions.

# Transition to the geometric $`\Theta`$-problem

The next step is to determine whether the internal geometry of MTT admits overlap integrals $`I_1,I_2,I_3`$ satisfying the above ratios while maintaining the declared baseline spectral floor $`0.25`$.

This problem is addressed in the next section.

# Baseline internal geometry and spectral gap bounds

We now specify the auxiliary operator models used for the Route–A gap check and collect their assumed spectral inequalities.

## Auxiliary metric supports

The three vertical operators are tested on effective supports $`\Sigma_n`$:

- $`\Sigma_1`$ is an auxiliary circle,

- $`\Sigma_2`$ is a two-dimensional lens-base model,

- $`\Sigma_3`$ is a compact nilmanifold model.

The common $`U(1)`$ phase/holonomy line acts across all three supports and is counted once. The notation does not assert three products $`S^1_{\mathrm{cen}}\times\Sigma_n`$ or identify these supports with coordinate factors of the selected q79 compactification.

The auxiliary metric ansatz has parameters:

- $`R_1`$ – radius of $`\Sigma_1`$,

- $`R_{\mathrm{lens}}`$ – effective lens-base radius,

- $`f_2`$ – lens-base scale factor,

- $`h_0`$ – Cheeger lower-bound parameter for the nil model.

## Spectral gap bounds

The following are model-specific lower bounds on the smallest nonzero eigenvalues of the auxiliary vertical Laplacians.

#### Circle factor $`\Sigma_1`$.

For the scalar Laplacian on the auxiliary circle of radius $`R_1`$,
``` math
\begin{equation}
\lambda_{\Sigma_1} = \frac{1}{R_1^2}.
\label{eq:gapSigma1}
\end{equation}
```

#### Lens factor $`\Sigma_2`$.

For the lens sheet with effective radius $`f_2R_{\mathrm{lens}}`$,
``` math
\begin{equation}
\lambda_{\mathrm{lens}} \ge \frac{2}{(f_2R_{\mathrm{lens}})^2}.
\label{eq:gapLens}
\end{equation}
```

#### Nil factor $`\Sigma_3`$.

For the nil leaf, the spectral gap is controlled by the Cheeger constant:
``` math
\begin{equation}
h \ge h_0 > 0
\quad\Rightarrow\quad
\lambda_{\mathrm{nil}} \ge \frac{h_0^2}{4}.
\label{eq:gapNil}
\end{equation}
```

## Baseline numerical values

In the worked numerical baseline of the Foundation,
``` math
\begin{equation}
h_0 = 1
\quad\Rightarrow\quad
\lambda_{\mathrm{nil}} \ge \frac{1}{4} = 0.25.
\end{equation}
```

We enforce the *baseline lower bound* $`\lambda_{\ast}\ge 0.25`$ using $`h_0=1`$. This sets a conservative admissibility floor; explicit realizations of the nil sector may exceed this bound and need not saturate it.

# Geometric overlap model

We now introduce a minimal, computable auxiliary coefficient model. It is not obtained by multiplying three sector supports or by appending the shared circle to each support. Instead, all spectator integrations, mode normalizations, and gauge-kinetic weights are absorbed into three positive coefficients.

## Auxiliary coefficient ansatz

At the Route–A calibration tier, parameterize the coefficients as
``` math
\begin{align}
I_1 &= 2\pi R_1,
\label{eq:I1}\\
I_2 &= \kappa_\ell (f_2R_{\mathrm{lens}})^2,
\label{eq:I2}\\
I_3 &= \kappa_n\,\mathcal{S}_n,
\label{eq:I3}
\end{align}
```
This is an ansatz for the weighted coefficients defined above, not a theorem equating the norm of an $`L^2`$-normalized mode with a geometric volume. A selected compactification must emit the corresponding weights and representatives on one $`X_6`$ before these coefficients become source-derived. Here:

- $`\kappa_\ell`$ is the unit-area normalization of the lens sheet,

- $`\kappa_n\,\mathcal{S}_n`$ is the effective nil overlap weight,

- $`\mathcal{S}_n`$ is not assumed equal to a simple metric area.

This separation is required because the nil spectral gap <a href="#eq:gapNil" data-reference-type="eqref" data-reference="eq:gapNil">[eq:gapNil]</a> is controlled by $`h_0`$, not directly by metric scale.

# Solving the $`\Theta`$–system

We now solve the overlap constraints <a href="#eq:targets" data-reference-type="eqref" data-reference="eq:targets">[eq:targets]</a> in the displayed auxiliary coefficient ansatz, together with the assumed spectral bounds. Decimal coefficients below are rounded representations of the expressions containing $`\pi`$, not additional exact input identities.

## Overlap constraints

From <a href="#eq:targets" data-reference-type="eqref" data-reference="eq:targets">[eq:targets]</a> and <a href="#eq:I1" data-reference-type="eqref" data-reference="eq:I1">[eq:I1]</a>–<a href="#eq:I3" data-reference-type="eqref" data-reference="eq:I3">[eq:I3]</a>:
``` math
\begin{align}
\frac{I_2}{I_1}
&=
\frac{\kappa_\ell (f_2R_{\mathrm{lens}})^2}{2\pi R_1}
= 0.5110273,
\label{eq:Theta1}\\
\frac{I_3}{I_1}
&=
\frac{\kappa_n\mathcal{S}_n}{2\pi R_1}
= 0.158335.
\label{eq:Theta2}
\end{align}
```

Solving <a href="#eq:Theta1" data-reference-type="eqref" data-reference="eq:Theta1">[eq:Theta1]</a> gives
``` math
\begin{equation}
(f_2R_{\mathrm{lens}})^2
=
\frac{0.5110273\cdot 2\pi}{\kappa_\ell}\,R_1
\approx
\frac{3.210879}{\kappa_\ell}\,R_1,
\label{eq:RlSolve}
\end{equation}
```
hence
``` math
\begin{equation}
R_{\mathrm{lens}}
=
\frac{\sqrt{(0.5110273\cdot2\pi/\kappa_\ell)\,R_1}}{f_2}.
\label{eq:RlFinal}
\end{equation}
```

From <a href="#eq:Theta2" data-reference-type="eqref" data-reference="eq:Theta2">[eq:Theta2]</a>:
``` math
\begin{equation}
\kappa_n\mathcal{S}_n
=
0.158335\cdot 2\pi\,R_1
\approx
0.994848\,R_1.
\label{eq:SnSolve}
\end{equation}
```

## Imposing gap inequalities

We require:
``` math
\begin{align}
\lambda_{\Sigma_1} &\ge 0.25,
\label{eq:gap1}\\
\lambda_{\mathrm{lens}} &\ge 0.25,
\label{eq:gap2}\\
\lambda_{\mathrm{nil}} &\ge 0.25.
\label{eq:gap3}
\end{align}
```

#### Nil.

Set $`h_0=1`$, so <a href="#eq:gapNil" data-reference-type="eqref" data-reference="eq:gapNil">[eq:gapNil]</a> gives $`\lambda_{\mathrm{nil}}\ge0.25`$.

#### Circle.

From <a href="#eq:gapSigma1" data-reference-type="eqref" data-reference="eq:gapSigma1">[eq:gapSigma1]</a> and <a href="#eq:gap1" data-reference-type="eqref" data-reference="eq:gap1">[eq:gap1]</a>,
``` math
\frac{1}{R_1^2}\ge 0.25
\quad\Rightarrow\quad
R_1\le 2.
```

#### Lens.

From <a href="#eq:gapLens" data-reference-type="eqref" data-reference="eq:gapLens">[eq:gapLens]</a> and <a href="#eq:gap2" data-reference-type="eqref" data-reference="eq:gap2">[eq:gap2]</a>,
``` math
\frac{2}{(f_2R_{\mathrm{lens}})^2}\ge 0.25
\quad\Rightarrow\quad
(f_2R_{\mathrm{lens}})^2\le 8.
```

Substitute <a href="#eq:RlSolve" data-reference-type="eqref" data-reference="eq:RlSolve">[eq:RlSolve]</a>:
``` math
\frac{0.5110273\cdot 2\pi}{\kappa_\ell}\,R_1 \le 8
\quad\Rightarrow\quad
R_1 \le \frac{8\kappa_\ell}{0.5110273\cdot2\pi}\approx 2.492\,\kappa_\ell.
```

## Existence theorem

<div class="theorem">

**Theorem 8** (Existence of an auxiliary calibrated $`\Theta`$–region). *At the selected common-scheme profile point $`Q=M_t`$, choose
``` math
h_0=1,\qquad \kappa_\ell=1,\qquad f_2\ge 1.
```
Then for every $`R_1\in(0,2]`$ there exists a choice of $`R_{\mathrm{lens}}`$ and $`\mathcal{S}_n`$ given by <a href="#eq:RlFinal" data-reference-type="eqref" data-reference="eq:RlFinal">[eq:RlFinal]</a> and <a href="#eq:SnSolve" data-reference-type="eqref" data-reference="eq:SnSolve">[eq:SnSolve]</a> such that:*

1.  *the gauge overlap constraints $`\frac{I_2}{I_1}=0.5110273`$ and $`\frac{I_3}{I_1}=0.158335`$ are satisfied;*

2.  *the spectral gap inequalities $`\lambda_{\Sigma_1},\lambda_{\mathrm{lens}},\lambda_{\mathrm{nil}}\ge 0.25`$ hold;*

3.  *the guaranteed spectral floor remains $`\lambda_{\ast}\ge0.25`$.*

</div>

<div class="proof">

*Proof.* Let $`R_1\in(0,2]`$. Then $`\lambda_{\Sigma_1}\ge 0.25`$. With $`\kappa_\ell=1`$ and $`f_2\ge 1`$, <a href="#eq:RlFinal" data-reference-type="eqref" data-reference="eq:RlFinal">[eq:RlFinal]</a> implies $`(f_2R_{\mathrm{lens}})^2=0.5110273\cdot2\pi R_1<6.422<8`$, hence $`\lambda_{\mathrm{lens}}>0.25`$. With $`h_0=1`$, $`\lambda_{\mathrm{nil}}\ge0.25`$. The overlap constraints are satisfied by construction. ◻

</div>

# Interpretation

The existence theorem shows only that the measured Standard Model gauge profile can be represented inside this auxiliary coefficient ansatz without violating its assumed dimensionless gap inequalities. The choice $`h_0=1`$ sets the declared nil lower-bound certificate in this ansatz; it does not prove that the selected q79 geometry has this value or that the nil lane physically controls the onset of noncoherent behavior.

<div class="remark">

*Remark 9*. The quantities $`\kappa_n`$ and $`\mathcal{S}_n`$ encode nontrivial nilmanifold structure and are not free once explicit harmonic representatives are specified.

</div>

<div class="remark">

*Remark 10* (Coherent sector stability). All results in this work are conditional on the stability of the coherent sector. Instability removes this paper’s controlled coherent truncation and its error estimates. It does not imply the absence of physical interactions, ordinary measurements, records or probabilities in other descriptions.

</div>

# Massless gauge-sector normalization via the twistor corner

The remaining technical ambiguity in the $`\Theta`$–closure analysis concerns the explicit definition and normalization of the nonabelian gauge-kinetic coefficients $`I_2`$ and $`I_3`$ associated with the $`SU(2)`$ and $`SU(3)`$ sectors. In this section we state a well-typed conditional definition in the high–coherence (twistor) corner of Modal Triplet Theory.

<div class="remark">

*Remark 11* (Twistor corner as a computational device). In this paper the twistor corner is used solely as a *computational normalization regime* for the massless coherent gauge sector, providing canonical harmonic representatives and gap-controlled error bounds. No claim is made that Nature resides exactly in this corner, nor that twistor space is fundamental.

</div>

## High–coherence regime and admissible truncation

The twistor corner used here is a conditional high–coherence regime in which:

1.  the spectral gap $`\lambda_Q`$ separating coherent and noncoherent modes is parametrically large;

2.  the effective generator admits a Schur–Feshbach reduction onto a finite–dimensional coherent subspace;

3.  truncation errors are bounded by explicit operator–norm estimates of order $`O(\lambda_Q^{-1})`$.

<div class="assumption">

**Assumption 12** (Twistor-corner admissibility). We assume that the $`\Theta`$–matching scale $`\mu_\Theta`$ lies within the high–coherence regime for the massless gauge sector, so that the Schur–Feshbach reduction is valid with remainder bounded by $`O(\lambda_Q^{-1})`$.

</div>

<div class="remark">

*Remark 13*. This assumption invokes no ultraviolet completion and no string-theoretic structure; it relies on the declared coherence, gap and truncation hypotheses.

</div>

## Canonical definition of the massless gauge subspace

Let $`\mathcal H`$ denote the full internal Hilbert space of modal fields. Define $`\mathcal H_0\subset\mathcal H`$ as the coherent massless gauge subspace selected by the twistor corner, characterized by:

1.  self–duality of the Yang–Mills curvature;

2.  vanishing effective mass under the reduced generator;

3.  holomorphic encoding via the Ward correspondence.

<div class="definition">

**Definition 14** (Twistor-corner massless sector). $`\mathcal H_0`$ is defined as the image of the coherent projector $`P_0`$ associated with the self–dual Yang–Mills corner of the MTT configuration space.

</div>

This definition is relative to the supplied operator, metric, domain and isolated spectral slab; it does not select those data physically.

## Schur–Feshbach reduction and error control

Let $`L`$ be the full internal generator and write
``` math
L =
\begin{pmatrix}
P_0 L P_0 & P_0 L Q \\
Q L P_0 & Q L Q
\end{pmatrix},
\qquad Q=1-P_0.
```

The effective generator on $`\mathcal H_0`$ is given by the Schur–Feshbach map
``` math
L_{\mathrm{eff}}
=
P_0 L P_0
-
P_0 L Q (Q L Q)^{-1} Q L P_0.
```

Under the stated complementary inverse and off-diagonal operator bounds, the Schur–Feshbach correction obeys
``` math
\|P_0 L Q (Q L Q)^{-1} Q L P_0\|
\;\le\;
C\,\lambda_Q^{-1},
```
for some constant $`C`$ independent of infrared data.

## Harmonic representatives and normalization

<div class="definition">

**Definition 15** (Twistor-corner harmonic representatives). For $`a=2,3`$, fix a cohomology class together with its period normalization, the internal metric, and a gauge condition. Let $`\omega_a^{(0)}`$ denote its harmonic representative in $`\mathcal H_0`$. Hodge theory fixes the harmonic representative of the fixed class; the period condition, rather than unit $`L^2`$ normalization, fixes its scale.

</div>

<div class="remark">

*Remark 16*. The abelian overlap $`I_1`$ remains fixed by the explicit $`S^1_{\mathrm{cen}}`$ normalization $`I_1=2\pi R_1`$ in <a href="#eq:I1" data-reference-type="eqref" data-reference="eq:I1">[eq:I1]</a>; the twistor construction does not replace that declared convention.

</div>

## Leading–order overlap integrals

<div class="definition">

**Definition 17** (Leading–order overlaps). The leading–order nonabelian overlap integrals are defined by
``` math
I_a^{(0)} := \int_{B_a}
w_a^{(0)}
\langle \omega_a^{(0)}, \omega_a^{(0)} \rangle \, d\mu_{B_a},
\qquad a=2,3.
```

</div>

These depend on the massless coherent geometry, the fixed periods, and the gauge-kinetic weights. The twistor representation alone does not select those normalization data.

## Control of overlap deviations

Let $`I_a`$ denote the full weighted gauge-kinetic overlaps defined above.

<div class="lemma">

**Lemma 18** (Conditional overlap stability under coherent truncation). *Compare the two descriptions in a common Hilbert space $`H`$. Write the overlap as $`\langle Pu,NW Pu\rangle`$, where $`P`$ is the projector, $`u`$ the period-normalized input and $`W,N`$ encode the weight and measure density. Use the same convention at leading order. Assume that the four norms are bounded in both descriptions by $`M>0`$ and each difference by $`D/\lambda_Q`$, where $`D,\lambda_Q>0`$. Use the operator norm on maps and the Hilbert norm on inputs. Then $`C_a=6M^5D`$ suffices for
``` math
|I_a - I_a^{(0)}| \;\le\; C_a\,\lambda_Q^{-1},
\qquad a=2,3.
```*

</div>

<div class="proof">

*Proof.* For example, use complex $`L^2(d\nu)`$ and bounded multiplication operators for $`w`$ and $`m=d\mu/d\nu`$. The expectation equals $`\int m w\,|Pu|^2\,d\nu`$. Multiplication has operator norm at most the essential supremum, also for the difference between densities. A varying internal metric must be transported to this common space or included in the weight estimate.

Put $`d=D/\lambda_Q`$. In the product $`Ax`$, the difference splits as $`A(x-x_0)+(A-A_0)x_0`$. Thus $`Pu`$, $`WPu`$, $`NWPu`$ have respective norms at most $`M^2,M^3,M^4`$ and differences at most $`2Md,3M^2d,4M^3d`$. Subtraction in both slots of the pairing and Cauchy–Schwarz give $`2Md\,M^4+M^2\,4M^3d=6M^5d`$. A complementary inverse bound alone supplies neither the period normalization nor these four estimates. ◻

</div>

## Twistor-corner $`\Theta`$–closure at leading order

At the common-scheme point $`Q=M_t`$ write the selected centers and quoted half-widths as
``` math
(t_2,t_3)=(0.5110273,0.158335),\qquad
 (d_2,d_3)=(0.0001231,0.001098).
```
Use the two intervals as separate tests. This convention makes no claim about their joint confidence level.

<div class="theorem">

**Theorem 19** (Twistor-corner $`\Theta`$–closure condition). *Assume twistor-corner admissibility and the preceding estimates with a fixed $`I_1=2\pi R_1>0`$. For each $`a=2,3`$ set $`e_a=C_a/\lambda_Q`$. Some scalar correction of size at most $`e_a`$ to $`I_a^{(0)}`$ meets the selected target interval exactly when
``` math
\left|I_a^{(0)}/I_1-t_a\right|\le d_a+e_a/I_1.
```
These inequalities are necessary for the full coefficients to meet both targets.*

</div>

<div class="proof">

*Proof.* A candidate full coefficient must lie in both $`[I_a^{(0)}-e_a,I_a^{(0)}+e_a]`$ and $`[I_1(t_a-d_a),I_1(t_a+d_a)]`$. The larger lower endpoint lies below or at both upper endpoints precisely under the displayed inequality. It then supplies a witness. ◻

</div>

<div class="remark">

*Remark 20*. A violation rejects the combined inputs and certified bounds at the stated scale. A miss of the central value alone does not. Feasibility in each interval need not yield corrections from a single geometry. Without a numerical $`C_a/\lambda_Q`$ the comparison remains conditional.

</div>

## Scope

This section does not claim that the twistor corner describes the full physical gauge sector. It provides a conditional computational corner in which $`I_2`$ and $`I_3`$ are well defined after the metric, periods, weights, and perturbation bounds have been supplied.

# Scale separation and withdrawn legacy calibration

The scale $`Q=M_t`$ used above is a renormalization/matching coordinate. It does not determine the physical internal gap, compactification radius, proper-time filter, Planck scale, Hubble scale, or primordial tensor amplitude. The former identifications
``` math
Q\sim E_{\mathrm{gap,min}}\sim\tau_0^{-1/2}
```
were additional calibrations tied to the invalid $`4.2`$–$`5~\mathrm{TeV}`$ crossing and are withdrawn.

The dimensionless spectral inequalities in the preceding sections remain conditional geometric statements. Converting them to SI or external energy units requires an independently selected action normalization and a theorem relating the internal operator spectrum to physical propagator poles or response scales. No cosmological or quantum-gravity bound is inferred in this paper.

# Falsifiability and status

At the profile tier, the direct test is whether a specified internal geometry, with its measure and harmonic normalization fixed independently of the gauge targets, emits the two ratios in <a href="#eq:targets" data-reference-type="eqref" data-reference="eq:targets">[eq:targets]</a> within the propagated covariance. If the geometry is fitted to those ratios, the result is instead a realization and round-trip consistency check.

The old cosmological and Gaussian quantum-gravity discriminators are removed because their physical scale identification is not derived here. The current broader MTT repository closes embedded renormalized-Standard-Model equivalence at the adopted one-shared-physical-primitive/profile standard. That successor does not turn the present overlap targets into zero-knob predictions and does not derive standard perturbative quantization from MTT.

# A scale test after the overlap ratios are specified

An overall normalization of the overlap integrals cannot correct a mismatch in a ratio. There is also a way to test an unknown common matching scale without assigning a probability law to that scale. For the adopted shape let $`a`$ be the proposed value of $`g_2^2/g_1^2`$, the reciprocal of the first ratio above. Take $`g_1^2=5g_Y^2/3`$, $`\ell=\log(\mu/\mu_0)`$, and use the one-loop continuation and boundary rectangle in . The residual $`R=g_1^{-2}-a g_2^{-2}`$ satisfies
``` math
R(\ell)=R(0)-\frac{41/10+19a/6}{8\pi^2}\ell.
```
For $`1.95684\le a\le1.95685`$ the slope magnitude exceeds $`0.13`$, while $`|R(0)|<0.0098`$. A possible match must therefore lie inside $`|\ell|<0.076`$.

This restriction uses the measured comparison rectangle. It is not a new inference of the gauge shape. Its value is that the scalar inequalities of fail throughout the remaining interval under their respective hypotheses. A change of scale alone cannot implement that common normalization. A geometric proposal with a threshold must specify both the spectrum producing the threshold and its effect on the scalar comparison.

# Does a distribution of shared repair times help?

Consider the additional requirement that the selected bosonic weight also describe a density transported by the unchanged odd particle interaction. We do not make that identification in the coupling–overlap formula. The charged phase link at an invertible time gives the necessary test $`5a-2b\le9`$ of , for $`a=K_1/K_2,\ b=K_3/K_2`$, using the normalized abelian coefficient. This allows a fairly general test of a possible remedy.

Use the same costs as :
``` math
\begin{align*}
 G_c&=52885889/2104433760,\qquad
 T=\tfrac14\log\big(4\sin^2(79\pi/448)\big),\\
 C_c&=14/3+(6/7)T G_c,\qquad
 L=3+T+\tfrac34(C_c-14/3),\qquad E=L+C_c .
\end{align*}
```
For a probability measure on nonnegative times $`t`$, put $`f(s)=\int e^{-st}\,d\mu(t)`$, $`x=f(E)`$, $`y=f(L)`$. The given weights yield, up to a common factor,
``` math
(K_1,K_2,K_3)=
 \big((108x+54y+54)/5,\,54x+18y,\,54x\big).
```
Thus the necessary test is $`9x+2y\ge1`$. Retain only the common ground condition $`f(15)=1/448`$ on the distribution. Since $`0<L<E<15`$, apply strict concavity of the two powers $`E/15,L/15`$ to the same random variable $`e^{-15t}`$:
``` math
9x+2y\le 9(1/448)^{E/15}+2(1/448)^{L/15}
             <0.97680541 .
```
The optimum is the single time, not a mixture. In fact the root of $`9e^{-Et_*}+2e^{-Lt_*}=1`$ lies between $`0.40221294`$ and $`0.40221295`$. The common ground value would have to be at least $`e^{-15t_*}>0.00239782>1/448`$. The arithmetic uses enclosing intervals .

No choice of width, tails or number of atoms at this fixed ground value repairs the extra identification. Separate laws for the two costs, new contributions to the coefficients, or a different kinetic operator are outside this calculation. The fitted common-scale ratios remain targets, not independent predictions from the distribution.

# Conclusion

The coupling–overlap formula survives as a conditional dimensional-reduction identity. Its numerical implementation is now placed in one selected multi-loop common scheme at $`Q=M_t`$, yielding
``` math
I_2/I_1=0.5110273\pm0.0001231,\qquad
 I_3/I_1=0.158335\pm0.001098.
```
The full covariance provenance is retained, and the absence of a public joint fifteen-coordinate likelihood is stated explicitly.

The former $`5~\mathrm{TeV}`$ crossing, the geometry calibrated to its ratios, and the identification of that scale with an internal gap, proper-time cutoff, or cosmological scale are not results of this revision. Revised Papers II–V retain the corresponding calibrated, conditional and round-trip roles. This paper therefore supplies a reproducible profile target and a precise geometric test, not a unique first-principles prediction of gauge couplings or internal geometry.

# Selected-source results and this paper’s boundary

The eta9 imports are owned contextually by *Flux Compactifications in Heterotic String Theory*, in the sections on the selected source and the integral comparison, and completed local tests and the global endpoint. Gate 1 closes the original-Jacobian campaign at all 30 groups and 225 selected columns . This is an exact finite source calculation, not the global integral meridian, the 248-coordinate readout or the analytic Deligne class $`\beta_{\mathbb C}`$.

The completed three-cycle transport has independent cycles with Gram matrix $`-2I_3`$ and zero detected affine pairings . Its scope is a non-detecting subsystem: it does not prove global triviality of the twist, and rerunning that same subsystem is not the missing detection theorem. Neither this conclusion nor the finite gate identifies an auxiliary Circle–Lens–Nil model with the physical q79 topology.

The large-gauge result is owned by *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows*, in its subsection on the rank-zero large-gauge kernel. It gives an injective immersion $`b_{K3}:\mathbb R^2\to\mathbb T^{20}`$ with dense nonclosed image . Rank zero counts periodic gauge identifications, not source coordinates or physical modes. It removes a kernel ambiguity without requiring numerical periods, but does not provide kinetic normalization, the selected shared-circle action or the unrelated eta9 affine lift.

For Paper I, none of these results selects the period-normalized modes, gauge-kinetic weights or action scale that would emit the two measured overlap targets. A rank-zero gauge kernel is not zero-input gauge prediction. The selected eta9 local source tube is also not a useful-width global transport certificate. The established one-shared-primitive Standard Model profile closure remains retained; the stricter source-independent overlap prediction is a different question.

#### Which overlap is being measured?

The mixed coefficient $`1/27`$ in the two-route Green calculation of *The Proto-Spinor*, working version 16, is a pairing with the inverse of a finite Weyl Laplacian on centred inputs. In a transport-covariant isometric comparison it fixes a common diagonal plane. It does not fix a kinetic integral on a weak or colour support. Even on that plane, changing the positive kinetic weight of a gauge profile changes its kinetic integral without changing the centred coefficient. The necessary extra input is an isometry identifying the two experiments including their measures, not another rounding of the number $`1/27`$.

There is an earlier admissibility check if the physical source is to come from the marked spectral surface. The flux audit (working version 10) conditionally excludes a single signed matching under its period orbit and divisor comparisons. The calibrated profile here makes no assumption that this particular line exists.

The managed evidence block below retains its earlier frozen profile snapshot. Its historical source-status labels do not supersede the current exact, local and open boundaries just stated or reopen the retained hidden-HYM existence and shared-primitive Standard Model results.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

This paper uses the common-scheme precision transport, electroweak row, HYM certificate, and global profile audit to define and check its gauge-overlap targets. Flavor and neutral packets are neighboring profile context rather than inputs to the local overlap identity. The geometric source and zero-knob upgrade remain open.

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

- (*profile replay*).

  Twelve-obligation embedded renormalized-SM equivalence audit.

- (*numeric certified*).

  Weighted-theta Fourier-tail and Wiener contraction certificate.

- (*profile replay*).

  Fifteen measured source coordinates, Jacobian and covariance transport.

- (*profile replay*).

  Eight-coordinate SMDR output with positive-definite 8x8 covariance.

- (*derived exact*).

  Promoted P_EW source row at the declared one-shared-primitive standard.

= by -

#### Corpus-state cross-checks.

- (*profile replay*).

  Versioned Yu, Yd, Ye and lambda_H profile packet.

- (*numeric certified*).

  Three selected CKM profile rows and uncertainty comparison.

- (*derived exact*).

  Promoted direct K_threshold.Omega_H.lambda row.

- (*derived exact*).

  E6 Qpsi matter/exotic QCD anomaly cancellation audit.

- (*profile replay*).

  Measured two-splitting neutrino profile, masses and Dirac Yukawa rows.

- (*derived exact*).

  Sparse 27x27 qutrit-Weyl left-action realization.

= by -

#### Open boundary (not evidence of closure).

- (*open*).

  Current 2/9 strict no-knob upgrade ledger.

No imported row changes theorem ownership or promotes a neighboring claim: all local statements retain their stated hypotheses, domains, and limitations.

<div class="thebibliography">

99 Particle Data Group (PDG), Review of Particle Physics (declared electroweak inputs). M. E. Machacek and M. T. Vaughn, “Two-loop renormalization group equations in a general quantum field theory,” Nucl. Phys. B222 (1983) 83–103. T. Kato, *Perturbation Theory for Linear Operators*, Springer (1995). P. Nero, *Modal Triplet Theory: Foundation* (MTT corpus). P. Nero, *Modal Triplet Theory: Quantum Amplitudes from Modal Geometry* (MTT corpus). P. Nero, *Twistor Encodings as High-Coherence Limits of Modal Triplet Theory* (MTT corpus). P. Nero, *Selected eta9 original-Jacobian Gate 1 campaign* (2026). Frozen source at curated manifest commit `f141a20e a23c5c3f f19cc216 1c0e226e 29ade8a7`: [source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/eta9_gate1_campaign/artifact.json).

P. Nero, *Complete selected three-cycle non-detection decision* (2026). Frozen source at curated manifest commit `f141a20e a23c5c3f f19cc216 1c0e226e 29ade8a7`: [source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/eta9_three_cycle_b96_nondetection/artifact.json).

P. Nero, *Selected K3 rank-zero large-gauge kernel* (2026). Frozen source at curated manifest commit `f141a20e a23c5c3f f19cc216 1c0e226e 29ade8a7`: [source artifact](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_bk3_rank_zero_kernel/artifact.json).

P. Nero, *From Modal Triplet Theory to a Standard-Model Sector Exact Finite Structure, Profile-Level Equivalence, and the No-Knob Boundary*, Zenodo, version 13 (2026). <https://doi.org/10.5281/zenodo.16950516> P. Nero, *Execution of Modal Triplet Theory I: Gauge, HYM, Threshold, and Axion Status after Profile-Standard SM Closure*, Zenodo, version 8 (2026). <https://doi.org/10.5281/zenodo.18262313> P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>

</div>
