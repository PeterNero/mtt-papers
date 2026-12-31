---
abstract: |
  We formulate a ten-dimensional effective action compatible with closure-strain and q79 carrier data. The metric, bundle $`M_{10}\to Y_4`$, compact fiber, field representations, and derivative expansion are declared realization inputs. The action is an ansatz on a specified regime, not the most general action and not a derivation of gravity from projection. We give the conditions under which a closure Hessian contributes to canonically normalized pole masses, a rank-four real alignment projector yields one Higgs doublet, an internal operator has discrete spectrum, and a four-dimensional mode truncation is consistent. Curvature is defined through explicit connections rather than inferred from nonuniform strain. The selected q79 Fu–Yau branch is the compactification candidate, while Lens–Nil remains auxiliary. Existing finite-matrix and Standard-Model profile calculations are incorporated at their declared embedded-renormalized-SM tier; their profile inputs and imported BRST quantization are not reclassified as no-knob consequences of this action. Finite residual, cyclic-action, and cotangent constructions explain which action data follow from a supplied source and which physical identifications remain additional assumptions. For the supplied three-link quartic, a trace-preserving variation excludes nonzero equal-length stationarity. Free variation selects unequal lengths. With a common kinetic operator and trace weights these lengths admit a consistent scalar reduction, whose embedding differs from the selected finite projector. For a distinct quadratic comparison, one reusable charged operation fixes the reaction and, above an explicit repair threshold, a unique positive constrained minimum. Conversely, a stable nonzero vacuum with a sufficiently concentrated squared spectrum selects the common doublet among invariant linear spaces for the specified trace potential. At a fixed phase mark four mixed coefficients of a specified ordinary current experiment determine the relative shift lines up to one interchange.
current_version: "v13"
date: 31 December 2026
generated_from_main_tex_sha256: d49dda1218297268188f187632451c446841d5330e2864b5fce9a6b3ac50f311
paper_id: closure-geometry-and-a-regime-local-ten-dimensional-act-97095538
release_state: edition
title: "Closure Geometry and a Regime-Local Ten-Dimensional Action Ansatz"
author:
- Peter Nero
---

# Closure Geometry and a Regime-Local Ten-Dimensional Action Ansatz

Peter Nero. 31 December 2026

## Abstract

We formulate a ten-dimensional effective action compatible with closure-strain and q79 carrier data. The metric, bundle $`M_{10}\to Y_4`$, compact fiber, field representations, and derivative expansion are declared realization inputs. The action is an ansatz on a specified regime, not the most general action and not a derivation of gravity from projection. We give the conditions under which a closure Hessian contributes to canonically normalized pole masses, a rank-four real alignment projector yields one Higgs doublet, an internal operator has discrete spectrum, and a four-dimensional mode truncation is consistent. Curvature is defined through explicit connections rather than inferred from nonuniform strain. The selected q79 Fu–Yau branch is the compactification candidate, while Lens–Nil remains auxiliary. Existing finite-matrix and Standard-Model profile calculations are incorporated at their declared embedded-renormalized-SM tier; their profile inputs and imported BRST quantization are not reclassified as no-knob consequences of this action. Finite residual, cyclic-action, and cotangent constructions explain which action data follow from a supplied source and which physical identifications remain additional assumptions. For the supplied three-link quartic, a trace-preserving variation excludes nonzero equal-length stationarity. Free variation selects unequal lengths. With a common kinetic operator and trace weights these lengths admit a consistent scalar reduction, whose embedding differs from the selected finite projector. For a distinct quadratic comparison, one reusable charged operation fixes the reaction and, above an explicit repair threshold, a unique positive constrained minimum. Conversely, a stable nonzero vacuum with a sufficiently concentrated squared spectrum selects the common doublet among invariant linear spaces for the specified trace potential. At a fixed phase mark four mixed coefficients of a specified ordinary current experiment determine the relative shift lines up to one interchange.

# Revision note: Version 13

**Supersedes.** Version 12.

**Reason.** A common weak generator at one insertion does not check the intervening propagation.

**Resolution.** Derive four mixed moments from an ordinary current response and test the relative lines at the reference point.

**Retained content.** The regime-local action, physical normalization and stated scalar-domain tests are unchanged.

**Remaining boundary.** The marked calculation uses the indicated source, kinetic convention and ordinary response. It does not derive their physical selection.

# Status and regime

Fix an energy interval $`E\ll\Lambda_{10}`$ and an admissible field neighborhood $`\mathcal U`$ on which a local derivative expansion is valid. The word “minimal” below means that only a displayed subset of operators is retained for a stated calculation. It does not mean uniqueness under all symmetries.

The action requires as input:

1.  a ten-dimensional smooth bundle $`\pi:M_{10}\to Y_4`$ with compact six-dimensional fiber $`X_x`$;

2.  a slab-local Lorentzian metric $`g_{10}`$ with one time direction and a globally hyperbolic four-dimensional physical base;

3.  gauge and spin/$`\operatorname{Spin}^c`$ bundles with compatible connections;

4.  the selected q79 Fu–Yau geometry and HYM data, or another explicitly declared compactification;

5.  a field content and symmetry group; and

6.  a power-counting rule and cutoff controlling omitted operators.

The component identity $`1+3\times3=4+6`$ motivates a local comparison carrier but supplies none of these global inputs.

#### How the argument should be read.

There are four logically different stages:
``` math
\begin{gathered}
\boxed{\text{declared geometry and fields}}
\longrightarrow
\boxed{\text{action ansatz}}\\
\Downarrow\\[-1mm]
\boxed{\text{equations and mode reduction}}
\longrightarrow
\boxed{\text{renormalized observables}} .
\end{gathered}
```
An implication within this chain can be derived once the object on its left has been fixed. The chain as a whole is not thereby selected by MTT. In particular, varying an assumed ten-dimensional action rigorously derives its field equations, but it does not prove that this is the unique action chosen by closure geometry. The separate gates below answer four practical questions: which quadratic coefficients are masses, which scalar modes form a Higgs doublet, why the internal spectrum is discrete, and when discarding heavy modes is legitimate.

# Fields and typed geometry

Let $`Q_{\rm WW}\in\Gamma(\operatorname{Hom}(TP,TI))`$ be the rank-three comparison field and let
``` math
S=\frac12\log(Q_{\rm WW}^TQ_{\rm WW})
```
be its local strain. A selected flag gives the strain projectors $`P_{\rm sc},P_{\rm sh},P_{\rm nil}`$ of ranks $`1,2,3`$.

For the q79 degree-three cover, the selected internal carrier is
``` math
\mathcal H_{\rm q79}
 =L_{\rm shared}\otimes
 (\mathcal O\oplus\mathcal A_0\oplus\mathcal A),
 \qquad \operatorname{rank}=1+2+3.
```
An action using $`S`$ as the source of q79 fields must include or cite a global intertwiner $`\mathfrak I_{\rm WW\to q79}`$ preserving metrics, connections, and the selected operators. This paper does not infer it from rank equality.

Let $`\phi^A`$ denote real scalar coordinates on the retained field manifold, $`A_M^a`$ a gauge connection, $`\Psi`$ a spinor in a declared representation, and $`H`$ a selected complex scalar module when present.

# Regime-local action ansatz

Use signature $`(-,+,\ldots,+)`$ and a real nonzero coupling $`\kappa_{10}`$. One two-derivative ansatz is <a id="eq:action"></a>
``` math
\begin{align}
S_{10}=\int_{M_{10}}\!\sqrt{|g_{10}|}\,\mathrm{d}^{10}x\,
\Big[&\frac{1}{2\kappa_{10}^2}R_{10}
-\frac14 k_{ab}(\phi)F^a_{MN}F^{b\,MN}
-\frac12G_{AB}(\phi)D_M\phi^A D^M\phi^B\nonumber\\
&-V(\phi)
+i\overline\Psi\Gamma^M D_M\Psi
-\overline\Psi\,\mathcal M(\phi)\Psi
+\mathcal L_{H,B,\Phi}
\Big]
+S_{\rm gf}+S_{\rm gh}+S_{\rm bdy}.

\end{align}
```
Here $`k_{ab}`$ and $`G_{AB}`$ must be positive on physical directions, $`\mathcal L_{H,B,\Phi}`$ records the selected flux/torsion/dilaton sector, and the gauge-fixing, ghost, and boundary terms are part of the definition of a quantized perturbative calculation.

Equation [(3.1)](#eq:action) imports the Einstein–Hilbert term and a Lorentzian metric. It therefore realizes gravity; it does not derive gravity from strain or projection.

Each displayed term has a distinct job. The $`R_{10}`$ term determines the metric response, $`F^2`$ supplies gauge propagation, $`G_{AB}D\phi^A D\phi^B`$ defines the scalar normalization, $`V`$ and $`\mathcal M`$ supply quadratic and interaction coefficients, and $`\mathcal L_{H,B,\Phi}`$ carries the flux–torsion sector. Varying these fields gives, schematically,
``` math
\frac{\delta S_{10}}{\delta g_{10}}=0,\qquad
\frac{\delta S_{10}}{\delta A}=0,\qquad
\frac{\delta S_{10}}{\delta\phi}=0,\qquad
\frac{\delta S_{10}}{\delta\overline\Psi}=0.
```
These equations are consequences of the ansatz. Their coefficients remain inputs unless an upstream source theorem derives them from the selected q79 geometry. This distinction is important: an internally consistent solution of the field equations tests the assumed model, whereas source selection explains why that model and those coefficients apply.

## Omitted operators

Unless forbidden by a stated symmetry, the effective action can also contain
``` math
\begin{gathered}
 R^2,\quad R_{MN}R^{MN},\quad R_{MNPQ}R^{MNPQ},\quad
 RF^2,\quad F^3,\quad F^4,\\
 (D\phi)^4,\quad R(D\phi)^2,\quad \phi^n,\quad
 \overline\Psi\Gamma\Psi D\phi ,
\end{gathered}
```
torsion and Chern–Simons terms, higher fermion operators, and higher derivatives. A truncation must bound their contribution by powers of $`E/\Lambda_{10}`$ and the relevant curvature or field amplitudes.

Higher-curvature or higher-time-derivative terms can introduce extra degrees of freedom or ghosts if treated nonperturbatively. In an EFT treatment they are perturbative operators below the cutoff; any claimed fundamental completion requires a separate constraint/propagator analysis.

<a id="sec:repair-action"></a>

# From a repair residual to an action

## Curvature is not detected faithfully by every representation

The curved-repair germ of R1-T1 starts with a graded associative algebra, an odd charge $`Q`$, and a declared trace and real slice. Its curvature and adjoint differential are $`F=Q^2`$ and $`d_Q X=QX-(-1)^{|X|}XQ`$. The identities
``` math
d_Q^2X=[F,X],\qquad d_QF=0
```
separate three regimes: $`F=0`$; nonzero central $`F`$; and noncentral $`F`$. Only the last necessarily curves the adjoint differential \[[1](#ref-FrozenGerm)\]. For example, the odd matrix $`Q=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)`$ has $`Q^2=I`$. Its adjoint differential squares to zero, but its defect is nonzero and the Jordan response $`FX+XF=2X`$ survives. Nilpotence in an adjoint representation is therefore not a test for exact physical closure. An algebraic differential also needs a positive metric and suitable domains before Hodge or dissipative language applies.

For a smooth residual $`\Phi:E\to F_{\rm res}`$ with a positive residual metric $`W(a)`$, the repair cost is $`S_{\rm rep}(a)=\frac12\langle\Phi(a),W(a)\Phi(a)\rangle`$. At $`\Phi(a_*)=0`$ its Hessian is $`J^\dagger W(a_*)J`$, where $`J=D\Phi(a_*)`$. This measures sensitivity to defects. It is not yet the Euler–Lagrange operator of [(3.1)](#eq:action).

<a id="sec:anchor"></a>

## Variational anchors and the information lost by squaring

H4-T9 supplies a direct test \[[2](#ref-FrozenAnchor)\]. A chosen anchor $`A:F_{\rm res}\to E^*`$ turns the residual into a field-space one-form $`\alpha_a(v)=(A\Phi(a))(v)`$. On a star-shaped finite-dimensional domain, $`dS_{\rm var}=\alpha`$ exists exactly when $`d\alpha=0`$, or equivalently when $`D(A\Phi)`$ is symmetric. The reconstructed action is
``` math
S_{\rm var}(a)-S_{\rm var}(0)=\int_0^1\alpha_{ta}(a)\,dt.
```
For fields, this becomes a graded formal-adjoint Helmholtz condition with boundary terms and operator domains. It is not implied by positivity of $`W`$. Indeed $`(x,y)`$ and $`(-y,x)`$ have identical repair cost $`(x^2+y^2)/2`$, but the latter is not a gradient for the standard anchor: its Jacobian has antisymmetric part $`\left(\begin{smallmatrix}0&-2\\2&0\end{smallmatrix}\right)`$.

Every residual nevertheless has a multiplier action $`S_{\rm mult}(a,\lambda)=\langle\lambda,\Phi(a)\rangle`$. Its equations are $`\Phi(a)=0`$ and $`D\Phi(a)^\dagger\lambda=0`$. At $`(a_*,0)`$ the Hessian and its square are
``` math
D_J=\begin{pmatrix}0&J^\dagger\\J&0\end{pmatrix},\qquad
 D_J^2=\begin{pmatrix}J^\dagger J&0\\0&JJ^\dagger\end{pmatrix}.
```
Thus the repair operator is one normal block. The added multiplier is not automatically a particle or BV antifield, nor is $`D_J`$ automatically a Lorentzian Dirac operator.

The distinction is visible without a large calculation. For $`S_{\rm var}(x)=mx^2/2+gx^3/6`$, squaring its derivative gives
``` math
S_{\rm rep}(x)=m^2x^2/2+mgx^3/2+g^2x^4/8.
```
At zero, the quadratic, cubic, and quartic derivatives are $`(m,g,0)`$ for the action and $`(m^2,3mg,3g^2)`$ for the repair cost. At the second root $`x=-2m/g`$, with $`g\ne0`$, the signed Hessian is $`-m`$ but the repair Hessian is $`m^2`$. Repair stability has erased the sign and changed the vertices. A physical propagator or pole mass must use the correctly identified signed, gauge-fixed operator.

<a id="sec:cyclic-action"></a>

## A cyclic integrability lane really does have an action

H4-T10 is a positive construction, not just a warning \[[3](#ref-FrozenMC)\]. Let $`\mathcal A`$ be a characteristic-zero dg algebra with a degree-three trace $`\tau`$ satisfying graded cyclicity and $`\tau(dx)=0`$. For $`a\in\mathcal A^1`$, define
``` math
F(a)=da+a^2,\qquad
 S_{\rm MC}(a)=\tfrac12\tau(a\,da)+\tfrac13\tau(a^3).
```
Then $`DS_{\rm MC}(a)[u]=\tau(uF(a))`$. Nondegeneracy of the pairing between degrees one and two is required to identify the critical locus with the full Maurer–Cartan zero set; otherwise only a weak variational identity follows. Stokes and the Bianchi identity give infinitesimal gauge invariance, not an automatic large-gauge quantization of the coefficient.

For projective overlaps $`G_{ij}G_{jk}G_{ki}=\alpha_{ijk}I`$, scalar twists cancel in endomorphism conjugation. If the differentials and traces intertwine, the action descends through that same atlas. This does not assert that an arbitrary Fourier–Mukai equivalence preserves the trace. On a compact boundaryless complex threefold the candidate trace is $`\tau(x)=\int_X\Omega_{\rm hol}\wedge\operatorname{Str}(x)`$. The holomorphic volume form and its physical normalization are separate from a unit-normalized volume form used by a Hermitian metric.

At an exact solution the signed Hessian is $`C_\tau J`$, with $`C_\tau`$ the cyclic anchor, whereas the positive repair Hessian is $`J^\dagger WJ`$. The frozen rational exterior-algebra witness explicitly has a negative signed direction absent from the repair square. It supplies the integrability action, not the full ten-dimensional ansatz.

<a id="sec:string-cotangent"></a>

## Why the full string complex needs more than that trace

The full q79 string deformation complex also has form/anomaly lanes. H4-T14 identifies a precise obstruction \[[4](#ref-FrozenCotangent)\]: using only wedge product, top-form integration, the invariant gauge pairing, and $`\Omega_{\rm hol}`$, those lanes lie in the pairing radical. Their degree-one types $`(3,0),(2,1)`$ and degree-two types $`(3,1),(2,2)`$ have wedges of holomorphic degree at least four on a threefold. Cross terms would require an invariant linear functional on $`\mathfrak{sl}_3\oplus\mathfrak{sl}_3\oplus\mathfrak{sl}_9`$, which vanishes because the algebra equals its commutator algebra. This excludes that local trace grammar, not every possible action.

For a locally perfect dg Lie algebra $`L`$, its density-valued local dual $`L^!`$ gives the canonical cyclic completion
``` math
\widehat L=L\ltimes L^![-3],\qquad
 S_{\rm cot}(a,p)=\langle p,da+\tfrac12[a,a]\rangle.
```
The shift uses $`(V[s])^k=V^{k+s}`$; the familiar shifted-cotangent notation on a suspended field stack uses a different grading. Dual variation recovers the full residual, and every original solution lifts to $`(a,0)`$. The algebraic pairing is canonical, but its physical coefficient, real slice, charged fields, and identification with the accepted BV action are not supplied by this construction.

The central shared line acts trivially on product-adjoint and ordinary-form lanes and hence on their cotangent duals. Relative charged $`\operatorname{Hom}`$ lanes are outside this neutrality claim. The fuller string-algebroid and Calabi moment-map reductions are explained by the companion Cohesive paper \[[5](#ref-Cohesive14)\]: anomaly is part of integrability, and HYM/balance can be combined under their stated source hypotheses. They do not require a new independent action ansatz for every residual row. The remaining comparison is one physical source, trace, moment map, and BV-compatible compactification, with the Lorentzian coframe sector still separate.

# Closure Hessian and physical masses

Let $`\varphi=0`$ be a stationary background for retained real fields and write the quadratic four-dimensional action after integrating the internal fiber as
``` math
S_4^{(2)}
 =\frac12\int_{Y_4}\sqrt{|g_4|}\,\mathrm{d}^4x
 \left(
  -Z_{AB}\,\partial_\mu\varphi^A\partial^\mu\varphi^B
 -M^2_{AB}\varphi^A\varphi^B
 \right).
```

<div class="theorem">

**Theorem 1** (Pole-mass promotion). *For a finite set of retained fields, let $`Z`$ be positive definite and $`M^2`$ be Hermitian and constant at a translation-invariant background in an inertial frame. The tree-level poles in $`s=-p_\mu p^\mu`$ are precisely the eigenvalues of $`K=Z^{-1/2}M^2Z^{-1/2}`$. The matrix propagator has a first-order pole at each distinct eigenvalue. If $`M^2`$ is positive semidefinite, these give nonnegative squared masses. Using a closure Hessian $`H_{\mathcal J}`$ in this formula requires the independent identification $`M^2=C^*H_{\mathcal J}C`$ in the physical action with a normalized map $`C`$.*

</div>

<div class="proof">

*Proof.* The field $`\widehat\varphi=Z^{1/2}\varphi`$ has identity kinetic matrix. Write $`U^*KU=\operatorname{diag}(\mu_i)`$ and $`T=Z^{-1/2}U`$. The quadratic pencil and its inverse satisfy
``` math
T^*(sZ-M^2)T=\operatorname{diag}(s-\mu_i),\qquad
 (sZ-M^2)^{-1}=T\operatorname{diag}((s-\mu_i)^{-1})T^*
```
off the finite root set for the inverse. At a root $`\mu`$ the coefficient of $`(s-\mu)^{-1}`$ is $`T\operatorname{diag}(\mathbf1_{\mu_i=\mu})T^*`$, which is nonzero by invertibility. The other entries in the diagonal sum give an analytic remainder. This argument also covers repeated roots. Positive semidefiniteness passes through the congruence, but positivity of $`Z`$ alone does not ensure it. A negative root signals an instability. The final identification requires an action with units, since rescaling $`C`$ alone rescales the proposed mass term. ◻

</div>

Loop-corrected pole masses require the renormalized self-energy and a declared mass scheme. Eigenvalues of an internal Hessian are not automatically pole masses.

# Scalar alignment and the Higgs gate

A positive Hessian on the six-dimensional strain sector proves local stability, not one scalar. Suppose instead that the selected finite fluctuation space $`V_{\rm scal}`$ carries the required gauge representation and there is a source-selected orthogonal projector
``` math
P_H:V_{\rm scal}\to V_H,
 \qquad \operatorname{rank}_{\mathbb R}V_H=4,
```
onto one complex weak doublet.

<div class="proposition">

**Proposition 2** (Conditional one-doublet reduction). *Let $`P_H`$ be gauge equivariant and commute on the declared domain with the quadratic operator $`A`$. Identify its image equivariantly with a single complex weak doublet. If the discarded block has a lower quadratic bound $`g`$ above the cutoff, every mode below the cutoff belongs to that image. Alternatively restrict to a consistent solution sector by verifying all discarded equations. If the restricted potential is $`-m^2\|h\|^2+\lambda\|h\|^4`$ with $`m^2,\lambda>0`$, its minima satisfy $`\|h\|^2=m^2/(2\lambda)`$.*

</div>

<div class="proof">

*Proof.* For $`Ax=t x`$, the vector $`y=(1-P_H)x`$ satisfies $`Ay=t y`$. The inequality $`g\|y\|^2\le t\|y\|^2`$ forces $`y=0`$ when $`t<g`$. The chosen injection then gives unique doublet coordinates. In the exact case the projected and complementary equations sum to the full equation. For the minima complete the square in $`\|h\|^2`$. The resulting positive radius is attained in the doublet. ◻

</div>

The gauge action and the identified image enter this test separately from its dimension. The finite-algebra calculation A51 constructs the rank-four projector in an enlarged real rank-twelve space, with imaginary multiples admitted before Hermitian completion. The real generators alone give rank eight \[[6](#ref-FiniteSpan)\]. The projector selects a representation. A gap can justify approximate elimination with corrections. Exact removal requires the discarded equations to vanish on the retained solutions. Neither conclusion follows from “the Hessian has a unique radial direction,” which is false without the projector and representation data.

<a id="sec:trace-transfer"></a>

## Testing the discarded equations at fixed trace

Use the constant-field quartic of \[[7](#ref-SpectralProjection)\], with its supplied finite Dirac profile. The three weak columns are $`U,D,N`$, where $`D`$ serves down quarks and charged leptons. Write $`Z_i`$ for these columns, $`x_i=\|Z_i\|^2`$, and $`Th=(-\bar h_2,\bar h_1)^t`$. The selected image is $`(h,Th,h)`$. In the enlarged space the lengths can vary independently. With positive quadratic and quartic moments $`a_i,b_i`$ and $`r_i=b_i/a_i`$, put
``` math
Q=\sum_i a_i x_i,\qquad
 V=F(Q)+\lambda\left(\sum_i b_i x_i^2 + C\right),\qquad \lambda>0.
```
Here $`C`$ is a sum of strictly positive multiples of $`|U^*D|^2`$ and $`|N^*D|^2`$. The broken-sign test uses $`F(Q)=-m^2 Q`$. Allowing an arbitrary function of $`Q`$ also tests whether a common trace correction could restore alignment. The profile moments satisfy
``` math
1<r_U<2,\qquad 1/2000<r_D<1/1000,\qquad 0<r_N<10^{-25}.
```

<div class="proposition">

**Proposition 3** (Necessary force in a discarded direction). *At a nonzero equal-length configuration $`(h,Th,h)`$, no differentiable penalty with a local minimum there makes this potential stationary.*

</div>

<div class="proof">

*Proof.* Let $`x=\|h\|^2>0`$. Keep the column directions fixed and vary the squared lengths by
``` math
(x_U,x_D,x_N)=(x-t/a_U,\ x+t/a_D,\ x).
```
For small $`|t|`$ this is a smooth two-sided variation of the columns using positive square roots. The trace $`Q`$ is constant and $`C=0`$ throughout. The tangent is orthogonal to the entire selected image in the real metric with weights $`a_i`$, since the two weighted radial contributions cancel and $`T`$ is an isometry. The derivative at zero is
``` math
\left.\frac{\mathrm{d}V}{\mathrm{d}t}\right|_{0}
     =2\lambda x(r_D-r_U)<0 .
```
The penalty has derivative zero along this curve. Hence the total derivative remains strictly negative. ◻

</div>

A finite squared-distance penalty may stiffen the transverse motion. To hold the original image exactly, an added potential must instead supply derivative $`2\lambda x(r_U-r_D)`$ on this variation and satisfy the other discarded equations as well. A constraint imposed before variation changes the variational domain and needs its own source.

This also tests a proposed coupling to the closure strain. Suppose the additional potential is $`G(S,Q)`$ with $`S`$ any auxiliary configuration. Holding $`S`$ fixed, its value is constant along the variation. Even eliminating $`S`$ by minimizing $`G`$ at each $`Q`$ gives the same conclusion wherever that minimum exists and the admissible set depends only on $`Q`$. This argument needs no differentiable choice of minimizer. A coupling that resolves the mismatch must distinguish the columns along this variation, or the variation must be independently excluded.

<a id="sec:scalar-ray"></a>

## What free variation selects

<div class="proposition">

**Proposition 4** (Optimal lengths and the scalar equations). *At fixed $`Q>0`$, set $`w_i=a_i^2/b_i`$, $`W=\sum_i w_i`$ and $`c=Q/W`$. The minimizing squared lengths are uniquely $`x_i=c/r_i`$ and the angular cost vanishes. For the scalar kinetic metric with weights $`a_i`$ and a common linear differential operator after identifying the middle column by $`T^{-1}`$, the corresponding positive rescalings give an exact common-field solution sector of the isolated scalar equations. Here other fields provide no additional lane-dependent sources.*

</div>

<div class="proof">

*Proof.* Vary all lengths and angles. In coordinates $`z_i=r_i x_i`$ one has $`Q=\sum_i w_i z_i`$, whence
``` math
\sum_i b_i x_i^2+C=\frac{Q^2}{W}
             +\sum_i w_i(z_i-c)^2+C .
```
Each summand in the excess is nonnegative, so equality requires $`x_i=c/r_i`$ for every $`i`$ and $`C=0`$. These conditions are witnessed by
``` math
k_i=r_i^{-1/2},\qquad
 (U,D,N)=(k_U h,k_D Th,k_N h),\qquad \|h\|^2=c .
```
This construction attains the bound after the lengths have been determined. It does not impose their ratios in the minimization.

To test all variations, write $`Z=(U,T^{-1}D,N)`$ in common coordinates. The middle change of variable is a surjective real isometry with $`T^2=-I`$. Each angular term is a multiple of $`|\det(Z_i,Z_D)|^2`$ for $`i=U,N`$. At $`Z_i=k_i h`$ these determinants vanish, so their squares have zero first variation even in directions that break alignment. For independent variations $`v_i`$, the derivative of the full potential there is
``` math
\sum_i \bigl(2a_iF'(Q)+4\lambda b_i\|Z_i\|^2\bigr)
                  \operatorname{Re}\langle Z_i,v_i\rangle .
```
Let $`\mathcal L`$ be the common linear differential operator after integration by parts, including the kinetic sign. Add the kinetic forces $`a_i k_i\mathcal Lh`$ and divide by $`a_i`$. Assume $`F`$ differentiable. $`T`$ on the middle equation. With $`L=\mathcal Lh+2F'(Q)h`$ the three residuals become
``` math
k_i\left[L+4\lambda\|h\|^2 r_i k_i^2 h\right].
```
At $`h\ne0`$, subtraction after division by $`k_i`$ forces all $`r_i k_i^2`$ to agree. Conversely the minimizing scales give $`r_i k_i^2=1`$. All three equations are then equivalent to $`L+4\lambda\|h\|^2 h=0`$, including at zeros of the field. ◻

</div>

The effective potential along this sector is $`F(Q)+\lambda Q^2/W`$. For $`F(Q)=-m^2Q`$ with $`m^2>0`$ its minimum occurs at $`Q=m^2W/(2\lambda)`$. Relative to the up column, the profile gives $`k_U:k_D:k_N\simeq 1:41.69:3.61\times10^{12}`$. These are coefficient ratios for the supplied Yukawa matrices. They are neither mass ratios nor evidence that the truncated potential remains accurate at such large coefficients. Absorbing them into the Yukawa matrices would change the supplied profile.

There is also a phase freedom. Multiplying $`U`$ and $`N`$ separately by constant phases preserves every term of this potential. Choosing the displayed representatives gives one solution sector without proving a unique phase choice or a gap for the other directions. Thus the calculation supplies an alternative scalar reduction under explicit kinetic hypotheses. It leaves the original equal-length projection and the full interacting reduction as separate physical questions.

<a id="sec:q79-closure-test"></a>

## An interaction test along the retained field

Return to the *equal*-length map $`Jh=(h,Th,h)`$. This fixes the profile rather than absorbing the new scales into its columns. Write $`P`$ for the orthogonal projection onto its image in the weighted real metric and $`N=1-P`$. Suppose the kinetic part is common after division by the weights, so it commutes with $`P`$ on a shared gauge-fixed domain. If $`\mathcal R`$ is the remaining force and $`\mathcal I`$ an additional interaction, consistency for all retained initial data requires
``` math
N(\mathcal R+\mathcal I)(Jh)=0
```
on the attained set. This test assumes that other fields have either been fixed consistently or are included through their specified dependence on $`h`$. In the latter case the derivatives below are total derivatives of the restricted force.

For the quartic above and a differentiable interaction potential $`U`$, the fixed-trace transfer already requires
``` math
\left.\frac{dU}{dt}\right|_{t=0}
     =2\lambda x(r_U-r_D),\qquad x=\|h\|^2>0,
```
at *each* attained length. Here $`t`$ is the transfer parameter, not time. One can fit the value at a single $`x`$ with a term linear in the squared lengths. Its transfer derivative is constant, so it fails on any interval when $`\lambda(r_U-r_D)\ne0`$.

There is an independent test even after fitting this function. If the attained set contains an open set in retained coordinates and the force is twice differentiable, then for every pair $`v,w`$ of retained variations,
``` math
N D(\mathcal R+\mathcal I)_{Jh}Jv=0,\qquad
 N D^2(\mathcal R+\mathcal I)_{Jh}[Jv,Jw]=0 .
```
These follow by differentiating the normal equation with a fixed projector. The first tests linear mixing. The second detects a quadratic source missed by the linearized spectrum. Neither follows from a minimum along the retained family. A field-dependent projection would also require differentiating the projection and the kinetic term. The three-pulse example in *Cohesive Closure Repair* tests this distinction on a different finite potential; its coefficients are not substituted for the Yukawa data here.

<a id="sec:q79-relative-test"></a>

## A relative test for the particle interaction

A common change of frame rotates the links, the preparation and the detector together. Their scalar reading is unchanged. To test a physical constraint we must specify what stays fixed while the links move. Full Q79 \[[11](#ref-q79two)\] supplies a finite test in such a relative frame. Let $`k_0,k_1`$ represent the derivatives of the same quadratic particle energy at two consecutive clock positions. For a skew relative generator $`r`$, compare each $`k_j`$ with its conjugate by $`\exp(tr)`$, using the real Hilbert–Schmidt pairing, and sum the two overlaps to give $`H(t)`$. Then
``` math
H'(0)=0,\qquad H''(0)=-\sum_{j=0}^1\|[r,k_j]\|^2 .
```
Thus every skew variation passes the stationarity test, including ones that change the response. Preservation to second order for every input would supply a sufficient condition for the finite clock projection. The action above leaves that requirement open.

There is a second variation to check, this time of the state with the links held fixed. In the equal-exposure example of \[[11](#ref-q79two)\], $`a,b`$ weight the phase and shift terms in the half squared particle cost $`E`$. At the sum $`J_d`$ of the three transported preparations the derivative along $`w=\operatorname{diag}(2,-1,-1)`$ is
``` math
D E(J_d)[w]=-\tfrac{33}{2}a-32b,\qquad |d|=1 .
```
The three clock translates of $`w`$ sum to zero. If this cost enters with unit coefficient and $`w`$ is freely variable, the other terms must supply $`33a/2+32b`$ for stationarity. Changing the return phase $`d`$ alone cannot do so for nonnegative weights of positive sum. This test concerns an internal coefficient. Applying it to the profile $`Jh`$ above requires a map identifying the variations and their kinetic pairings.

## Which part of that force survives a common preparation?

For a different variation of the same quadratic comparison, take the normalized state $`j=I/\sqrt3`$ in ordinary Hilbert–Schmidt units. Set $`h=E_{00}`$, $`R=I-h+E_{10}+E_{02}`$, $`S=\operatorname{diag}(0,-\bar\omega,-\omega)`$, $`\omega=e^{2\pi i/3}`$. Define $`T_M v=(Mv+vM)/2`$, $`A=T_RT_R^\dagger`$, $`B=T_ST_S^\dagger`$. The finite cost under test is $`E(v)=\langle v,(aA+bB)v\rangle/2`$.

Suppose the two preparations are individually generated by spectral functions of $`A`$ and $`B`$ on $`j`$. Saturating the minimal weak current requires the unit vectors to agree up to phase. Their common cyclic space has columns $`F=(h,(I-h)/\sqrt2)`$: the shift generates this plane and both columns are in the phase cyclic space. Set $`Q=FF^\dagger`$. The common positive curve is
``` math
v(r)=\operatorname{diag}(\sqrt{3-2r},\sqrt r,\sqrt r)/\sqrt3,
 \qquad 0<r<3/2 .
```
At $`r=1`$ the state is $`j`$, not $`J_d`$, and its tangent is $`-w/(2\sqrt3)`$. Direct multiplication gives
``` math
\left.\frac{dE(v(r))}{dr}\right|_{1}=\frac{a+2b}{6},
 \qquad
 (I-Q)\nabla E(j)=
 \frac{a}{2\sqrt3}(E_{01}+E_{02}+E_{10}+E_{20}) .
```
Thus the squared normal force is $`a^2/3`$. A multiplier for the unit norm acts along $`j`$ and cannot cancel this force. Neither can the shift term: $`B`$ preserves the plane. In fact $`F^\dagger A(I-Q)AF=F^\dagger AF/4`$ and the latter is positive definite. The normal equation has to hold along the motion, not only at its start.

There is a useful limiting case. At $`a=0`$ the contribution is exactly $`br/3`$ and there is no normal component. A pulse in the shift weight then has the form of a drive in a restricted negative gradient model. This does not select zero phase weight, require a pulse, or convert the signed kinetic action into that model. For example $`K(D^2)'K=0`$ for the kernel projection $`K`$ of a differentiable self-adjoint matrix $`D`$, even when a positive geometric displacement cost on that kernel is nonzero. The missing equation for this cost is the variation of the remaining action or a constraint supplying the reaction. We can now exhibit the latter under an operational hypothesis.

<a id="sec:joint-reaction"></a>

## One reusable interaction supplies the normal reaction

The preceding question has a positive answer for a definite variational problem. The restriction is on a particle *operation*, not merely on a state. Keep the centre normalization and the family matrices. In both grades embed the same positive Hermitian $`v\in M_3(\mathbb C)`$, $`\operatorname{tr}v^2=1`$. Use ordinary Hilbert–Schmidt units and real parts for variations. The two compressed factors relative to the centre are
``` math
f=\tfrac32\operatorname{tr}(v^2R),\qquad
 g=3\operatorname{tr}(v^2S).
```
In the enlarged scalar image the two charged routes use one column $`D`$. At the centre their joint image is $`\{(D,D)\}`$; after displacement it is $`\{(gD,fD)\}`$. These spaces meet away from zero if and only if $`f=g\ne0`$. Thus keeping even one nonzero charged operation in the same comparison frame requires
``` math
\Psi(v)=\operatorname{Re}\operatorname{tr}(v^2(R-2S))=0 .
```
This test already applies before choosing the four-dimensional alignment. Preserving the aligned real image further requires a real common factor, by antilinearity. The positive embeddings have overlap $`\operatorname{tr}(v_1v_0)I`$ with trivial unitary polar part, so no independent phase comes from this comparison. Mere transport of labels or permission to refit a family matrix would not give the same condition.

Relabel the preceding shift weight by $`c`$, and set $`b=I-h`$. Test the energy
``` math
\begin{split}
 E(v)&=\tfrac12\langle v,(\kappa\mathcal L+aA+cB)v\rangle,\qquad
             a>0,\quad c\ge0,\quad\kappa\ge0,\\
 \mathcal L&=4I-\operatorname{Ad}_X-\operatorname{Ad}_{X^*}
                -\operatorname{Ad}_Z-\operatorname{Ad}_{Z^*},
 \end{split}
```
where $`X=\operatorname{diag}(1,\bar\omega,\omega)`$ and $`Ze_i=e_{i+1\bmod 3}`$. This is a finite comparison, not the three-link quartic. Denote the real Hessians of $`E,\Psi`$ on Hermitian matrices by $`G,H`$, respectively. At $`v=xh+db`$, $`x,d>0,\ x^2+2d^2=1`$, put $`m=(E_{01}+E_{10}+E_{02}+E_{20})/2`$. Multiplication gives
``` math
Hv=(x+d)m,\quad (I-Q)Gv=\tfrac a4(x+3d)m,\quad
 \lambda=\frac{a(x+3d)}{4(x+d)} .
```
Thus $`Gv-\lambda Hv=QGv`$. The imaginary constraints have orthogonal gradients and need no further multiplier here. At $`j`$ the reaction in the negative gradient is $`+am/\sqrt3`$. Without it the unconstrained unit-sphere velocity gives $`\dot\Psi=-2a/3`$. A smooth squared matching penalty has zero gradient there. In unrestricted complex amplitudes the same subtraction leaves $`a(x-d)(E_{01}-E_{02}-E_{10}+E_{20})/8`$. Both the domain and exact enforcement matter.

The constrained negative gradient is tangent to the diagonal curve by the displayed calculation on *all* Hermitian directions. For $`y=(x,\sqrt2d)^t`$ it gives
``` math
\dot y=-(M-\rho I)y,\quad \rho=y^tMy,\qquad
 M=\begin{pmatrix}
 2\kappa+a/2&\sqrt2(a/4-\kappa)\\
 \sqrt2(a/4-\kappa)&\kappa+5a/4+c
 \end{pmatrix}.
```
It is the normalized $`e^{-tM}y(0)`$ inside the positive arc. The common factor $`r=3d^2`$ has velocity $`-(a+2c)/3`$ at the centre. For $`\kappa>a/4`$ the ground eigenline is positive and attracts this arc. The minimum satisfies $`0<d_*<x_*`$. At equality the centre flows to the rank-one boundary, while below threshold it reaches $`d=0`$ in finite time. This last assertion is about the arc only.

## The minimum on the entire Hermitian carrier

For $`\kappa>a/4`$ the positive ground vector $`v_*=Fy_*`$ is the unique positive minimum even if only $`\Psi=0`$ is imposed on the unit sphere. Here is a certificate that does not assume the minimizing plane. Let $`\mu`$ be the smaller eigenvalue of $`M`$, take $`\lambda`$ at $`v_*`$, and put $`\sigma=3a/8-\lambda/2`$. Use the two columns of $`F`$ followed by the Hermitian orthonormal vectors
``` math
\begin{aligned}
 V&=(-E_{01}+E_{02}-E_{10}+E_{20})/2,&
 Y&=i(-E_{01}-E_{02}+E_{10}+E_{20})/2,\\
 C_1&=(E_{12}+E_{21})/\sqrt2,&C_2&=i(E_{12}-E_{21})/\sqrt2,\\
 m,\qquad m'&=i(E_{01}-E_{02}-E_{10}+E_{20})/2,&
 l&=(E_{11}-E_{22})/\sqrt2 .
 \end{aligned}
```
Set $`l_6=6\kappa+3a/8+c/4,\ l_5=5\kappa+5a/4+c/4`$. The diagonal blocks of $`G-\lambda H`$ are
``` math
M,\quad l_6 I_2,\quad l_5 I_2,\quad
 (4\kappa+7a/8+c/4)I_2,\quad 3\kappa+5a/4+c .
```
The remaining entries, listed once per symmetric pair, are
``` math
\begin{aligned}
 (F,m)&:w=(a/4-\lambda,\sqrt2\sigma)^t,&
 (V,l)&:-\sqrt2\sigma,\\
 (C_1,m)&:\sqrt2(\sigma-\kappa),&
 (C_2,m')&:-\sqrt2(\sigma+\kappa).
 \end{aligned}
```
In particular $`w\perp y_*`$. Subtract $`\mu I`$. We have $`\mu\le2\kappa+a/2`$, $`a/4\le\lambda\le a/2`$ and $`a/8\le\sigma\le a/4`$. The $`V,l`$ entries are at least $`7a/8,a`$ with squared coupling at most $`a^2/8`$, and the $`Y`$ entry is positive. The gap of $`M`$ has square
``` math
9(\kappa-a/4-(a/2+c)/9)^2+8(a/2+c)^2/9 .
```
The gap exceeds $`3a/8`$, so eliminating the nonzero line of $`M-\mu I`$ costs less than $`a/2`$ on $`m`$. Eliminating either $`C_i`$ costs at most $`2(\kappa+a/4)/3`$ on its partner since $`l_5-\mu\ge3(\kappa+a/4)`$. Both remaining entries are at least
``` math
2\kappa+3a/8-2(\kappa+a/4)/3-a/2
                =4(\kappa-a/4)/3+a/24>0 .
```
Thus $`G-\lambda H-\mu I`$ is positive semidefinite with kernel precisely the ground line. Since $`2\Psi(v)=\langle v,Hv\rangle`$, this bounds $`2E`$ below by $`\mu`$ on the matched unit sphere. Only the positive equality point is admissible, and the constrained Hessian there is strictly positive. The centre is not stationary.

This proof fixes neither the physical coefficients nor the rule selecting the comparison. The normal multiplier is deduced from reusability of the charged operation in one common embedding. The positive minimum does not follow from repeated self-composition alone. In particular it does not restore equal-length stationarity for the different quartic above. The matrix and domain checks are reproduced in the research supplement *Can one common weak field supply the missing reaction?*, 24 December 2026.

<a id="sec:concentrated"></a>

# Can stability determine which scalar fields are varied?

There are two ways to ask for a common doublet. One can vary the three links independently and look for a common stationary point. The preceding counterexample rules out that inference for the tested quartic. Alternatively, one can ask which invariant linear spaces could sustain a stable vacuum with the spectral concentration of the specified particle data. This second question has a positive, conditional answer. It does not require guessing a projector.

## Observable and domain

In common weak coordinates write $`Z=[U,V,N]\in\mathbb C^{2\times3}`$ and $`D=TV`$ with $`T(z_1,z_2)=(-\bar z_2,\bar z_1)`$. The particle links are $`[U Y_u,D Y_d]`$ and $`[N Y_\nu,D Y_e]`$, with the products understood as tensor products. Let $`\mathcal S`$ be a fixed real linear space of *total* fields. It contains $`[e_1,e_1,e_1]`$ and is invariant under the common defining weak action including the continuous phase. It therefore contains $`\mathcal S_0=\{[h,h,h]:h\in\mathbb C^2\}`$. An invariant affine space already contains zero by the sign reversal. A nonlinear constraint is not addressed.

Index the sectors by $`U,D,N`$, with the middle coordinate represented by $`V`$. Let $`a_i,b_i`$ sum the squared and fourth powers of the family singular values, respectively, including three quark colours and combining down and charged lepton in $`D`$. Set $`q_i=a_i\|Z_i\|^2,\ Q=\sum_i q_i,\ k_i=b_i/a_i^2`$. Here $`a_i>0,\ 0<k_i\le1`$. Directly squaring the two-column Gram matrices gives
``` math
\begin{split}
 B&=\sum_i k_i q_i^2+C,\\
 C&=6\|Y_u^*Y_d\|_F^2|\det(U,V)|^2+
       2\|Y_\nu^*Y_e\|_F^2|\det(N,V)|^2 .
 \end{split}
```
Both cross coefficients are positive on the supplied data. With $`M`$ the completed Hermitian 96-state mass link, chirality and conjugation give $`\operatorname{Tr}M^2=4Q,\ \operatorname{Tr}M^4=4B`$. Define
``` math
E=B/Q^2,\qquad d_{\rm eff}=
 \frac{(\operatorname{Tr}M^2)^2}{\operatorname{Tr}M^4}=\frac4E .
```
This dimensionless participation ratio is unchanged by a common rescaling or unitary frame change. It is not a rank, a number of particles or a trace on the 864-dimensional carrier.

## An obstruction on every larger space

**Claim.** Suppose $`\mathcal S`$ strictly contains $`\mathcal S_0`$. At a nonzero local minimum of $`F(Q)+\lambda B`$ on $`\mathcal S`$, for $`\lambda>0`$, necessarily
``` math
E\le K_*:=\max_{i<j}\frac{k_i k_j}{k_i+k_j}.
```
The same necessary condition holds in a joint problem with geometry held fixed along these trial curves, provided the indicated variations are allowed and the other terms depend on $`Z`$ only through $`Q`$. No stability in an omitted direction is presumed.

#### Proof.

The real span of the common group acts by all complex two-by-two matrices on the left: take the identity and the three Pauli matrices and their imaginary multiples. Row extraction and placement show that the two rows can independently range over one complex space $`L\subset\mathbb C^3`$. It contains $`(1,1,1)`$; here $`\dim_{\mathbb C}L\ge2`$.

If $`Z`$ has rank two, choose a nonzero Hermitian $`H`$ with $`Z_i^*H Z_i=0`$ on all three columns. There are four real unknowns and only three constraints. The spanning columns force $`H`$ indefinite. Negate $`H`$ if necessary to make its trace nonpositive. Replacing $`Z`$ by $`\sqrt{I+sH}\,Z`$ at small positive $`s`$ fixes each length and multiplies $`C`$ by $`1+s\operatorname{tr}H+s^2\det H<1`$. Thus $`C=0`$ at a minimum. Rank two then forces $`V=0`$ with $`U,N`$ independent. Left multiplication varies their lengths independently. Minimization at fixed sum gives $`k_Uq_U=k_Nq_N`$, hence $`E=k_U k_N/(k_U+k_N)`$.

At rank one write $`Z=h z^t`$ with $`\|h\|=1`$ and $`z\in L`$. Now $`C=0`$. Put $`x_i=q_i/Q,\ s_i=k_i x_i`$. If $`s_i,s_j<E`$ for two sectors, choose nonzero $`w\in L`$ with the third coordinate zero. A complex phase makes $`\operatorname{Re}(\bar z_i w_i)=0`$, and a sign makes $`\operatorname{Re}(\bar z_j w_j)\ge0`$, including at zero entries. Under $`z\mapsto z+t w`$ for $`t>0`$ the two increments of $`q_i,q_j`$, in units of the original $`Q`$, are $`u,v\ge0`$ with $`r=u+v>0`$. Rescale by $`1/\sqrt{1+r}`$ to restore $`Q`$. The change of $`E`$ is at most
``` math
\frac{-2\min(E-s_i,E-s_j)r+(1-E)r^2}{(1+r)^2}<0
```
for sufficiently small $`t`$. This also works if both first derivatives vanish. The curve stays collinear, so it cannot gain cross energy. Therefore $`k_i x_i,k_j x_j\ge E`$ for some pair, and $`x_i+x_j\le1`$ proves the claim. $`\square`$

## Application and counterfactual

For the archived, unweighted Dirac family matrices at their own $`M_Z`$ scale the sector values are approximately
``` math
(k_U,k_D,k_N)=(0.333296606,0.302202085,0.943790552).
```
The normalized fourth moment at the common seed is $`0.3328740937`$; the upper bound on a larger space is $`K_*\simeq0.2463122315`$. Consequently a stable nonzero solution retaining even the coarse inequality $`d_{\rm eff}<16`$ requires exactly the common-doublet space, the image of the finite projector usually denoted A51. The observed profile gives $`12.01655544`$, while every larger space requires at least $`16.23955`$ at a minimum. This conclusion identifies a domain, not a preferred inner product on it.

There is also a test requiring less spectral information. If a single up singular value with its three colours carries fraction $`p>3/4`$ of $`Q`$, each of the other shares $`x\le1-p`$ obeys $`E-k_i x\ge p^2/3-k_i x(1-x)\ge p(4p/3-1)>0`$. This gives the forbidden two low sectors. At rank two the zero-cross case likewise fails because its two nonzero sectors must be balanced.

The alternative is real. In the larger space $`U=V`$ with $`N`$ free, minimize at collinearity and allocate $`Q`$ in proportion to $`(a_U+a_D)^2/(b_U+b_D)`$ and $`a_N^2/b_N`$. This retains labels but changes concentration. It is precisely why varying first and restricting afterwards gives a different answer. In the unweighted constant heat convention the radial ratio is $`4E=16/d_{\rm eff}`$; it is not a value of an absolute coupling. The one-scale weighted test in \[[12](#ref-QHiggs)\] uses different hypotheses. The two results are compatible: a stability requirement can constrain *which field* is varied without normalizing its kinetic energy. A physical action still has to justify that requirement, its state, and the absence of a compensating force in the excluded directions.

# What would a weak variation test before imposing the gauge equations?

The left weak generator in \[[14](#ref-QDomain)\] changes the route, not the sheet entries. In the first-order matter equation a transverse weak potential of variable strength can act by this generator times a spin matrix. A nonzero time derivative of a transverse potential gives electric curvature and need not be a change of frame. We test the case where the spin factors cancel on return, in a stationary cell with no spatial kinetic term. A source varied before imposing its own field equation is a hypothesis about access to a response, not an additional particle.

Use $`p,s`$ for the phase and shift routes of \[[13](#ref-QMotion)\], one colour or the lepton doublet. Put $`A_i=Y_iY_i^*`$, $`T_M X=(MX+XM)/2`$, $`B=T_R T_R^*, G=T_S T_S^*`$ and $`j=I/\sqrt3`$. On left inputs write
``` math
C_p(h)=\cos(h\sqrt{A_p\otimes B}),\qquad
 C_s(h)=\cos(h\sqrt{A_s\otimes G}),\qquad
 M(T)=(j|C_p(T)j).
```
The last notation contracts only the sheet variable. Launch the three phase families uniformly on the left, return to the same ordinary left space, and vary one real unit-strength exchange by $`\lambda`$ on the interval $`[l,r]\subset[0,T]`$. The negative mixed endpoint derivative of the coefficient of $`\lambda^2`$ is
``` math
-2\operatorname{Re}\frac13\operatorname{tr}
 \left[M(T)^*(j|C_p(T-r)C_s(r-l)C_p(l)j)\right].
```
Indeed two insertions ordered on the triangle have amplitude sign $`(-i)^2`$; a single exchange has no overlap with this final arm. Differentiating the two endpoints extracts the ordered integrand. Variation of $`T`$ permits three independent positive durations.

The free probability determines $`m_k=(j|B^k j)`$ recursively: the newest term of even degree $`2k`$ comes from either side and is proportional to $`\operatorname{tr}(A_p^k)>0`$. Subtract the response with the middle cosine replaced by $`I`$. Its first remaining middle derivative is the second and inserts $`-A_s\otimes G`$. In the outer durations take orders $`2a,2b`$. The term using all these powers in the two outer cosines has sheet factor $`\operatorname{Re}d_{ab}=\operatorname{Re}(B^a j|G B^b j)`$ and nonzero family factor $`\operatorname{tr}(A_s A_p^{a+b})/3`$. Derivatives falling on $`M`$ leave lower mixed entries of smaller total order. This gives a triangular recovery. Two orders in the weak strength do not mean two time samples.

#### A marked test.

Fix $`R=\left(\begin{smallmatrix}0&0&1\\1&1&0\\0&0&1\end{smallmatrix}\right)`$. Allow $`S=-\bar\omega P_1-\omega P_2`$ for any orthogonal resolution by three lines $`P_0,P_1,P_2`$, with $`\omega=e^{2\pi i/3}`$. The sheet square is
``` math
G=\tfrac14 I_9-\tfrac14|P_0)(P_0|
             +\tfrac34\sum_{i=1,2}|P_i)(P_i| ,
```
where the rank-one maps use the trace pairing with the adjoint. For coordinate lines the readings $`(m_2,\operatorname{Re}d_{10},\operatorname{Re}d_{20},
\operatorname{Re}d_{30},d_{22})`$ are $`(13/6,1,5/3,35/12,887/192)`$. The first is a phase check; it is not claimed to fix an arbitrary $`R`$. Write $`\delta_{ab}`$ for the real mixed difference from the coordinate value, $`C=B^2 I_3`$ and $`u_i=\operatorname{tr}(P_i C)-C_{ii}`$. Directly,
``` math
\begin{align*}
 3(-282\delta_{10}+320\delta_{20}-96\delta_{30})
    &=1-(P_0)_{00},\\
 12(\delta_{22}-\tfrac92\delta_{20})
    &=|u_1|^2+|u_2|^2+|u_1-u_2|^2 .
\end{align*}
```
For the first identity the Hermitian part of $`(-282B+320B^2-96B^3)I_3`$ is $`E_{00}-43I_3`$. For the second use $`\sum u_i=0`$ and the diagonal $`(3/2,5/2,5/2)`$ of $`C`$. Equality first forces $`P_0=E_{00}`$, then $`u_1=u_2=0`$. The remaining two off-diagonal entries of $`C`$ in the $`1,2`$ block are $`1/4,1/2`$, so a unit vector $`(v,w)`$ on either remaining line obeys $`\bar v w+2\bar w v=0`$, hence $`vw=0`$. This gives the two coordinate lines in either order. The calculation is a test of the ordinary response, not an inspection of the hidden sheet during propagation.

The local ordered history experiment of \[[13](#ref-QMotion)\] uses a different set of preparations and continuations to resolve the order. Identifying that experiment with the physical retarded response requires the actual retained kinetic states, spatial support, moving projection and all induced currents. The first gauge variation alone does not supply this information.

# Discrete spectra and quantization

Let $`D_X`$ be a self-adjoint internal Dirac-type or Laplace-type operator on the compact fiber with elliptic boundary conditions when a boundary is present.

<div class="theorem">

**Theorem 5** (Internal spectral discreteness). *If $`(D_X-i)^{-1}`$ is compact, then the spectrum of $`D_X`$ is discrete with finite-multiplicity eigenvalues accumulating only at infinity.*

</div>

<div class="proof">

*Proof.* Let $`c=i`$, $`R=(c-D_X)^{-1}`$ and $`E_z=\ker(z-D_X)`$. Factoring through $`c-D_X`$ reduces inversion at $`z`$ to $`1-(c-z)R`$. The compact Fredholm alternative gives finite kernel and surjectivity if injective. An inverse so obtained is bounded on the Hilbert space, and the graph component is recovered from $`D_X x=zx-y`$. Symmetry makes all eigenvalues real and distinct eigenspaces orthogonal. Infinitely many different eigenvalues in a bounded band would yield orthogonal unit vectors whose images under $`R`$ have norms bounded below, contrary to compactness.

For completeness restrict $`R`$ to the orthogonal complement of the closed span of the $`E_z`$. This complement is invariant by symmetry. For the restriction $`T`$, $`x=aTx`$ implies $`x=0`$, since a nonzero solution would supply an eigenvector at $`c-a`$. Thus $`1-aT`$ is invertible for every complex $`a`$. Symmetry on the graph gives
``` math
T^*\bigl(I-(c-\bar c)T\bigr)=T .
```
Hence $`T`$ commutes with its adjoint. A normal operator with spectrum contained in $`\{0\}`$ has norm zero. Injectivity of $`R`$ now forces the complement to vanish. Decompose $`(c-D_X)x`$ in this Hilbert sum and apply $`R`$. This gives $`x=\sum_z x_z`$ with $`x_z\in E_z`$ and, by subtraction, $`D_X x=\sum_z z x_z`$ for graph-domain vectors. ◻

</div>

This theorem justifies the mode expansion and finiteness of bounded spectral windows. A finite cutoff still requires an error estimate. A nil group, nil boundary, or divergent cost does not by itself imply compact resolvent or isolated minima. Moreover, spectral discreteness is not a derivation of quantum probabilities. Quantization still requires a state space, observable algebra, dynamics, constraints, and probability rule.

# A concrete compactification foothold

The simplest model showing what the spectral and reduction statements do is not the selected q79 geometry but a product $`M_{10}=Y_4\times T^6`$ with circle radii $`R_i`$. For a real scalar of ten-dimensional mass $`\mu`$, normalized Fourier modes give
``` math
\Phi(x,y)=
\sum_{\mathbf n\in\mathbb Z^6}
\phi_{\mathbf n}(x)
\prod_{i=1}^{6}
\frac{\exp(i n_i y_i/R_i)}{\sqrt{2\pi R_i}},
\qquad
m_{\mathbf n}^2
=\mu^2+\sum_{i=1}^{6}\frac{n_i^2}{R_i^2}.
```
Compactness has turned the internal differential operator into a discrete mass tower. The zero mode has mass $`\mu`$, while the first discarded mode is separated by a gap of at least $`\min_i R_i^{-2}`$ in squared mass. This is the elementary mechanism abstracted by the compact-resolvent theorem.

For translation-invariant polynomial interactions, a field that is constant on $`T^6`$ remains constant under multiplication. The zero-mode sector then closes on itself and setting every nonzero mode to zero is an exact consistent truncation. Internal dependence of background coefficients can invalidate this argument. Any nonzero net force in a discarded momentum invalidates exact removal there. The mass of a mode and the force sourcing it require separate checks. The example explains the logic only; it neither identifies the q79 fiber with $`T^6`$ nor supplies the missing q79 overlap kernels.

# Curvature and integrability

Let $`P_H`$ now denote a projector defining a horizontal distribution in a declared bundle, and let $`\nabla`$ be a connection. Its curvature is
``` math
F_\nabla=\nabla^2,
```
or locally $`F=\mathrm{d}A+A\wedge A`$. Frobenius failure of a distribution is tested by the vertical part of $`[X,Y]`$ for horizontal vector fields $`X,Y`$.

The condition $`\nabla S\ne0`$ says only that strain is nonparallel. It does not by itself imply nonintegrability, Riemann curvature, or the Einstein equations. Any curvature–strain coupling in [(3.1)](#eq:action) must be written with an explicit connection and varied to obtain its field equations.

# q79 Fu–Yau specialization

The current selected global compactification candidate is the q79 Fu–Yau branch with its declared complex, flux, spectral-cover, and HYM data. Known Hull–Strominger/Fu–Yau mathematics supplies a legitimate class of heterotic backgrounds once anomaly cancellation and the relevant bundle conditions are satisfied. The existence assumptions must be checked on that very member. In particular the marked signed boundary test of *Auditing Heterotic Flux Compactifications*, working version 10, excludes the unit under its period and comparison hypotheses. A hypothetical multiple is not a single matching. This restriction on the chosen spectral construction is not a no-go theorem for Fu–Yau spaces.

The auxiliary geometry $`L(3,1)\times\mathrm{Nil}_3`$ can support model calculations but is not the same manifold: its cohomology already differs from the q79 branch. The action must choose one background and integrate over that background. Literal $`S^1\times\mathrm{Lens}\times\mathrm{Nil}`$ and literal nesting are not used to define $`X_6`$.

The shared circle is encoded by $`L_{\rm shared}`$ and its connection. It is counted once and is not a time coordinate.

# Four-dimensional reduction

Let $`\{\chi_n(y)\}`$ be normalized internal modes and expand a field as
``` math
\Phi(x,y)=\sum_{n\in I_{\rm keep}}\phi_n(x)\chi_n(y)
 +\sum_{r\in I_{\rm disc}}\eta_r(x)\chi_r(y).
```
Setting all $`\eta_r`$ to zero is a consistent truncation only if their exact Euler–Lagrange equations vanish on the retained ansatz:
``` math
\left.\frac{\delta S_{10}}{\delta\eta_r}\right|_{\eta=0}=0
 \quad\text{for every }r\in I_{\rm disc}.
```

<div class="theorem">

**Theorem 6** (Conditional coherent reduction). *At a fixed truncation order, assume that the discarded linear operator is invertible on its declared domain with $`\|L_{\rm disc}^{-1}\|\le C/\lambda_{\rm gap}`$, and the source into discarded modes obeys $`\|J_{\rm disc}\|\le\epsilon`$. Then the leading linearized eliminated field obeys
``` math
\|\eta\|\le
 \|L_{\rm disc}^{-1}\|\,\epsilon
 \le \frac{C\epsilon}{\lambda_{\rm gap}},
```
and substitution gives the quadratic Schur–Feshbach correction. For the nonlinear equation $`L_{\rm disc}\eta+J_{\rm disc}+N(\eta)=0`$, also put $`L_{\rm disc}:D\to E`$ on Banach spaces with bounded inverse into the chosen domain norm. Require that $`T\eta=-L_{\rm disc}^{-1}(J_{\rm disc}+N(\eta))`$ preserves a closed ball about zero and has Lipschitz constant $`q<1`$ there, with $`N(0)=0`$. There is a unique solution in that ball and $`\|\eta\|\le C\epsilon/((1-q)\lambda_{\rm gap})`$. A local effective action additionally requires a controlled low-energy derivative expansion of the resulting generally nonlocal kernel.*

</div>

<div class="proof">

*Proof.* Write $`L=L_{\rm disc}`$ and $`J=J_{\rm disc}`$. The linear solution is $`-L^{-1}J`$. For example, on a real Hilbert block take $`J=Bx`$, $`L=L^*`$ and cross term $`\langle Bx,\eta\rangle`$. Put $`w=\eta+L^{-1}Bx`$. Completing the square gives
``` math
\tfrac12\langle Ax,x\rangle+\langle Bx,\eta\rangle
 +\tfrac12\langle L\eta,\eta\rangle
 =\tfrac12\langle(A-B^*L^{-1}B)x,x\rangle
  +\tfrac12\langle Lw,w\rangle .
```
Stationary substitution needs the inverse. A strict minimum in the discarded variable follows with a positive coercive bound. For the nonlinear equation apply the contraction theorem inside the complete ball. Since $`T0=-L^{-1}J`$,
``` math
\|\eta+L^{-1}J\|\le q\|\eta\|,\qquad
 (1-q)\|\eta\|\le\|L^{-1}\|\epsilon .
```
In particular $`\eta=0`$ is exact precisely when $`J=0`$ at the retained solution. ◻

</div>

The estimate also gives a sufficient locality test. Suppose a step requires jets through order $`r+d`$ of its source and argument to return an output jet through $`r`$. Induction from the zero field gives order at most $`r+nd`$ after $`n`$ steps. The pointwise error is at most $`q^n\|\eta\|`$. If the action density is Lipschitz in the discarded data with weight $`w\ge0`$, both densities are integrable, $`q`$ is uniform, and $`\int w\|\eta\|<\infty`$, the error of their integrals is at most $`q^n\int w\|\eta\|`$. For densities depending on derivatives, include all needed jets in the norm being controlled. In the affine case $`x=v+Ax`$ the remainder after $`n`$ terms is exactly $`A^n x`$. The locality hypothesis matters even at linear order. Exchanging the two points of a two-site field is an isometry equal to its own inverse, yet the value at one point cannot determine the inverse there. A gap alone supplies neither this jet bound nor nonlinear invariance.

# Gauge fixing, anomalies, and observables

A perturbative gauge theory built from [(3.1)](#eq:action) must include a common gauge-fixing, ghost, zero-mode, regulator, scale, and renormalization-scheme policy. BRST nilpotency and anomaly cancellation are equations to verify. Physical predictions require a functor from action parameters to renormalized local or scattering observables.

The current embedded-renormalized-SM closure imports standard BRST/Faddeev–Popov quantization at its declared profile tier. This is a valid reconstruction standard, but it is not a derivation of the BRST/path-integral or Born-record rules from MTT.

# Relation to the current numerical closure

At the adopted one-shared-physical-primitive/profile standard, the calculation repositories lock the finite $`27\times27`$ matrix, the physical finite Dirac operator at profile tier, charged Yukawa magnitudes, CKM rows, electroweak and threshold rows, multi-loop precision transport, and the renormalized observable functor. The final audit reports embedded renormalized-SM equivalence at that stated standard.

The Standard Model companion checks the exact rank of the Dirac-only profile as 92 and specifies the field dictionary under which ordered perturbative readings agree. Its tally of accepted obligations is a record of decisions. Deriving the inputs from one ten-dimensional source action would still require

1.  the world-in-world/q79 bundle-and-connection intertwiner;

2.  the selected normalized internal zero modes and overlap kernels;

3.  one common gauge-fixed Hessian and transport policy;

4.  the consistent-truncation or error theorem; and

5.  independent source selection if strict no-knob closure is claimed.

# Scoped action theorem

<div class="theorem">

**Theorem 7** (Regime-local action statement). *Fix the bundles and domain above and use the tensor transition laws for their curvature and covariant derivatives. Require invariant internal pairings, transported Clifford and mass maps, scalar potential and flux terms, and integrable densities with the metric measure. Then the bulk terms of [(3.1)](#eq:action) give a local covariant functional. Any comparison of the full action must in addition transport the boundary conditions, gauge choice, ghosts and their terms. On one such realization the spectral, doublet, pole and elimination results above apply jointly when their hypotheses hold on the same background. A local four-dimensional approximation uses the additional local expansion and error bounds.*

</div>

<div class="proof">

*Proof.* Write $`C`$ for the change on covariant indices and $`g,h`$ for the old and new inverse metrics, so $`C^t h C=g`$. If a covector changes by $`X'_i=\sum_a C_{ia}U X_a`$, contraction of two such covectors with $`h`$ and the new internal metric gives the old contraction by $`B'(Uu,Uv)=B(u,v)`$. Apply this twice to the gauge curvature. The Ricci contraction uses the same metric identity. For the spin change $`W`$, use $`\sum_i C_{ia}\Gamma'^i W=W\Gamma^a`$ and $`\mathcal M' W=W\mathcal M`$ in the two spinor pairings. Each local formula thus agrees on overlaps, and integration with the transported volume measure preserves the result. Gauge fixing need not preserve the unfixed gauge symmetry.

Apply the preceding theorems successively to the internal operator, the retained image, its kinetic and mass matrices, and the discarded equations. The graph expansion controls one application of the operator. Nonlinear products and integrated remainders require the extra regularity and bounds stated in the reduction. These tests are conditional on a common realization. In particular the uncorrected three-link quartic fails the nonzero aligned stationarity test. ◻

</div>

The theorem is conditional. It does not establish uniqueness of the action, derive the metric or dimension, select the q79 vacuum, or prove the full Standard Model without the listed source and observable maps.

# Conclusion

The action is a useful synthesis ansatz, not a universal derivation. Its value is that every physical promotion now has a recognizable mathematical gate: global geometry, connection, compact resolvent, scalar projector, canonical pole normalization, gauge consistency, and controlled reduction. The next decisive construction is the same-source q79 intertwiner followed by evaluation of the action’s normalized internal rows.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The action written here remains a regime-local ansatz. The exact q=79, finite-action, anomaly, HYM, and internal TT packets constrain or instantiate ingredients used by the ansatz, but they do not derive its continuum action, physical normalization, or ultraviolet completion. Profile rows are retained only as cross-checks on the lower effective target.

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

- (*derived exact*).

  Promoted direct K_threshold.Omega_H.lambda row.

- (*derived exact*).

  E6 Qpsi matter/exotic QCD anomaly cancellation audit.

- (*derived exact*).

  Exact-branch internal TT support certificate; physical normalization remains open.

- (*numeric certified*).

  Weighted-theta Fourier-tail and Wiener contraction certificate.

- (*derived exact*).

  Executable q=79 exact-branch audit.

- (*derived exact*).

  CRT q=79 theorem on the selected exact branch.

- (*derived exact*).

  Sparse 27x27 qutrit-Weyl left-action realization.

= by -

#### Corpus-state cross-checks.

- (*profile replay*).

  Versioned Yu, Yd, Ye and lambda_H profile packet.

- (*numeric certified*).

  Three selected CKM profile rows and uncertainty comparison.

- (*profile replay*).

  Current non-looping global status and source-certificate map.

- (*profile replay*).

  Twelve-obligation embedded renormalized-SM equivalence audit.

- (*profile replay*).

  Measured two-splitting neutrino profile, masses and Dirac Yukawa rows.

- (*profile replay*).

  Fifteen measured source coordinates, Jacobian and covariance transport.

- (*profile replay*).

  Eight-coordinate SMDR output with positive-definite 8x8 covariance.

- (*derived exact*).

  Promoted P_EW source row at the declared one-shared-primitive standard.

= by -

#### Open boundary (not evidence of closure).

- (*open*).

  Current 2/9 strict no-knob upgrade ledger.

No imported row changes theorem ownership or promotes a neighboring claim: all local statements retain their stated hypotheses, domains, and limitations.

# References

<a id="ref-FrozenGerm"></a>

\[1\] P. Nero, *Curved cyclic repair germ*, R1-T1, frozen result , 2026. <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_curved_cyclic_repair_germ/artifact.json>.

<a id="ref-FrozenAnchor"></a>

\[2\] P. Nero, *Variational anchor, multiplier lift, and normal square*, H4-T9, 2026. <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_variational_anchor_multiplier_lift/artifact.json>.

<a id="ref-FrozenMC"></a>

\[3\] P. Nero, *Cyclic Maurer–Cartan action and twisted descent*, H4-T10, 2026. <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_cyclic_mc_action_descent/artifact.json>.

<a id="ref-FrozenCotangent"></a>

\[4\] P. Nero, *q79 shared-line neutrality and cyclic cotangent completion*, H4-T14, 2026. <https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_string_cyclic_cotangent/artifact.json>.

<a id="ref-Cohesive14"></a>

\[5\] P. Nero, *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows: From Nonlinear Defects to Tangent Semigroups, with the Physical-Action Boundary*, version 14, string-algebroid and BV sections, MTT papers repository, 2026.

<a id="ref-FiniteSpan"></a>

\[6\] P. Nero, *From Modal Triplet Theory to Noncommutative Geometry*, version 7, section on finite one-forms and the Higgs sector, 2026.

<a id="ref-SpectralProjection"></a>

\[7\] P. Nero, *The Spectral Action as a Conditional Shadow of Coherent Fixed-Point Geometry*, version 3, *Projection and variation*, p. 7, 2026.

<a id="ref-WeinbergEFT"></a>

\[8\] S. Weinberg, *The Quantum Theory of Fields, Vol. II*, Cambridge University Press, 1996.

<a id="ref-FuYau"></a>

\[9\] J.-X. Fu and S.-T. Yau, *The theory of superstring with flux on non-Kahler manifolds and the complex Monge–Ampere equation*, J. Differential Geom. 78 (2008).

<a id="ref-MTTSM"></a>

\[10\] P. Nero, *MTT Current True SM Closure Consolidated Ledger*, internal theorem and verification packet, 2026.

<a id="ref-q79two"></a>

\[11\] P. Nero, *The Q79 Construction in Modal Triplet Theory*, manuscript 7, Sec. 15, pp. 28–31, private review draft, 24 December 2026.

<a id="ref-QHiggs"></a>

\[12\] P. Nero, *From Modal Triplet Theory to a Standard-Model Sector Exact Finite Structure, Profile-Level Equivalence, and the No-Knob Boundary*, Zenodo, version 13 (2026). <https://doi.org/10.5281/zenodo.16950516>

<a id="ref-QMotion"></a>

\[13\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468>

<a id="ref-QDomain"></a>

\[14\] P. Nero, *From Modal Triplet Theory to Noncommutative Geometry: A Typed Almost-Commutative Encoding and Its Current Finite-Triple Frontier*, Zenodo, version 15 (2026). <https://doi.org/10.5281/zenodo.17162075>
