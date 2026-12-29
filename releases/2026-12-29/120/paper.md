---
abstract: |
  This paper formulates a projection-first dark-sector hypothesis within Modal Triplet Theory (MTT) and identifies exactly what would be required to turn it into a physical model. The retained idea is that a reduced description may have an availability profile in which statistical or relational encodings remain usable while more local encodings do not. We prove, however, that an availability profile alone cannot determine a stress-energy tensor, a modified field equation, an equation of state, or a perturbation spectrum. In particular, statistical encoding does not imply cold, pressureless, collisionless matter, and relational encoding does not imply accelerated expansion.

  We therefore replace the former identification of dark matter with E9 and dark energy with E8 by two explicit hypotheses. Each requires a selected covariant source map or a selected diffeomorphism-invariant effective action. We derive the associated conservation condition and state separate background, linear-perturbation, lensing, cluster-collision, cosmic-microwave-background, baryon-acoustic-oscillation, structure-growth, and equation-of-state gates. The current MTT result is consequently an organized candidate taxonomy and a completion contract, not a derivation of the observed dark sector. A rotating profile, a stored response and a stationary residual require distinct stress and stability tests.
bibliography:
- main.bib
current_version: "v7"
date: 29 December 2026
generated_from_main_tex_sha256: b54041d5eda905b8f65c6bf2f8ce30271eca12bf797d7059c6dd493914d03cb5
paper_id: the-modal-triplet-theory-program-d1-the-dark-sector-as-d93ac707
release_state: edition
title: "The Modal Triplet Theory Program D1: A Projection-First Dark-Sector Hypothesis and Its Covariant Completion Contract"
author:
- Peter Nero
---

# Revision note: Version 7

**Supersedes.** Version 6.

**Reason.** A quiet particle reading, stored geometric motion and negative homogeneous pressure can be confused with one physical source.

**Resolution.** Test the three interpretations separately, including redistribution at fixed specific charge.

**Retained content.** The projection-first hypotheses and the independent requirements for pressure, lensing and cosmological data are unchanged.

**Remaining boundary.** The example supplies neither a dark component nor a selection law for its evolution.

# How to Read Program D1

This paper does not propose that an encoding label is a new cosmological substance. It asks whether a pre-projection availability law could eventually produce an effective source that observers would otherwise describe as dark matter or dark energy. The distinction between the availability law and its gravitational image is the organizing idea of the paper.

## Object picture: a mask is not a source

An availability profile $`\alpha(x)`$ can be pictured as a spacetime-dependent mask recording which reduced descriptions pass their contracts near $`x`$. Knowing the mask does not say how much energy is present, how it moves, or how it gravitates. Those answers require a second map,
``` math
\alpha\ \hbox{and pre-projection data}
 \longmapsto
 S_{\rm enc}\ \hbox{or}\ \mathcal E_{\mu\nu},
```
followed by variation or field equations. The availability-only non-selection theorem proves that many inequivalent second maps can share exactly the same mask.

## A deliberately non-selected example

For orientation only, suppose one promoted a scalar availability coordinate $`\alpha`$ to a dynamical field and freely chose
``` math
S_{\rm toy}
 =
 \int_{Y_4}\sqrt{-g}
 \left(
 -\frac{Z}{2}g^{\mu\nu}\partial_\mu\alpha\,\partial_\nu\alpha
 -V(\alpha)
 \right)d^4x .
```
Its stress tensor would be
``` math
T_{\mu\nu}^{\rm toy}
 =
 Z\,\partial_\mu\alpha\,\partial_\nu\alpha
 g_{\mu\nu}
 \left(
 -\frac{Z}{2}(\partial\alpha)^2-V(\alpha)
 \right),
```
and its equation of motion would depend on the freely chosen $`Z`$ and $`V`$. Different choices can yield different pressures, sound speeds, stability properties, and expansion histories while leaving the verbal label “availability” unchanged.

This toy action is not an MTT dark-sector proposal and supplies no evidence for one. Its purpose is to make the missing source theorem concrete: MTT would have to select the functional form and its parameters from upstream data rather than choose them to reproduce cosmology.

## Argument map

Sections 2 and 3 define the status and availability data. Section 4 proves that those data do not select ontology or dynamics. Section 5 states the two legitimate promotion routes: an effective source action or a modified metric equation. Sections 6 and 7 list the independent dark-matter and dark-energy tests that a completed route must pass. Sections 8–11 delimit the interpretation, connect it to current MTT results, order the research program, and state falsifiers. The readiness scale should be read cumulatively: closing DS0 does not partially close the equations or data analyses at DS1–DS5.

# Status, Purpose, and Logical Tier

Observations constrain a successful cosmological model through several independent channels. The cosmic microwave background (CMB), baryon acoustic oscillations (BAO), weak lensing, galaxy clustering, supernova distances, and cluster collisions do not merely ask whether an additional gravitational effect exists; together they constrain its background evolution, perturbations, clustering, lensing response, and interactions .

The purpose of this paper is narrower. It asks whether restrictions on the availability of reduced encodings could organize candidate explanations of dark-sector phenomenology. The answer is:

> *possibly as a hypothesis, but not from encoding absence alone.*

<div class="remark">

*Remark 1* (Current status). The results proved here are classification and non-identifiability results. No selected MTT action, covariant dark-sector stress tensor, cosmological solution, likelihood, or held-out numerical prediction is supplied. Thus this paper is interpretive and diagnostic. It is not a replacement for $`\Lambda`$CDM, particle dark matter, or a specified modified-gravity theory.

</div>

The central correction to version 1 is the distinction between three claims:

1.  an encoding is unavailable in a reduced description;

2.  a covariant source or modified field equation is selected;

3.  that dynamics reproduces the observed dark-sector data.

Claim (i) does not imply (ii), and claim (ii) does not imply (iii).

## Position in the MTT program

Program C distinguishes spacetime coordinates, internal bundles, connections, operators, spectral projectors, and reduced descriptions as different typed objects . This paper adopts that discipline. An “encoding” is not a substance, a coordinate, a stress tensor, or an interaction merely because the same verbal label occurs in several descriptions.

The D-layer is therefore downstream of the following missing construction:
``` math
\text{MTT source data}
\longrightarrow
\text{selected covariant dynamics}
\longrightarrow
\text{cosmological observables}.
```
The first arrow is not supplied by naming an E8 or E9 regime.

# A Typed Encoding-Availability Hypothesis

## Spacetime and availability data

Let $`(Y_4,g)`$ be a time-oriented Lorentzian spacetime. Let
``` math
\mathcal E=\{E_1,\ldots,E_9\}
```
denote a fixed catalogue of reduced encoding types. Nothing in this notation identifies an $`E_i`$ with a physical field or source.

<div class="definition">

**Definition 2** (Availability profile). An *availability profile* is a map
``` math
\alpha:Y_4\longrightarrow \mathcal A,
```
where $`\mathcal A`$ records which encoding contracts are satisfied in each region. In the simplest bookkeeping model, $`\mathcal A\subseteq\{0,1\}^9`$; a continuous profile may instead take values in $`[0,1]^9`$ once a quantitative availability functional has been defined.

</div>

<div class="definition">

**Definition 3** (Available encoding). An encoding $`E_i`$ is available on an open set $`U\subseteq Y_4`$ if its declared domain, codomain, overlap, locality, and stability conditions are all satisfied on $`U`$. It is unavailable if at least one declared condition fails.

</div>

<div class="remark">

*Remark 4*. Availability is relative to an explicit encoding contract. It is not an observer-independent physical scalar until a law defining $`\alpha`$ from pre-projection data has been supplied.

</div>

## The E8 and E9 labels

For the present hypothesis, E8 and E9 have only the following meanings.

<div class="definition">

**Definition 5** (Relational profile, E8). An E8 profile retains a declared set of relations or transition data while some specified local descriptions are unavailable.

</div>

<div class="definition">

**Definition 6** (Statistical profile, E9). An E9 profile retains a probability measure, state, or ensemble functional on a declared measurable state space while some specified local descriptions are unavailable.

</div>

The measure or state in the E9 definition is mandatory. Calling a description “statistical” without specifying its measurable space and probability law does not define an encoding.

<div class="proposition">

**Proposition 7** (Availability is not ontology). *Neither $`\alpha_i=0`$ nor $`\alpha_i=1`$ determines the existence or absence of a particle, field, fluid, stress tensor, or metric degree of freedom.*

</div>

<div class="proof">

*Proof.* The codomain of $`\alpha`$ records satisfaction of descriptive contracts. Particle content, fields, fluids, and metric dynamics belong to different typed spaces. No map from $`\mathcal A`$ to any of those spaces has been given, so no such conclusion follows. To see the freedom explicitly, hold the profile fixed and append five binary entries recording whether the proposed completion includes each of the five kinds of object above. The unrestricted product permits either value in any entry at the same profile, even after $`\alpha_i`$ is fixed to zero or one. These are formal extensions of the data. They need not be physically viable models. ◻

</div>

# The Availability-Only Non-Selection Theorem

The main mathematical result of this revision is that the old physical identifications were underdetermined.

<div id="thm:nonselection" class="theorem">

**Theorem 8** (Availability-only non-selection). *Let $`(Y_4,g)`$ and an availability profile $`\alpha`$ be fixed. If the premises place no condition on an action, field equation, or source map, then they do not select a unique gravitational source or spacetime dynamics.*

</div>

<div class="proof">

*Proof.* Keep the same $`(Y_4,\alpha)`$. One admissible completion may assign no additional action,
``` math
S_{\rm enc}^{(0)}[g,\alpha]=0,
\qquad
T_{\mu\nu}^{(0)}=0.
```
A second completion may assign
``` math
S_{\rm enc}^{(\Lambda)}[g,\alpha]
=-\int_{Y_4}\sqrt{-g}\,\Lambda_{\rm eff}\,d^4x,
\qquad
T_{\mu\nu}^{(\Lambda)}
=-\Lambda_{\rm eff}g_{\mu\nu},
```
where
``` math
T_{\mu\nu}
:=-\frac{2}{\sqrt{-g}}
\frac{\delta S_{\rm enc}}{\delta g^{\mu\nu}}.
```
Both completions have the same availability profile, yet their sources and metric equations differ whenever $`\Lambda_{\rm eff}\ne0`$. Therefore availability data alone do not select the source or dynamics. This conclusion can also be checked directly at the level of source maps. At fixed nonzero metric $`g`$, allow the constant assignments $`0`$ and $`-g`$ in the space of tensor fields. A residual equation $`r-T=0`$ accepts $`r=0`$ under the first assignment and rejects it under the second. This comparison does not require the two equations to have a common metric solution. ◻

</div>

The theorem is constructive in the negative sense: it displays two completions with identical descriptive data and different gravitational consequences. It therefore identifies exactly what a successful continuation must add. A proposed source map must be independently selected strongly enough to exclude at least one of these alternatives and every other completion allowed by the same premises.

<div class="corollary">

**Corollary 9** (No source from absence). *The unavailability of local encodings does not by itself source curvature.*

</div>

<div class="corollary">

**Corollary 10** (No dark-sector identification from labels). *An E9 label alone does not derive dark matter, and an E8 label alone does not derive dark energy.*

</div>

For the first corollary the identically zero additional source remains permitted wherever a flag is off. In a weighted action term $`w(s)L(s)`$, a weight identically zero near the variation point gives zero first variation there. The single value $`w(0)=0`$ is insufficient, as $`w(s)=s`$, $`L(s)=1`$ shows. For the second corollary one may append independent dark matter and dark energy indicators to the same descriptive record. All four binary pairs are allowed until further conditions relate these indicators to the record.

## Why E9 does not imply cold dark matter

A statistical state can describe many inequivalent effective media. At the level of a homogeneous stress tensor,
``` math
T_{\mu\nu}=(\rho+p)u_\mu u_\nu+p g_{\mu\nu}+\pi_{\mu\nu},
```
the E9 label fixes none of $`\rho`$, $`p`$, $`u^\mu`$, or $`\pi_{\mu\nu}`$.

<div class="proposition">

**Proposition 11** (Equation-of-state underdetermination). *The existence of an E9 statistical encoding does not imply
``` math
p=0,\qquad c_s^2=0,\qquad \pi_{\mu\nu}=0,
```
and hence does not imply cold, pressureless, collisionless behavior.*

</div>

<div class="proof">

*Proof.* Probability measures exist for dust, radiation, warm fluids, interacting fluids, and systems with anisotropic stress. These descriptions share the property “statistical” but have different equations of state, sound speeds, collision terms, and perturbation evolution. The label therefore cannot select one of them.

For example, retain the same two equally probable states in both descriptions. Their expectation functional $`E(X)=(X_1+X_2)/2`$ is positive, linear and normalized. At density $`\rho>0`$, assign pressure readings $`(2k\rho,0)`$. Then
``` math
p=E(2k\rho,0)=k\rho,\qquad \frac{dp}{d\rho}=k.
```
The choices $`k=0`$ and $`k=1/3`$ distinguish both the pressure and the barotropic sound speed squared in units with $`c=1`$. The state also permits a separate trace-free spatial stress with diagonal $`(\rho/6,-\rho/6,0)`$ if isotropy is not imposed. Changing the constitutive assignment preserves the statistical data. No microscopic collision law has been derived from this example. ◻

</div>

## Why E8 does not imply acceleration

For a spatially homogeneous and isotropic solution of Einstein gravity,
``` math
\frac{\ddot a}{a}
=-\frac{4\pi G}{3}(\rho+3p)+\frac{\Lambda}{3}.
```

<div class="proposition">

**Proposition 12** (Acceleration is dynamical). *An E8 relational encoding does not determine the sign of $`\ddot a`$.*

</div>

<div class="proof">

*Proof.* The sign depends on the source combination $`\rho+3p`$, a cosmological term, or the corresponding terms in a modified metric equation. The definition of E8 specifies none of them. The same E8 profile is therefore compatible with accelerating, coasting, or decelerating solutions.

For explicit witnesses retain only the time order on $`t>0`$ as relational data, with a specified local description unavailable. Take flat expanding models with $`8\pi G/3=1`$ and $`\Lambda=0`$. Set
``` math
a=t^k,\qquad \rho=\frac{k^2}{t^2},\qquad
 p=\frac{2k/3-k^2}{t^2}.
```
Direct differentiation gives
``` math
(\dot a/a)^2=\rho,\qquad
 \ddot a/a=k(k-1)/t^2=-(\rho+3p)/2.
```
Thus $`k=1/2,1,2`$ give negative, zero and positive acceleration with identical retained order. The metrics differ. This example tests the E8 label alone, without retaining metric data that already fix the acceleration. ◻

</div>

# The Covariant Completion Contract

A physical promotion requires one of two typed routes.

## Route A: an effective source action

Specify fields or source variables $`\chi`$. If the availability profile is dynamical, include it among those variables and specify its equation of motion. A diffeomorphism-invariant functional then has the form
``` math
S_{\rm enc}[g,\chi,\alpha]
```
and equations obtained by varying all dynamical arguments. Define
``` math
T_{\mu\nu}^{\rm enc}
:=-\frac{2}{\sqrt{-g}}
\frac{\delta S_{\rm enc}}{\delta g^{\mu\nu}}.
```
The metric equation may then take the form
``` math
G_{\mu\nu}+\Lambda g_{\mu\nu}
=8\pi G\left(T_{\mu\nu}^{\rm visible}
+T_{\mu\nu}^{\rm enc}\right).
```

<div id="thm:conservation" class="theorem">

**Theorem 13** (On-shell covariant conservation). *Use the Levi–Civita connection and assume a positive $`C^1`$ volume density, symmetric $`C^1`$ stress, and the stated first variation for compactly supported infinitesimal diffeomorphisms. If $`S_{\rm enc}`$ is diffeomorphism invariant and the Euler–Lagrange equations hold for every spacetime-dependent nonmetric argument, including $`\alpha`$ when it is dynamical, then
``` math
\nabla^\mu T_{\mu\nu}^{\rm enc}=0.
```*

</div>

<div class="proof">

*Proof.* Use a coordinate neighborhood diffeomorphic to $`\mathbb R^4`$ and write $`w=\sqrt{-\det g}>0`$. Fix $`\nu`$ and take $`\xi=\psi\partial_\nu`$ for a smooth compactly supported $`\psi`$. The action is constant along its flow. Under the convention $`\delta g^{\mu\lambda}=-2\nabla^{(\mu}\xi^{\lambda)}`$, symmetry of the stress cancels the factor $`1/2`$ in the metric variation. Write $`T=T^{\rm enc}`$. The nonmetric terms vanish on shell, leaving
``` math
0=\int \left[wT^\mu{}_\nu\,\partial_\mu\psi+
        wT^\mu{}_\lambda\Gamma^\lambda_{\mu\nu}\psi\right]\,d^4x .
```
Integrate the first term by parts. The resulting continuous coefficient of $`\psi`$ vanishes for every test, hence pointwise. Since $`\partial_\mu w=w\Gamma^\lambda_{\mu\lambda}`$ this gives
``` math
0=w^{-1}\partial_\mu(wT^\mu{}_\nu)
        -T^\mu{}_\lambda\Gamma^\lambda_{\mu\nu}
   =\nabla_\mu T^\mu{}_\nu .
```
Metric compatibility gives the displayed conclusion. In the same convention an additional first variation $`\int w B_\nu\psi\,d^4x`$ would instead give $`\nabla_\mu T^\mu{}_\nu=B_\nu`$. ◻

</div>

<div class="remark">

*Remark 14* (External availability profiles). If $`\alpha`$ is prescribed rather than varied, its Euler–Lagrange response does not vanish in the Noether identity. Separate conservation of $`T_{\mu\nu}^{\rm enc}`$ then need not hold. A completed model must either make $`\alpha`$ dynamical, prove that its response term vanishes on the claimed background, or state the resulting covariant exchange law.

</div>

## Route B: a modified metric equation

Alternatively, specify a covariant tensor
``` math
\mathcal E_{\mu\nu}[g,\alpha,\chi]
=8\pi G\,T_{\mu\nu}^{\rm visible}.
```
This route must state its initial-value problem, propagating degrees of freedom, stability conditions, and divergence identity. In particular, consistency requires
``` math
\nabla^\mu \mathcal E_{\mu\nu}=0
```
on the declared solution space, or an explicitly balanced exchange equation.

<div class="remark">

*Remark 15*. Calling the proposal “unchanged gravity” commits it to Route A with a nonzero effective source. Calling it “not a new source” generally commits it to Route B. Version 1 implicitly used both descriptions. A completed model must choose and execute one.

</div>

## Selection and parameter provenance

Whichever route is used, an MTT derivation must provide:

1.  the domain and codomain of the source map;

2.  the pre-projection data on which it depends;

3.  the selector that fixes its functional form;

4.  all dimensional scales and dimensionless parameters;

5.  the conservation or exchange identity;

6.  a well-posed and stable evolution problem;

7.  an observable map and uncertainty model;

8.  a separation of fitted, calibrated, and held-out quantities.

A freely chosen action that reproduces cosmology would be a legitimate effective model, but not yet an MTT selection theorem.

Route A and Route B are not merely different notations. Route A retains the Einstein tensor and attributes the additional effect to a covariantly controlled source. Route B changes the metric equation itself and may change the propagating gravitational degrees of freedom. Their perturbation, stability, and observational calculations can therefore differ even when they are arranged to share one homogeneous expansion history.

# Dark-Matter Promotion Gates

The corrected hypothesis is:

<div id="conj:dm" class="conjecture">

**Conjecture 16** (E9 dark-matter hypothesis). There exists a selected MTT source construction whose relevant reduced description factors through an E9 statistical state and whose effective dynamics pass the dark-matter gates below.

</div>

This conjecture does not say that dark matter *is* missing description. It proposes a possible factorization of a future source law.

## Background and perturbation requirements

At minimum, a candidate must derive a background density and pressure and the linear perturbation variables
``` math
\delta\rho,\quad \delta p,\quad \theta,\quad \pi_{\mu\nu}.
```
To reproduce a cold-dark-matter limit over a stated range, it must show, with error bounds,
``` math
|w|=\left|\frac{p}{\rho}\right|\ll1,\qquad
c_s^2=\frac{\delta p}{\delta\rho}\ll1,
```
and control anisotropic stress and any collision or drag term. These properties cannot be inserted by redefining “statistical.”

## Independent observational gates

The candidate must be executed against:

1.  **CMB:** acoustic-peak heights, lensing, and the transfer functions through recombination;

2.  **BAO and growth:** background distances and growth observables such as $`f\sigma_8`$;

3.  **weak and strong lensing:** the relation between dynamical and lensing potentials;

4.  **cluster collisions:** spatial offsets among lensing mass, galaxies, and baryonic gas, including Bullet-Cluster-type systems ;

5.  **nonlinear structure:** halo abundance, profiles, substructure, and the matter power spectrum;

6.  **local tests:** any transition scale at which the proposed availability law changes behavior.

Planck’s CMB analysis constrains a successful baseline model far beyond a generic statement of gravitational clustering . DES weak-lensing and galaxy-clustering analyses add independent structure-growth information . Passing only rotation-curve or direct-detection considerations is therefore insufficient.

#### A pressureless difference is a weaker target.

In the finite rotating example of *Projection-First Dark-Sector Diagnostics*, hold the geometric reading at $`3/4`$ and choose a potential $`W`$ with $`W'(3/4)=1/3`$. Relative to the static state, the kinetic and potential increments agree. For homogeneous scalar stress their sum and difference therefore give
``` math
\Delta e=\Omega_0 |h|,\qquad \Delta p=0,\qquad
 \Omega_0^2=(9+2\sqrt2)/2 ,
```
where $`h`$ is the angular charge density in comparison units. This is a nonzero example when $`h\ne0`$, but the reference stress has not disappeared. None of the equations imply that the increment clusters, that it follows the matter velocity or that it has the observed abundance.

# Dark-Energy Promotion Gates

The corrected second hypothesis is:

<div id="conj:de" class="conjecture">

**Conjecture 17** (E8 dark-energy hypothesis). There exists a selected MTT source or metric construction whose relevant reduced description factors through E8 relational data and whose effective dynamics pass the dark-energy gates below.

</div>

## Background requirement

Under Route A in Einstein gravity, accelerated expansion requires an effective source satisfying
``` math
\rho_{\rm eff}+3p_{\rm eff}<0
```
over the relevant epoch. Under Route B, the modified metric terms must imply the corresponding acceleration while preserving consistency and stability. The function $`H(z)`$ or an equivalent background solution must be derived.

## Perturbations and stability

The model must also specify dark-sector perturbations or prove their absence. It must control:
``` math
\delta\rho_{\rm eff},\quad
\delta p_{\rm eff},\quad
c_s^2,\quad
\pi_{\mu\nu},
```
as applicable, and exclude ghost, gradient, and unacceptable strong-coupling instabilities on its claimed domain.

## Two tests that need not agree

The loaded version of the same example has an independent matter density $`x`$ and angular density $`h`$. On a relaxed branch the energy density is $`e=f(x)+h\Omega(x)`$. Its Hessian has determinant $`-(\Omega')^2`$. Wherever $`\Omega'\ne0`$, an arbitrarily accurate test restricted to fixed $`h/x`$ can miss a negative direction. In the specific model a relative flux, however small and positive, actually admits a growing long wave in the absence of an additional restoring term. This is stronger than the Hessian test alone.

The companion paper tests an extra local cost for departure from a stored reference charge. At shape parameter $`t=50`$, rotating weight $`y=1/40`$ and unit comparison strength, it gives $`e=859/500`$ and $`e+3p=-2301/11120`$, with nonnegative linear potential and subluminal or luminal frozen characteristics. Yet a two-region trial with the same integrated matter and angular charge and the same reference has lower bulk energy. A linear stability check does not imply a global minimum, and an energy competitor alone does not establish a decay channel. Neither the reference nor its cost follows just from the existence of a record. The comparison concerns one constitutive model. It does not assign a cosmological source to either encoding type.

## Independent observational gates

A physical model must confront:

1.  supernova luminosity distances;

2.  BAO distance ratios and expansion history;

3.  CMB distance, lensing, and early-time consistency;

4.  structure growth and weak lensing;

5.  the equation-of-state history $`w(z)`$ or the model’s direct alternative;

6.  correlations among all fitted probes and a held-out test.

The observational target is not frozen to one verbal description. Planck found broad success for base $`\Lambda`$CDM in its final CMB analysis , while DESI DR2 reports increasingly precise BAO constraints and examines departures from a cosmological constant in combination with other probes . A future MTT completion must be tested against the data likelihoods, not declared compatible from the E8 label.

# What the Hypothesis Does and Does Not Explain

## Logical economy

The availability viewpoint establishes a logical possibility: gravitationally inferred phenomena need not, before a source theory is known, be identified with one particular microscopic ontology. This is a useful warning against premature identification. It does not show that no new particles, fields, or modified dynamics are required by nature.

<div class="proposition">

**Proposition 18** (Non-ontology is not an explanation). *Showing that a new microscopic object is not logically forced is weaker than constructing a model that reproduces the observations.*

</div>

<div class="proof">

*Proof.* The former excludes a logical implication. The latter requires a selected dynamics and agreement with data. Theorem <a href="#thm:nonselection" data-reference-type="ref" data-reference="thm:nonselection">8</a> shows that the availability premise leaves those dynamics undetermined. For instance, take any joint observation $`d`$ and a different prediction $`d'`$. Allow two completions at the same profile, one with the new object and one without, and let both predict $`d'`$. The object is optional and neither completion fits $`d`$. This logical example does not assess any specific dataset. ◻

</div>

## Direct detection

The absence of a confirmed non-gravitational dark-matter signal does not by itself favor the E9 hypothesis. Many particle models predict suppressed or experiment-dependent signals, and the E9 proposal has no detection-rate calculation. Conversely, a robust non-gravitational signal would rule out only those completed E9 models that explicitly predict its absence.

## Modified gravity

Before Route A or Route B is specified, the proposal cannot be distinguished from an effective source theory or a modified-gravity theory. That distinction is made by equations, not by interpretation.

## Homogeneity and clustering

Relational data need not be homogeneous, and statistical data need not cluster. Homogeneity, isotropy, and clustering are properties of a state and its dynamics. They are not consequences of the words “relational” and “statistical.”

# Relation to Current MTT Results

## Typed realization results

The revised Program C supplies a typed language for internal geometry, bundles, connections, operators, projectors, and reduced descriptions . D1 uses that language negatively: no internal operator or availability label is promoted to a spacetime source without a declared map.

## Results that do not close D1

The following results, even when valid in their own scopes, do not supply the missing cosmological source:

- existence or stability of a fixed point;

- a finite internal branch selector;

- a shared line bundle or central phase circle;

- an internal rank profile or finite matrix;

- a coherent spectral projector;

- a local world-in-world component decomposition.

To contribute to D1, such data must enter a selected action or field equation and survive dimensional reduction with a proved source and observable map.

## Current readiness tier

We use the following audit scale:

<div class="center">

| Tier | Requirement                                                    |
|:----:|:---------------------------------------------------------------|
| DS0  | Typed availability hypothesis and non-identifiability theorem. |
| DS1  | Selected covariant source map or modified metric equation.     |
| DS2  | Stable homogeneous cosmological solutions.                     |
| DS3  | Linear perturbations and observable transfer functions.        |
| DS4  | Nonlinear lensing, structure, and cluster-collision execution. |
| DS5  | Joint likelihood, provenance, uncertainty, and held-out tests. |

</div>

<div class="remark">

*Remark 19* (Audited readiness). This paper closes DS0. Tiers DS1–DS5 remain open. No numerical dark-sector result is claimed.

</div>

# A Non-Circular Research Program

The most efficient continuation is ordered by logical dependence.

## Step 1: select the source law

Construct a pre-projection functional whose reduction produces either $`S_{\rm enc}`$ or $`\mathcal E_{\mu\nu}`$. Prove covariance, specify every parameter, and show why the selected form is preferred over the counterexamples in Theorem <a href="#thm:nonselection" data-reference-type="ref" data-reference="thm:nonselection">8</a>.

## Step 2: derive conservation and well-posedness

Use Theorem <a href="#thm:conservation" data-reference-type="ref" data-reference="thm:conservation">13</a> or the corresponding modified-gravity identity. Establish the initial-value problem and stability domain before fitting cosmology.

## Step 3: solve the background

Derive $`H(z)`$, the density evolution, and any transition law for availability. Do not infer these functions from the data and then call the construction a prediction.

## Step 4: execute perturbations

Derive scalar, vector, and tensor perturbations as applicable. Compute the CMB, lensing, BAO, and growth observables using a reproducible solver.

## Step 5: execute nonlinear and held-out tests

Confront cluster collisions and nonlinear structure, publish the likelihood and covariance treatment, and reserve at least one informative data product as a held-out test.

# Falsifiability

The uncompleted availability hypothesis is not yet a quantitative physical model and therefore has no unique observational prediction. A completed model becomes falsifiable through its selected equations.

<div class="definition">

**Definition 20** (Model-level falsifier). A model-level falsifier is a predeclared observable or consistency condition whose failure lies outside the model’s propagated uncertainty and declared validity domain.

</div>

Examples include:

- failure of covariant conservation or the declared exchange law;

- a ghost or gradient instability in the claimed cosmological epoch;

- incompatible CMB peak or lensing spectra;

- incorrect BAO or supernova distances;

- incorrect growth or weak-lensing predictions;

- failure in merging clusters or nonlinear structure;

- a held-out likelihood decisively worse than the stated comparator.

The absence of a direct-detection signal is not, by itself, a positive prediction of the present paper.

# Version 2 Revision Record

Version 2 is a structural correction, not a boundary-only erratum.

1.  The title and abstract now label the proposal as a projection-first dark-sector hypothesis.

2.  The E8 and E9 profiles are typed as reduced-description data.

3.  The availability-only non-selection theorem proves that these profiles do not determine a stress tensor or metric dynamics.

4.  The former claims that E9 explains pressureless clustering and non-interaction are withdrawn.

5.  The former claims that E8 produces homogeneity and acceleration are withdrawn.

6.  A covariant action/source route and a modified-metric route are stated separately.

7.  On-shell conservation is proved for a diffeomorphism-invariant source action.

8.  CMB, BAO, lensing, cluster-collision, structure-growth, and equation-of-state tests are made mandatory before physical promotion.

9.  Compatibility with precision cosmology is no longer asserted without execution.

10. The current result is recorded as tier DS0; all physical tiers DS1–DS5 remain open.

# Three possible sources of a quiet signal

A constant visible reading need not describe a stationary internal state. The Q79 tests distinguish an angular motion invisible to an individual arm from a change stored in a geometry that can be detected on a later visit. There is also a third possibility: a configuration can rest at a positive minimum of its residual. It may respond to a disturbance without circulating at all. These three cases require different contributions to a stress calculation.

The rotating interpretation has a useful failure test. Confinement by a maintained source is not an explanation of how the source forms. When the source is itself varied, a localized stationary state can be a saddle. Even a homogeneous example with negative pressure and positive density curvature under exact attachment of angular charge admits a lower-energy mixture at the same totals . Allowing relative motion changes the stability test again. A calculation that fixes the source in one equation and counts its energy as freely evolving in another has not closed the conservation law.

For a dark matter proposal the question is what carries positive clustering energy when the preparation is gone. For an acceleration proposal it is what sustains negative total pressure against the allowed redistributions. A delayed response would be evidence about the first interaction with the medium. It would not measure either of those gravitational properties.

# Conclusion

The projection-first idea survives in a precise form. MTT may classify regimes in which different reduced encodings are available, and E8/E9 labels may help organize future source constructions. What does not survive is the claim that missing encodings already explain the observed dark sector.

Availability does not determine stress-energy. Statistical description does not determine cold dark matter. Relational description does not determine accelerated expansion. The next decisive object is a selected covariant source action or modified field equation, followed by background, perturbative, nonlinear, and held-out observational execution. Until that chain is supplied, Program D1 is a disciplined hypothesis and research contract rather than a dark-sector theory.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The numerical and machine-verifiable claims used by this paper are archived in the curated repository, `https://github.com/PeterNero/mtt-results-repro`. The mapped authority/result identifiers are `no result rows mapped`. Claim tiers in that capsule distinguish exact derivation, certified numerics, profile replay, conditional results, and open obligations.
<!-- END MTT MANAGED COMPUTATIONAL EVIDENCE -->
