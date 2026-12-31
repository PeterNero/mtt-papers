---
abstract: |
  We relate fixed points, positive Hessians, heat kernels, coherent projectors and perturbative graphs by one structural theorem. Begin with a nonlinear defect section $`\Phi`$ on a metric configuration space and the positive repair cost $`\mathcal{C}=\frac12\left\lVert \Phi \right\rVert^{2}`$. Its negative gradient is closure repair. At a zero-defect fixed point the Hessian is exactly the normal operator $`D\Phi^{\dagger}D\Phi`$; its heat semigroup, Green operator, spectral projectors, local kernel, and complete finite repair-vertex jet are then different mathematical shadows of the same linearized source. At a nonzero-defect critical point an additional covariant residual term is present, so the normal-square formula cannot be used without qualification.

  The construction is extended to local Cech descent and to an $`\alpha`$-twisted cohesive module. The projective twist cancels in the endomorphism algebra, the Maurer–Cartan curvature $`F(a)=da+a^{2}`$ gives a canonical nonlinear repair residual, and a chosen Hermitian structure yields the Hodge operator and tangent heat flow. An exact stratified example shows simultaneously that the full cohesive operator may remain regular while every uniform fiberwise Green operator diverges across a cohomology-rank jump. Compatible isometric intertwiners transport the repair flow, functional calculus, projectors, kernels, and formal graph coefficients.

  The paper also proves the necessary boundary. A positive repair square is not a signed physical action. It loses first-order sign, phase, Morse index, causal support, and generally the physical interaction vertices. A direct action requires a variational anchor satisfying Helmholtz conditions; a universal multiplier lift always exists; and a cyclic Maurer–Cartan source admits a Chern–Simons-type signed action. For the q79 program, the cohesive Hartshorne–Serre benchmark closes the structural chain exactly after a Hermitian choice. Selection of the physical $`V_3/W_9`$ endpoint, its HYM metric, full Hull–Strominger action, Lorentzian domains, and the continuum-to-finite intertwiner remain open. Thus closure repair explains why the operator and kernel language should recur, without promoting that recurrence into a completed theory of dynamics or quantization. A fourth-order return bounds a proposed common material derivative in a two-visit experiment.
bibliography:
- main.bib
current_version: "v26"
date: 31 December 2026
generated_from_main_tex_sha256: 9bce9a3f07c759737cf3775625a0ba15b3952603d8eb71adca5e3b2bbfd5aed6
paper_id: cohesive-closure-repair-and-its-hodge-kernel-and-projection-shadows
release_state: edition
title: "Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows: From Nonlinear Defects to Tangent Semigroups, with the Physical-Action Boundary"
author:
- Peter Nero
---

# Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows: From Nonlinear Defects to Tangent Semigroups, with the Physical-Action Boundary

Peter Nero. 31 December 2026

## Abstract

We relate fixed points, positive Hessians, heat kernels, coherent projectors and perturbative graphs by one structural theorem. Begin with a nonlinear defect section $`\Phi`$ on a metric configuration space and the positive repair cost $`\mathcal{C}=\frac12\left\lVert \Phi \right\rVert^{2}`$. Its negative gradient is closure repair. At a zero-defect fixed point the Hessian is exactly the normal operator $`D\Phi^{\dagger}D\Phi`$; its heat semigroup, Green operator, spectral projectors, local kernel, and complete finite repair-vertex jet are then different mathematical shadows of the same linearized source. At a nonzero-defect critical point an additional covariant residual term is present, so the normal-square formula cannot be used without qualification.

The construction is extended to local Cech descent and to an $`\alpha`$-twisted cohesive module. The projective twist cancels in the endomorphism algebra, the Maurer–Cartan curvature $`F(a)=da+a^{2}`$ gives a canonical nonlinear repair residual, and a chosen Hermitian structure yields the Hodge operator and tangent heat flow. An exact stratified example shows simultaneously that the full cohesive operator may remain regular while every uniform fiberwise Green operator diverges across a cohomology-rank jump. Compatible isometric intertwiners transport the repair flow, functional calculus, projectors, kernels, and formal graph coefficients.

The paper also proves the necessary boundary. A positive repair square is not a signed physical action. It loses first-order sign, phase, Morse index, causal support, and generally the physical interaction vertices. A direct action requires a variational anchor satisfying Helmholtz conditions; a universal multiplier lift always exists; and a cyclic Maurer–Cartan source admits a Chern–Simons-type signed action. For the q79 program, the cohesive Hartshorne–Serre benchmark closes the structural chain exactly after a Hermitian choice. Selection of the physical $`V_3/W_9`$ endpoint, its HYM metric, full Hull–Strominger action, Lorentzian domains, and the continuum-to-finite intertwiner remain open. Thus closure repair explains why the operator and kernel language should recur, without promoting that recurrence into a completed theory of dynamics or quantization. A fourth-order return bounds a proposed common material derivative in a two-visit experiment.

# Revision note: Version 26

**Supersedes.** Version 25.

**Reason.** Coincidence of two geometric readings at a mark does not establish a common derivative.

**Resolution.** Locate the omitted contribution at a restart and compute a fourth-order test of a common material rate.

**Retained content.** The action and its separation from a projected evolution are retained.

**Remaining boundary.** The inequalities are necessary tests on a specified arc, not a selection of the physical rate or speed.

# The question before the operator

Many physical formalisms begin with an operator. One specifies a Hamiltonian, a Laplacian, a Dirac operator, a Hessian, or a propagator and then asks what it does. MTT begins one question earlier:

> What is being repaired, and why should its first observable shadow be an operator at all?

The answer developed here is deliberately modest. Suppose a state is admissible when a nonlinear defect vanishes. The squared size of the defect is then a natural nonnegative cost. Its gradient points in the direction in which inadmissibility grows most rapidly; its negative gradient therefore defines a repair flow. Linearizing that flow at an exact admissible state produces a positive normal operator. Once that operator exists, the heat semigroup, Green operator, spectral projectors, and local kernels belong to ordinary functional analysis.

This does not make every physical operator a theorem of MTT. It identifies one precise mechanism by which a large and important class of operators can arise. The mechanism has hypotheses, and several of them carry physical content: the configuration space, defect bundle, metric, connection, domain, background, and interpretation must all be selected. Hiding any one of these choices inside the word “closure” would merely relocate the input.

The central distinction of this paper is therefore:

> **The repair operator is derived from a selected defect and metric. The selected defect and metric are not derived by notation.**

## How to read the paper

Readers interested in the universal differential geometry may read <a href="#sec:residual-hessian,sec:dynamics" data-reference-type="ref+label" data-reference="sec:residual-hessian,sec:dynamics">[sec:residual-hessian,sec:dynamics]</a>. The cohesive and q79 construction is in <a href="#sec:cohesive,sec:q79" data-reference-type="ref+label" data-reference="sec:cohesive,sec:q79">[sec:cohesive,sec:q79]</a>. The operator, kernel, and projection chain is proved in <a href="#sec:hodge,sec:descent-projection" data-reference-type="ref+label" data-reference="sec:hodge,sec:descent-projection">[sec:hodge,sec:descent-projection]</a>. The relation to perturbative graphs is in [13](#sec:graphs). The crucial warning that repair is not automatically action appears in [14](#sec:action-boundary). The final status and theorem-ownership tables are in <a href="#sec:ownership,sec:frontier" data-reference-type="ref+label" data-reference="sec:ownership,sec:frontier">[sec:ownership,sec:frontier]</a>.

## Vocabulary of claim strength

We use four labels throughout.

1.  **Exact** means proved from the displayed assumptions.

2.  **Exact structural benchmark** means proved on the named q79 object, but not promoted to the selected physical endpoint.

3.  **Conditional transport** means the conclusion follows if the stated chain, metric, or transform intertwiner exists.

4.  **Open physical promotion** means that the required source object or comparison has not been constructed and certified.

These labels are part of the mathematics. They prevent a theorem about an available representation from being mistaken for a theorem selecting the representation realized in nature.

<a id="sec:residual-hessian"></a>

# Residual geometry and the repair Hessian

## The nonlinear source

Let $`(\mathcal{M},g)`$ be a finite-dimensional Riemannian manifold. The same formulas extend to a Hilbert manifold when the derivatives, adjoints, and domains used below exist. Let
``` math
(\mathcal{E},h,\nabla^{\mathcal{E}})\longrightarrow \mathcal{M}
```
be a real metric or complex Hermitian vector bundle with metric connection, and let
``` math
\Phi\in\Gamma(\mathcal{E})
```
be a twice differentiable defect section. In the complex case every scalar pairing below means its real part. Define <a id="eq:repair-cost"></a>
``` math
\begin{equation}
\mathcal{C}(p)=\frac12 h\bigl(\Phi(p),\Phi(p)\bigr).

\end{equation}
```

At $`p\in\mathcal{M}`$, write
``` math
\begin{align}
r_p&=\Phi(p),\\
J_pX&=\nabla_X^{\mathcal{E}}\Phi,\\
B_p(X,Y)&=
\nabla_X^{\mathcal{E}}\nabla_Y^{\mathcal{E}}\Phi
-\nabla_{\nabla_X^{\mathcal{M}}Y}^{\mathcal{E}}\Phi.
\end{align}
```
The tensor $`B_p`$ is the covariant second derivative of the defect.

<div id="thm:residual-hessian" class="theorem">

**Theorem 1** (Covariant residual-Hessian identity). *For every $`X,Y\in T_p\mathcal{M}`$, <a id="eq:first-variation"></a><a id="eq:full-hessian"></a>
``` math
\begin{align}
\mathrm{d}\mathcal{C}_p(X)&=h(r_p,J_pX),
\\
\mathop{\mathrm{Hess}}_p\mathcal{C}(X,Y)&=
h(J_pX,J_pY)+h(r_p,B_p(X,Y)).

\end{align}
```
Equivalently, <a id="eq:operator-hessian"></a>
``` math
\begin{equation}
\mathop{\mathrm{grad}}\mathcal{C}(p)=J_p^{\dagger}r_p,
\qquad
H_p=J_p^{\dagger}J_p+S_{r_p},

\end{equation}
```
where
``` math
g(S_{r_p}X,Y)=h(r_p,B_p(X,Y)).
```
The residual form is symmetric, including when $`\nabla^{\mathcal{E}}`$ has curvature.*

</div>

<div class="proof">

*Proof.* Metric compatibility gives
``` math
X[\mathcal{C}]=h(\nabla_X^{\mathcal{E}}\Phi,\Phi),
```
which proves [(2.5)](#eq:first-variation). Differentiate once more and subtract the Levi–Civita correction:
``` math
\begin{align*}
\mathop{\mathrm{Hess}}\mathcal{C}(X,Y)
&=X[\mathrm{d}\mathcal{C}(Y)]-\mathrm{d}\mathcal{C}(\nabla_X^{\mathcal{M}}Y)\\
&=h(\nabla_X^{\mathcal{E}}\Phi,\nabla_Y^{\mathcal{E}}\Phi)
+h\!\left(\Phi,
\nabla_X^{\mathcal{E}}\nabla_Y^{\mathcal{E}}\Phi
-\nabla_{\nabla_X^{\mathcal{M}}Y}^{\mathcal{E}}\Phi\right).
\end{align*}
```
This is [(2.6)](#eq:full-hessian). The antisymmetric part of $`B`$ is $`R^{\mathcal{E}}(X,Y)\Phi`$. Curvature of a metric or Hermitian connection is skew-adjoint, so $`\operatorname{Re}h(\Phi,R^{\mathcal{E}}(X,Y)\Phi)=0`$. The residual term is therefore symmetric. ◻

</div>

<div id="cor:zero-normal-square" class="corollary">

**Corollary 2** (Exact-zero normal square). *If $`p_*`$ is an exact closure state, $`\Phi(p_*)=0`$, then <a id="eq:normal-square"></a>
``` math
\begin{equation}
\mathop{\mathrm{grad}}\mathcal{C}(p_*)=0,
\qquad
\mathop{\mathrm{Hess}}_{p_*}\mathcal{C}=J_*^{\dagger}J_*\geq0.

\end{equation}
```
Moreover,
``` math
\ker\mathop{\mathrm{Hess}}_{p_*}\mathcal{C}=\ker J_*.
```*

</div>

This is the exact source of the positive repair Hessian used later. It is also the point at which a common shortcut must stop. Equation [(2.8)](#eq:normal-square) is not the general Hessian formula.

<div id="cor:nonzero-correction" class="corollary">

**Corollary 3** (Nonzero-defect correction). *A state $`p`$ is critical precisely when
``` math
J_p^{\dagger}r_p=0.
```
If $`r_p\neq0`$, the Hessian is
``` math
J_p^{\dagger}J_p+S_{r_p},
```
and the second term generally cannot be reconstructed from $`r_p`$ and $`J_p`$ alone. On $`\ker J_p`$ the second variation equals the quadratic form of $`S_{r_p}`$. When that form vanishes in a direction, higher orders may decide stability along that direction.*

</div>

#### What a flat direction leaves open.

Take scalar residuals $`\Phi_\pm(t)=1\pm t^4`$ and costs $`\mathcal{C}_\pm=\Phi_\pm^2/2`$. At zero the residual is one and both derivatives through order two vanish. In particular every direction lies in the Jacobian kernel and the two Hessians agree. Yet
``` math
\mathcal{C}_\pm(t)-\mathcal{C}_\pm(0)=\pm t^4+\tfrac12 t^8 .
```
For $`0<|t|<1`$ these quantities have opposite signs. The same second-order data allow a strict minimum and a strict maximum.

<div id="ex:nonzero-witness" class="example">

**Example 4** (Why the correction cannot be dropped). Let $`\Phi_a:\mathbb{R}\to\mathbb{R}^2`$ be
``` math
\Phi_a(x)=(x,x^2+a),
\qquad a=1.
```
At $`x=0`$, the residual is $`(0,1)`$, the derivative is $`(1,0)`$, and $`J^{\dagger}r=0`$. Thus $`x=0`$ is critical although the defect is nonzero. The Gram term is $`J^{\dagger}J=1`$, the residual correction is $`2`$, and
``` math
\mathop{\mathrm{Hess}}_0\mathcal{C}=3.
```
Using only the normal square would give the wrong local stiffness by a factor of three.

</div>

## Symmetry and physical zero modes

Let a Lie group $`G`$ act isometrically on $`\mathcal{M}`$ and fiberwise isometrically on $`\mathcal{E}`$, and suppose $`\Phi`$ is equivariant.

<div id="prop:orbit-zero" class="proposition">

**Proposition 5** (Orbit zero modes). *If $`p`$ is critical and $`\xi_{\mathcal{M}}(p)`$ is tangent to its $`G`$-orbit, then
``` math
\mathop{\mathrm{Hess}}_p\mathcal{C}\bigl(\xi_{\mathcal{M}}(p),Y\bigr)=0
```
for every $`Y\in T_p\mathcal{M}`$.*

</div>

<div class="proof">

*Proof.* Invariance gives $`\mathrm{d}\mathcal{C}(\xi_{\mathcal{M}})=0`$ identically. Differentiate in the direction $`Y`$. The term containing $`\mathrm{d}\mathcal{C}(\nabla_Y\xi_{\mathcal{M}})`$ vanishes at a critical point, leaving the claimed Hessian identity. ◻

</div>

Consequently, positivity in a gauge or phase-symmetric system means positivity on a slice normal to the symmetry orbit. Requiring strict positivity on the unreduced space would incorrectly reject the zero modes that encode the symmetry.

<a id="sec:dynamics"></a>

# Repair as a flow

## Dissipative and reversible parts

Pure repair is the negative-gradient equation <a id="eq:gradient-repair"></a>
``` math
\begin{equation}
\frac{\mathrm{d}u}{\mathrm{d}s}=-\mathop{\mathrm{grad}}\mathcal{C}(u).

\end{equation}
```
The parameter $`s`$ orders stabilization. It is not automatically Lorentzian time. A more general reversible–dissipative split is <a id="eq:reversible-dissipative"></a>
``` math
\begin{equation}
\frac{\mathrm{d}u}{\mathrm{d}s}=(K-\Gamma)\mathop{\mathrm{grad}}\mathcal{C}(u),

\end{equation}
```
where $`K`$ is skew-adjoint and $`\Gamma`$ is self-adjoint and positive semidefinite.

<div id="thm:repair-flow" class="theorem">

**Theorem 6** (Repair monotonicity and tangent generator). *Along every solution of [(3.2)](#eq:reversible-dissipative), <a id="eq:energy-monotone"></a>
``` math
\begin{equation}
\frac{\mathrm{d}}{\mathrm{d}s}\mathcal{C}(u(s))
=-g\bigl(\mathop{\mathrm{grad}}\mathcal{C},\Gamma\mathop{\mathrm{grad}}\mathcal{C}\bigr)\leq0.

\end{equation}
```
At a critical point $`p`$, the linearized generator is <a id="eq:linearized-general"></a>
``` math
\begin{equation}
D\bigl[(K-\Gamma)\mathop{\mathrm{grad}}\mathcal{C}\bigr]_p
=(K_p-\Gamma_p)H_p^{\sharp}.

\end{equation}
```
At an exact-zero state and for pure repair, the tangent equation is <a id="eq:tangent-heat"></a>
``` math
\begin{equation}
\partial_s v=-J_*^{\dagger}J_*v,
\qquad
v(s)=e^{-sJ_*^{\dagger}J_*}v(0).

\end{equation}
```*

</div>

<div class="proof">

*Proof.* Pair [(3.2)](#eq:reversible-dissipative) with $`\mathop{\mathrm{grad}}\mathcal{C}`$. The $`K`$-term vanishes by skew-adjointness, and positivity of $`\Gamma`$ gives [(3.3)](#eq:energy-monotone). At a critical point the derivatives of $`K`$ and $`\Gamma`$ multiply $`\mathop{\mathrm{grad}}\mathcal{C}(p)=0`$, so only the Hessian term remains. The exact-zero specialization follows from [2.2](#cor:zero-normal-square). ◻

</div>

<div id="cor:circulation-no-go" class="corollary">

**Corollary 7** (Strict-dissipation circulation no-go). *If $`\Gamma`$ is positive definite along a periodic orbit of [(3.2)](#eq:reversible-dissipative), that orbit is constant. A persistent circulation therefore requires a null-dissipation sector, a conservative sector, a relative equilibrium generated by symmetry, or external driving.*

</div>

This small result matters conceptually. A particle-like phase circulation cannot be obtained merely by drawing a loop around a strictly dissipative minimum. Repair explains stabilization. Reversible phase transport requires additional selected structure.

This also separates repair from stationary noise. Fixed Points III owns the stationary-ensemble obstruction for strict Lyapunov repair: under its integrability and invariance hypotheses, a stationary ensemble has zero dissipation almost everywhere. A closed finite-spatial-mode unitary model with compact resolvent supplies a different obstruction, namely recurrence rather than irreversible mixing. Removing only an occupation-number cutoff does not remove that finite-spatial-mode recurrence.

Thus a stationary diffusion limit needs an independently justified recurrent fast driver and a mixing/scaling argument, a continuum or thermodynamic limit, or a declared open system. Toral-chaos examples remain valid examples of separately supplied drivers; they are not flows of a strictly decreasing repair cost. These distinctions preserve the repair Hessian theorem and locate the extra dynamical input precisely. The stationary-ensemble argument belongs to Fixed Points III. The separate finite-spatial-mode theorem and its certified model calculations belong to the finite-mode companion \[[42](#ref-MTTFiniteModeCompanion)\]; their proofs are not duplicated here. Its improved cubic heat-trace bounds and phase-sensitive L11 channel interval are examples for a supplied Hamiltonian and preparation, not inputs to the present abstract repair-Hessian theorem or selected physical noise amplitudes.

## Fixed points and basins

The flow may possess many fixed points or many attraction basins. Their existence, uniqueness, regularity, and convergence require the familiar compactness, coercivity, analytic-semigroup, or Łojasiewicz–Simon hypotheses developed in Fixed Points I \[[43](#ref-MTTFixedPointsI2026)\]. The present paper does not duplicate those theorems. It supplies the upstream residual from which one eligible flow may be formed.

If a compact connected sector contains no zero of $`\Phi`$, the continuous cost $`\mathcal{C}`$ attains a positive minimum. Such a minimum is a mathematically precise persistent-defect candidate. It is not automatically a particle: its physical interpretation still depends on sector selection, stability modulo symmetry, reversible transport, and the map to observables.

<a id="sec:cohesive"></a>

# The cohesive source

## Why a complex rather than only a bundle

The q79 source program contains an $`\alpha`$-twisted Hartshorne–Serre object
``` math
\mathcal{S}_{\mathrm{HS}}\in D^b(J,\alpha)
```
with a bounded local perfect atlas. Its open-stratum contraction uses an inverse transverse coordinate and cannot pass through the exceptional stratum. Discarding the full complex would therefore erase precisely the place at which its cohomology rank changes.

Cohesive modules provide a lawful alternative. A bounded $`\alpha`$-twisted perfect atlas is represented by an $`\alpha`$-twisted graded smooth module $`E^\bullet`$ with an integrable antiholomorphic superconnection <a id="eq:cohesive-superconnection"></a>
``` math
\begin{equation}
\overline{\mathbb E}=\overline{\mathbb E}_0+\overline{\mathbb E}_1+\overline{\mathbb E}_2+\cdots,
\qquad
\overline{\mathbb E}^2=0.

\end{equation}
```
This is standard cohesive and twisted-complex mathematics \[[91](#ref-Quillen1985),[3](#ref-Block2005),[98](#ref-Wei2015),[99](#ref-Wei2018),[2](#ref-BismutShenWei2021),[5](#ref-BresslerEtAl2007)\]. The q79-specific statement is that the certified local atlas satisfies its hypotheses.

<div id="thm:end-untwist" class="theorem">

**Theorem 8** (Endomorphism untwisting). *Let the local projective transitions of $`E^\bullet`$ satisfy
``` math
G_{ij}G_{jk}G_{ki}=\alpha_{ijk}\mathrm{Id}.
```
Then $`\mathop{\mathrm{End}}(E^\bullet)`$ glues as an ordinary global graded algebra by conjugation. The commutator differential <a id="eq:end-differential"></a>
``` math
\begin{equation}
d_{\mathop{\mathrm{End}}}(T)=[\overline{\mathbb E},T]

\end{equation}
```
satisfies $`d_{\mathop{\mathrm{End}}}^{2}=0`$.*

</div>

<div class="proof">

*Proof.* On a triple overlap,
``` math
\operatorname{ad}(G_{ij})\operatorname{ad}(G_{jk})\operatorname{ad}(G_{ki})
=\operatorname{ad}(\alpha_{ijk}\mathrm{Id})=\mathrm{Id}.
```
Thus the scalar gerbe cocycle disappears from the endomorphism transition. The graded Jacobi identity and $`\overline{\mathbb E}^2=0`$ give
``` math
d_{\mathop{\mathrm{End}}}^{2}(T)=[\overline{\mathbb E}^2,T]=0.
```
 ◻

</div>

The twist has not vanished from the object. It has become invisible to the adjoint algebra. This is exactly what is needed for a global deformation complex without falsely trivializing the original gerbe.

## The canonical nonlinear residual

Set
``` math
\mathcal{A}=\Omega^{0,*}(\mathop{\mathrm{End}}E),
\qquad d=[\overline{\mathbb E},-].
```
For a degree-one perturbation $`a\in\mathcal{A}^1`$, define <a id="eq:mc-residual"></a>
``` math
\begin{equation}
F(a)=da+a^2=(\overline{\mathbb E}+a)^2.

\end{equation}
```
Then $`F(a)=0`$ precisely when the perturbed superconnection remains integrable. This is not an arbitrary polynomial chosen to resemble an interaction. It is the curvature of the perturbed cohesive source.

Choose a Hermitian structure and a gauge row. On degree one, let <a id="eq:mc-repair"></a>
``` math
\begin{equation}
\Phi_{\mathrm{MC}}(a)=\bigl(F(a),d_0^{\dagger}a\bigr),
\qquad
\mathcal{C}_{\mathrm{MC}}(a)=\frac12\left\lVert F(a) \right\rVert^2
+\frac12\left\lVert d_0^{\dagger}a \right\rVert^2.

\end{equation}
```

<div id="thm:mc-repair" class="theorem">

**Theorem 9** (Cohesive Maurer–Cartan repair). *At the integrable background $`a=0`$,
``` math
\begin{equation}
D\Phi_{\mathrm{MC}}(0)=(d_1,d_0^{\dagger}),
\end{equation}
```
and <a id="eq:mc-hodge"></a>
``` math
\begin{equation}
\mathop{\mathrm{Hess}}_0\mathcal{C}_{\mathrm{MC}}
=d_1^{\dagger}d_1+d_0d_0^{\dagger}
=\Delta_1.

\end{equation}
```
The tangent negative-gradient flow is
``` math
\partial_s a=-\Delta_1a,
\qquad
a(s)=e^{-s\Delta_1}a(0).
```
The nonlinear curvature also satisfies the Bianchi identity
``` math
d_aF(a)=0,
\qquad
d_a=d+[a,-].
```*

</div>

<div class="proof">

*Proof.* Differentiate [(4.3)](#eq:mc-residual) at zero. The quadratic term has zero first derivative, so $`DF(0)=d_1`$. Apply [2.2](#cor:zero-normal-square) to the two residual rows in [(4.4)](#eq:mc-repair). The Bianchi identity follows by expanding $`dF+[a,F]`$, using $`d^2=0`$ and the graded Leibniz rule. ◻

</div>

The algebraic residual is canonical once the cohesive object is fixed. The Hermitian metric, adjoint, normalization, and physical moment-map rows are not. In particular, $`d_0^{\dagger}a=0`$ is a gauge slice and must not be renamed the physical HYM equation.

<a id="sec:charge-curvature"></a>

# One charge, complementary curvature readouts

The preceding construction starts from a defect and a metric. The next question is whether its reversible, dissipative and curvature operators can come from fewer independent choices. Six finite/local source records give a precise partial answer. Here *charge* means an algebraic operator, as in a differential or supersymmetry charge, not an electric charge or a selected particle quantum number. The Hodge-square mechanism has established precedents in supersymmetric quantum mechanics \[[101](#ref-WittenMorse1982)\]. Its use here supplies a constrained source architecture, not a claim that the mechanism itself is new.

<a id="sec:central-qutrit-character"></a>

## The shared center must be specified as a representation

On a qutrit basis $`e_j`$, $`j\in\mathbb Z_3`$, put
``` math
Xe_j=e_{j+1},\qquad Ze_j=\omega^j e_j,\qquad \omega^3=1,
 \quad \omega\ne1.
```
Then $`XZ=\omega^{-1}ZX`$ and $`XZX^{-1}Z^{-1}=\omega^{-1}I`$. The Fourier matrix with entries $`\omega^{jk}`$ conjugates $`X`$ to $`Z`$ and $`Z`$ to $`X^{-1}`$. On $`(\mathbb C^3)^{\otimes3}`$, placing $`X,Z`$ separately in each factor gives three commuting lanes with the same scalar commutator $`\omega^{-1}I_{27}`$ \[[66](#ref-PreprojectionCentralQutrit2026)\].

The representation qualification matters. These are independent lane actions with their scalar centers identified, a central-product construction. They are not the diagonal tensor action of one qutrit group. For that diagonal action the two operators $`X^{\otimes3},Z^{\otimes3}`$ commute, since their commutator is $`\omega^{-3}I_{27}=I_{27}`$. Thus even the same tensor dimension does not specify the central character. The witness does not identify this carrier with CLN, the physical finite 27-dimensional carrier, or an exceptional Jordan algebra. Nor does an order-three scalar action alone construct the shared differential line with its continuum connection and holonomy.

<a id="sec:single-charge-factorization"></a>

## Nilpotence links reversible transport and damping

Let $`d`$ act on a finite-dimensional complex Hilbert space, with $`d^2=0`$. For a unit phase $`\zeta`$, define
``` math
B_\zeta=\zeta d+\bar\zeta d^\dagger,\qquad
 \Delta=dd^\dagger+d^\dagger d.
```
The square expansion gives $`B_\zeta^\dagger=B_\zeta`$, $`B_\zeta^2=\Delta\geq0`$, and $`\ker\Delta=\ker d\cap\ker d^\dagger`$. Let $`P_h`$ project onto this harmonic space. If $`Z_h`$ is skew-adjoint and commutes with $`d`$ and $`d^\dagger`$, then for $`\gamma\geq0`$ the generator
``` math
\mathcal L=-iB_\zeta-\gamma\Delta+Z_hP_h
```
has mutually commuting summands. Consequently
``` math
e^{s\mathcal L}=e^{sZ_hP_h}e^{-isB_\zeta}e^{-\gamma s\Delta},
 \qquad
 \frac{d}{ds}\left\lVert \psi \right\rVert^2=-2\gamma\langle\psi,\Delta\psi\rangle.
```
This is the single-charge factorization result \[[74](#ref-PreprojectionSingleCharge2026)\]. It derives compatibility between the reversible operator and damping from $`d`$, while leaving $`d`$, its metric, $`\zeta`$, $`\gamma`$, and $`Z_h`$ as supplied data. The parameter $`s`$ is not automatically physical time. Continuum extensions need domains and strong commutation, not just formal commutator identities.

For a small example take $`d=E_{12}`$ on $`\mathbb C^3`$. Then $`\Delta=\operatorname{diag}(1,1,0)`$. The first two modes decay for $`\gamma>0`$; on the third mode both $`B_\zeta`$ and $`\Delta`$ vanish. Persistent harmonic phase motion must therefore be supplied by $`Z_hP_h`$, not by the Hodge operator. This is compatible with the earlier strict-gradient circulation obstruction: the undamped motion belongs to the extra skew generator, not to gradient repair.

Changing $`\zeta`$ changes the unsquared operator in a fixed frame, but that is not by itself an observable distinction. When $`d`$ raises an integer grading $`N`$ by one,
``` math
U_\theta=e^{i\theta N},\qquad
 B_{e^{i\theta}}=U_\theta B_1U_\theta^\dagger.
```
If states and observables are transported as well, these are unitarily equivalent descriptions. A physical relative phase requires fixed comparison data. Squaring alone selects neither that data nor an arrow of time.

<a id="sec:history-storage"></a>

## How much of a repair history remains in a deformation?

Consider a finite self-adjoint charge $`D`$ and no additional harmonic rotation. In repair time let
``` math
v'=(-i\nu D-\beta D^2)v,\qquad
 f=\sqrt{2\beta}\,Dv,\qquad \nu\in\mathbb R,\quad \beta>0 .
```
Then $`d\|v\|^2/dt=-\|f\|^2`$ and the projection on $`\ker D`$ is stationary. The norm identity does not locate the emitted amplitude: replacing $`f`$ by an isometric image leaves it unchanged. Suppose a particular output $`j`$ represents $`f`$ with $`\|j\|_M^2=j^*Mj=\|f\|^2`$ for a fixed positive definite $`M`$. Does the present state of a relaxing geometry record all this loss?

#### Minimum cost of a past.

Test the linear law $`a'=-La+j`$ with $`L=L^*>0`$. Take all square-integrable input histories from the remote past, with no free homogeneous term. Define
``` math
X=\int_0^\infty e^{-Ls} M^{-1}e^{-Ls}\,ds,\qquad A=X^{-1}.
```
The least integrated input cost giving endpoint $`a`$ is $`\mathcal S(a)=a^*Aa`$. In particular this is a cost of the cheapest history reaching $`a`$, not the cost incurred by every such history.

Indeed the endpoint map is $`Rj=\int_0^\infty e^{-Ls}j(-s)\,ds`$. With the input metric $`M`$ its adjoint is $`(R^*b)(-s)=M^{-1}e^{-Ls}b`$. Thus $`RR^*=X>0`$. The input $`R^*Aa`$ reaches $`a`$, is orthogonal to $`\ker R`$ and has cost $`a^*Aa`$. Every other input differs by an element of $`\ker R`$, which proves both minimality and uniqueness. Restricting the preparation to a shorter time or to a prescribed set of sources can raise the minimum.

#### The remainder.

Differentiate the integrand to obtain $`LX+XL=M^{-1}`$. Multiplying on both sides by $`A`$ gives $`AL+LA=AM^{-1}A`$. Hence
``` math
\frac{d}{dt}\mathcal S(a)=
 \|j\|_M^2-\|j-M^{-1}Aa\|_M^2 .
```
Writing $`\mathcal E(t)=\|v(t)\|^2+\mathcal S(a(t))`$ yields
``` math
\mathcal E(t)+\int_0^t\|j(s)-M^{-1}Aa(s)\|_M^2\,ds=\mathcal E(0).
```
Adding the entire input cost again to the stored term would count part of the loss twice. From $`a(0)=0`$ and continuous $`j`$ the storage is of order $`t^2`$, even when the loss starts at order $`t`$.

Keeping the endpoint *and* the coherent remainder $`r=j-M^{-1}Aa`$ determines the past on a finite interval: solve $`a'=XLAa+r`$ backwards from the endpoint and then recover $`j`$. The integral of the squared norm of $`r`$ does not give its amplitudes. For a finite write followed by free relaxation, $`a`$ tends to zero. No continuous reading of that endpoint alone can represent a permanent nonzero deposit relative to the zero initial state.

For example, if $`L=3P_3+6P_6`$ on two orthogonal bands, then $`P_rXP_s=P_r M^{-1}P_s/(r+s)`$. Whenever the input metric mixes the bands, so do $`X`$ and its inverse. A separate penalty for each band cannot implement this minimum. The finite application in *The Q79 Construction*, manuscript 8, tests precisely such an input. The calculation does not derive this forcing from a field variation, nor identify $`\mathcal E`$ with conserved spacetime energy.

<a id="sec:curved-phase-boundary"></a>

## Curved squares can see phase without identifying it

For an arbitrary finite operator $`d`$, put $`\Delta_0=dd^\dagger+d^\dagger d`$. The same expansion gives
``` math
B_\zeta^2=\Delta_0+\zeta^2d^2+
                  \bar\zeta^2(d^\dagger)^2.
```
The family is independent of *every* unit phase exactly when $`d^2=0`$. Its two nonconstant Fourier coefficients are $`d^2`$ and $`(d^\dagger)^2`$; both must vanish for constancy. But the sign pair $`\zeta,-\zeta`$ always gives the same square \[[37](#ref-PreprojectionCurvedCharge2026)\].

There can be further ambiguities. For
``` math
d=\begin{pmatrix}0&1\\2&0\end{pmatrix},\qquad
 d^2=2I,\qquad \Delta_0=5I,
```
one obtains $`B_{e^{i\theta}}^2=(5+4\cos2\theta)I`$. The squares at $`\theta=0`$ and $`\pi/2`$ are $`9I`$ and $`I`$, but $`\theta`$ and $`-\theta`$ give the same square and need not differ by a sign phase. Phase dependence is therefore not unique recovery even modulo sign.

For the graded Maurer–Cartan source the related identity is
``` math
d_a=d+[a,-],\qquad d_a^2=[F(a),-],\qquad F(a)=da+a^2,
```
with graded brackets \[[13](#ref-DotsenkoShadrinVallette2022)\]. Here the operator curvature is the *action* of $`F`$, not necessarily the element $`F`$ itself. Central curvature can be nonzero while its adjoint action vanishes. Ordinary cohomology is unavailable when $`d_a^2\ne0`$, but nonzero curvature does not forbid it in a representation where that curvature acts trivially. The curved-square correction is also not automatically the residual-Hessian correction of [2.1](#thm:residual-hessian); relating them requires their common source, pairing and admissible variations.

<a id="sec:jordan-lie-center"></a>

## Jordan and Lie readouts lose different information

In a finite unital matrix star algebra with positive cyclic trace $`\tau`$, take $`F=F^\dagger`$ and define
``` math
C_F(X)=FX+XF,\qquad A_F(X)=FX-XF.
```
Together they reconstruct $`FX=(C_FX+A_FX)/2`$ and $`XF=(C_FX-A_FX)/2`$. The Jordan map $`C_F`$ is self-adjoint on the real Hermitian slice. The commutator is a derivation; $`-iA_F`$, not $`A_F`$ itself, maps Hermitian observables to Hermitian observables and generates their unitary conjugation \[[33](#ref-PreprojectionJordanLie2026)\].

For a residual whose second derivative is $`XY+YX`$, the trace identity
``` math
\tau\bigl(F(XY+YX)\bigr)=\tau\bigl((FX+XF)Y\bigr)
```
identifies the ambient residual-Hessian correction with $`C_F`$ on this real slice. For instance $`F=\operatorname{diag}(2,1)`$ and $`X=E_{12}+E_{21}`$ give $`C_FX=3X`$, $`A_FX=E_{12}-E_{21}`$ and a Jordan quadratic pairing of six. This finite trace model does not automatically supply the graded signs, positive real slice or cyclic pairing of a physical q79 theory. A gauge row, a curved admissible stratum or additional physical residuals can also change its Hessian.

The information loss is exact in $`\mathcal A=\bigoplus_{\alpha=1}^r M_{n_\alpha}(\mathbb C)`$. Write
``` math
F=F_0+z,\qquad z=\bigoplus_\alpha\lambda_\alpha I_{n_\alpha},
 \qquad\lambda_\alpha=\frac{\operatorname{Tr}F_\alpha}{n_\alpha},
```
where each block of $`F_0`$ is traceless. The split is orthogonal for a positive weighted block trace. Knowing $`[F,X]`$ for *all* $`X\in\mathcal A`$ determines $`F`$ only modulo this center, whereas $`F=\frac12 C_F(1)`$ recovers it from the complete Jordan map \[[30](#ref-PreprojectionCentralCurvature2026)\].

This last qualification is essential. A Hessian known only on an admissible tangent space may not include the unit or determine $`C_F(1)`$; restricted commutator observations can likewise leave more ambiguity than the center. Complete ambient readouts cannot be assumed from a few projected rows.

An exact group action permuting isomorphic blocks leaves one invariant real central coordinate per block orbit. For $`M_2\oplus M_2`$, the two center coordinates reduce to one under an imposed block exchange. That counts the remaining *central ambiguity*, not all source parameters. The algebra, symmetry, trace, admissible variations and traceless data remain inputs until selected. A one-dimensional center of $`M_{27}`$ is not a theorem that the physical 27-carrier model has one free constant, or that the unresolved scalar rows are central curvature.

<a id="sec:admissible-radial-circle"></a>

## Admissible geometry comes before physical stability

For an odd self-adjoint finite charge $`Q`$, consider the specific homogeneous cost
``` math
F=Q^2,\qquad E(Q)=\tfrac12\left\lVert Q^2 \right\rVert^2,
 \qquad L_Q(a)=Qa+aQ.
```
With a fixed positive trace pairing, $`dE_Q(a)=\langle F,L_Q(a)\rangle`$. If the admissible tangent space $`V`$ contains the radial direction $`Q`$, stationarity would require
``` math
0=dE_Q(Q)=2\left\lVert F \right\rVert^2,
```
so nonzero curvature cannot be stationary in that radial direction \[[25](#ref-PreprojectionAdmissibleTangent2026)\]. This is a no-go for this homogeneous cost and variation space, not for every nonlinear defect. Fixing a differential’s principal symbol, a normalization stratum or boundary data may remove the radial variation, but that restriction is source data and must be justified.

On a smooth admissible submanifold $`S`$, tangent restriction of the ambient Hessian alone is insufficient. With $`\mathrm{II}`$ its normal second fundamental form,
``` math
\mathop{\mathrm{Hess}}_S(E|_S)(a,b)=\mathop{\mathrm{Hess}}_{\rm amb}E(a,b)
            +\langle\mathop{\mathrm{grad}}_{\rm amb}E,\mathrm{II}(a,b)\rangle.
```
This is the same covariant chain rule as [2.1](#thm:residual-hessian), now applied to the constrained source geometry. The extra term may remain nonzero at a critical point of $`E|_S`$, because that point need not be ambient-critical.

The finite circle witness takes $`J=\left(\begin{smallmatrix}0&1\\-1&0
\end{smallmatrix}\right)`$ and
``` math
Q_0=\begin{pmatrix}0&I_2\\I_2&0\end{pmatrix},\qquad
 Q_1=\begin{pmatrix}0&J\\-J&0\end{pmatrix}.
```
Both are self-adjoint and odd for grading $`\operatorname{diag}(I_2,-I_2)`$; $`Q_0^2=Q_1^2=I_4`$ and $`Q_0Q_1+Q_1Q_0=0`$. Thus $`Q_\theta=\cos\theta Q_0+\sin\theta Q_1`$ has constant square $`I_4`$ and cost two under the ordinary trace. At zero, the ambient Hessian along $`Q_1`$ is eight, while the normal-acceleration term is minus eight. The intrinsic circle Hessian is zero.

The circle therefore carries a protected first-order coordinate, not a damped mode proved by its positive ambient entry. This also does not select its traversal speed, identify it with the physical shared line, or turn its parameter into Lorentzian time. The useful synthesis is a source with an operator, metric, admissible variation geometry and shared representation, from which compatible readouts can follow. None of those source data can be reconstructed merely by renaming their projections.

<a id="sec:hodge"></a>

# Hodge, Green, and kernel shadows

## The total-space Hodge package

Choose a smooth Hermitian metric on $`E^\bullet`$, a Hermitian metric on the compact boundaryless base $`J`$, and the associated density. Define <a id="eq:super-hodge"></a>
``` math
\begin{equation}
B_E=\overline{\mathbb E}+\overline{\mathbb E}^{\dagger},
\qquad
\Delta_E=B_E^2.

\end{equation}
```
Its principal symbol is the Dolbeault symbol. Standard elliptic theory then gives a self-adjoint closure with compact resolvent \[[1](#ref-BerlineGetzlerVergne2004)\].

<div id="thm:hodge-kernel" class="theorem">

**Theorem 10** (Hodge and kernel package). *Under the preceding compactness, ellipticity, metric, and domain hypotheses, there exist:*

1.  *a finite-dimensional harmonic space $`\ker\Delta_E`$ and orthogonal projector $`P_0`$;*

2.  *a smoothing heat semigroup $`e^{-s\Delta_E}`$ for $`s>0`$;*

3.  *a reduced Green operator <a id="eq:green-heat"></a>
    ``` math
    \begin{equation}
    G_E=(\Delta_E|_{\ker\Delta_E^{\perp}})^{-1}(I-P_0)
    =\int_0^\infty\bigl(e^{-s\Delta_E}-P_0\bigr)\,\mathrm{d}s;

    \end{equation}
    ```*

4.  *finite-rank spectral projectors $`\chi_I(\Delta_E)`$ for bounded spectral intervals $`I`$; and*

5.  *local Schwartz kernels for the smoothing functional calculus.*

*Every item is determined by the same selected $`\Delta_E`$.*

</div>

<div class="proof">

*Proof.* Write $`b_j`$ for the orthonormal eigenbasis supplied by the compact self-adjoint resolvent, with $`\Delta_E b_j=\lambda_j b_j`$. On $`0\leq\lambda_j\leq R`$, the vectors $`(1+\lambda_j)b_j`$ are bounded. Their resolvent images $`b_j`$ have mutual distance $`\sqrt 2`$, so compactness makes this band finite. This proves both finite-rank assertions. The minimum of the set consisting of $`1`$ and the eigenvalues in $`(0,1]`$ is a positive lower bound $`\gamma`$ on the nonzero spectrum, even if the positive band is empty.

A bounded multiplier acts on the square-summable coefficients with norm at most its supremum. The heat multipliers multiply under addition of times and converge strongly to the identity at zero by dominated convergence. Removing the zero modes gives
``` math
\|e^{-s\Delta_E}-P_0\|\leq e^{-\gamma s},\qquad
 \|\Delta_E^n e^{-s\Delta_E}\|\leq n!\,s^{-n}\quad(s>0).
```
The second estimate follows from the exponential series. It gives norm continuity away from zero by the first derivative bound. Thus the reduced heat integral converges in operator norm. On each positive mode it gives $`1/\lambda_j`$ and on the kernel it gives zero. Multiplication by $`\lambda_j`$ verifies the reduced inverse.

To see where smoothness enters, split heat at time $`s/2`$. Elliptic estimates and Sobolev embedding turn the power bounds into bounded smooth evaluation families in each chart. For a factorization $`A M B^\dagger`$ with bounded middle factor and such smoothing outer maps, write $`a_x z=(Az)(x)`$ and $`b_y z=(Bz)(y)`$. Then
``` math
K(x,y)=a_x M b_y^\dagger .
```
Indeed, pairing the output with a fibre vector and moving the adjoints to the other side gives the integral pairing against this kernel. Smoothness follows from smooth operator composition. For the two equal half-heat factors and $`M=I`$ the diagonal is positive semidefinite. For a rapidly decreasing spectral multiplier one may use sufficiently high inverse powers of $`1+\Delta_E`$ on both sides for each prescribed derivative order, leaving a bounded middle multiplier. ◻

</div>

The word “shadow” is literal but not mystical. The spectral resolution is the wave-like normal-mode description. The local kernel
``` math
K_s(x,y)=\langle x|e^{-s\Delta_E}|y\rangle
```
is the localized propagation-of-repair description. They are two representations of one operator. Neither representation, by itself, makes the semigroup a physical quantum evolution.

## The wave–particle operator obtains a source candidate

The conditional wave–particle paper begins with a supplied positive operator $`A`$ and forms
``` math
B_{\mathrm{adm}}
=P\chi(A)e^{-\tau_{\mathrm{adm}}A}\chi(A)P
\cite{MTTWaveParticle2026}.
```
At the present structural tier, <a href="#thm:mc-repair,thm:hodge-kernel" data-reference-type="ref+label" data-reference="thm:mc-repair,thm:hodge-kernel">[thm:mc-repair,thm:hodge-kernel]</a> provide the exact candidate <a id="eq:wave-source-candidate"></a>
``` math
\begin{equation}
A=\Delta_1=D\Phi_{\mathrm{MC}}(0)^{\dagger}D\Phi_{\mathrm{MC}}(0)

\end{equation}
```
on the cohesive benchmark. This closes the formerly missing mathematical arrow from nonlinear repair to the positive filtered operator on that benchmark.

It does not close the physical common-source theorem of the wave–particle paper. That stronger theorem must show that the state, Hamiltonian or generator, effects, instrument, damping channel, and selected MTT source all belong to one physical construction. Equation [(6.3)](#eq:wave-source-candidate) supplies the positive repair operator, not the rest of quantum mechanics.

## A stratified warning

The existence of a regular total-space operator does not imply a uniform family of fiberwise inverses. The following exact example is the useful model.

<div id="prop:stratified-green" class="proposition">

**Proposition 11** (Regular complex, divergent fiberwise Green operator). *Let
``` math
d_r=\begin{bmatrix}
\operatorname{diag}(1,0,0)&rI_3
\end{bmatrix}:\mathbb{C}^6\longrightarrow\mathbb{C}^3
```
and let
``` math
B_r=\begin{bmatrix}0&d_r^{\dagger}\\d_r&0\end{bmatrix},
\qquad
\Delta_r=B_r^2.
```
The entries of $`B_r`$ and $`\Delta_r`$ are polynomial in $`r`$ and remain finite at $`r=0`$. For $`r\neq0`$,
``` math
\mathop{\mathrm{spec}}(\Delta_r)=
\{0^{(3)},(1+r^2)^{(2)},(r^2)^{(4)}\}.
```
At $`r=0`$,
``` math
\mathop{\mathrm{spec}}(\Delta_0)=\{0^{(7)},1^{(2)}\}.
```
Hence the smallest positive fiberwise eigenvalue is $`r^2`$ and the reduced fiberwise Green norm grows as $`r^{-2}`$.*

</div>

<div class="proof">

*Proof.* The three rows of $`d_r`$ are orthogonal with squared norms $`1+r^2,r^2,r^2`$. These are the nonzero eigenvalues of both $`d_rd_r^{\dagger}`$ and $`d_r^{\dagger}d_r`$, with each nonzero singular value appearing in both blocks of $`\Delta_r`$. The stated multiplicities and inverse norm follow directly. ◻

</div>

At $`r=2`$, the spectrum is $`\{0^{(3)},4^{(4)},5^{(2)}\}`$; at $`r=0`$, the kernel jumps from dimension three to seven. The full complex is regular while the open-stratum contraction using $`1/r`$ is not. This is why the cohesive object cannot be replaced globally by its rank-three open-stratum cohomology.

<a id="sec:descent-projection"></a>

# Descent, holonomy, and compatible projection

## Nonlinear Cech descent

Let $`\{\mathcal{M}_i\}`$ be local Riemannian configuration charts with local defect spaces $`\mathcal{E}_i`$. Suppose the overlap maps
``` math
U_{ij}:\mathcal{M}_i\to\mathcal{M}_j,
\qquad
V_{ij}:\mathcal{E}_i\to\mathcal{E}_j
```
are respectively Riemannian isometries and unitary maps, and <a id="eq:defect-descent"></a>
``` math
\begin{equation}
\Phi_j\circ U_{ij}=V_{ij}\circ\Phi_i.

\end{equation}
```

<div id="thm:repair-descent" class="theorem">

**Theorem 12** (Nonlinear repair descent). *The local costs $`\mathcal{C}_i=\frac12\left\lVert \Phi_i \right\rVert^2`$, negative-gradient fields $`X_i=-\mathop{\mathrm{grad}}\mathcal{C}_i`$, and their local flows $`R_i(s)`$ obey
``` math
\begin{align}
\mathcal{C}_j\circ U_{ij}&=\mathcal{C}_i,\\
TU_{ij}X_i&=X_j\circ U_{ij},\\
U_{ij}\circ R_i(s)&=R_j(s)\circ U_{ij}.
\end{align}
```
Therefore the nonlinear Cech equalizer
``` math
\Gamma(\mathcal{M})=
\{(x_i):x_j=U_{ij}x_i\text{ on every overlap}\}
```
is preserved. Compatible fixed points, basins, and existing asymptotic limits descend. A single-valued global basin label must lie in
``` math
\bigcap_{\gamma}\operatorname{Fix}(\operatorname{Hol}_{\gamma})
```
for the induced label local system.*

</div>

<div class="proof">

*Proof.* Equation [(7.1)](#eq:defect-descent) and unitarity give equality of the local costs. Differentiating that equality and using that $`U_{ij}`$ is an isometry intertwines the gradient fields. Uniqueness for the local initial-value problem then intertwines the flows. Passing to an existing limit commutes with the continuous overlap maps. Transport around a cycle gives the holonomy-fixed condition on a global label. ◻

</div>

This theorem does not select one basin. It says exactly when local repair is one global process. Unique actualization requires an additional theorem that one allowed global basin is selected, or an explicit probability law when several remain. Measurement need not be a privileged primitive here; it is one physical process capable of changing the local defect map and its basins.

## Tangent and spectral projection

For a finite connected cover with unitary local-system transitions, the linear equalizer is concretely
``` math
\Gamma(\mathcal H)=\ker d_0,\qquad
(d_0\psi)_{ij}=\psi_j-U_{ij}\psi_i.
```
Transport along a spanning tree determines all components from one root vector; the remaining edges impose the cycle-holonomy fixed equations. Thus the global space is the intersection of those fixed spaces, not a tensor product over overlapping charts. Projectors descend only when $`U_{ij}P_i=P_jU_{ij}`$. These are the finite linear conclusions of the local Cech–Hilbert record cited in the evidence section.

Differentiate [(7.1)](#eq:defect-descent) at a compatible zero-defect fixed point. The Jacobians and Hessians intertwine, so the tangent heat semigroup preserves the linear Cech equalizer. The Hilbert-space description is thus the linearization of nonlinear descent, not its replacement.

<div id="thm:projection-calculus" class="theorem">

**Theorem 13** (Compatible projection of the repair calculus). *Let $`H\geq0`$ be a self-adjoint repair Hessian on a Hilbert space and let $`P`$ be an orthogonal projector reducing $`H`$. Put $`H_P=H|_{\mathrm{Ran}P}`$. Then, on their declared domains, <a id="eq:functional-intertwining"></a>
``` math
\begin{equation}
Pe^{-sH}=e^{-sH_P}P,
\qquad
P\chi_I(H)=\chi_I(H_P)P,
\qquad
PG=G_PP,

\end{equation}
```
where the Green identity is taken on the corresponding harmonic complements. A unitary equivalence $`T`$ of configuration spaces and a unitary equivalence $`U`$ of residual spaces, satisfying $`\Phi'(Ta)=U\Phi(a)`$, transport the nonlinear cost jet and the tangent functional calculus at compatible zero-defect backgrounds.*

*For an isometric embedding rather than an onto equivalence, the cost jet is transported only as a pullback. Full tangent transport additionally requires, on the common operator domains,
``` math
J'T=UJ,\qquad J'^\dagger U=TJ^\dagger.
```
These identities make the embedded tangent range reducing for the self-adjoint Hessian. Without the second identity only $`T^\dagger H'T=H`$ is implied, not $`H'T=TH`$.*

</div>

<div class="proof">

*Proof.* Write $`T`$ temporarily for the reducing map and $`H'`$ for the target operator. Domain preservation and $`H'T=TH`$ give $`T(I+H)^{-1}=(I+H')^{-1}T`$ by applying $`I+H'`$. Set $`g(\lambda)=(1+\lambda)^{-1}`$. For fixed input and test vectors, the two mixed spectral measures therefore have equal integrals of every polynomial in $`g`$. Push them to $`[0,1]`$. Polynomial density gives equality there, and the continuous inverse on $`(0,1]`$ recovers the original measures. This proves the heat and Borel projector identities even with continuous spectrum. For the reduced inverse, $`Hy=x`$ with $`P_0y=0`$ implies $`H'Ty=Tx`$ and $`P'_0Ty=0`$. Two such solutions differ by a harmonic vector orthogonal to the kernel, hence agree. This argument asserts no bounded inverse at a continuous spectral edge.

Returning to the configuration and residual maps, the residual identity gives the pullback equality $`\mathcal{C}'(Ta)=\mathcal{C}(a)`$ and hence equality of all pulled-back cost derivatives. At a zero-defect background the two displayed derivative identities give $`H'T=J'^\dagger J'T=J'^\dagger UJ=TJ^\dagger J=TH`$. For onto unitary maps the adjoint identity follows from the chain identity. For an embedding it is an extra hypothesis. The common-domain self-adjoint intertwining then gives the claimed functional calculus. ◻

</div>

For example, let $`\Phi(x)=x`$, $`\Phi'(x,y)=x+y`$, $`Tx=(x,0)`$, and $`U=1`$. The residual and cost pull back exactly, but
``` math
H=1,\qquad H'=\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
H'Tx=(x,x)\ne(x,0)=THx .
```
The transverse response prevents reduction. This explains why a dimension match, an isometric compression or a compatible cost restricted to a subspace cannot replace a full operator intertwiner.

#### Retained projectors are not the whole ambient projector.

There is a second, independent completeness requirement in the older continuum-to-finite cutset record \[[62](#ref-Q79IntertwinerCutset2026)\]. Even exact reducing intertwining gives $`\Pi'T=T\Pi`$, not necessarily $`\Pi'=T\Pi T^\dagger`$. For a concrete counterexample, take
``` math
H=\operatorname{diag}(0,1),\qquad
H'=\operatorname{diag}(0,1,0),\qquad T(x,y)=(x,y,0).
```
The intertwining residual is zero, both positive spectral gaps are one, and the range of $`T`$ is reducing. Nevertheless,
``` math
\Pi'-T\Pi T^\dagger=\operatorname{diag}(0,0,1),\qquad
\left\lVert \Pi'-T\Pi T^\dagger \right\rVert=1.
```
Thus the packet’s unrestricted whole-projector estimate $`\left\lVert \Pi'-T\Pi T^\dagger \right\rVert\leq2\epsilon_H/g`$, based only on $`\epsilon_H=\left\lVert H'T-TH \right\rVert`$ and a gap $`g`$, is false. It must not be used to promote the ambient kernel. In the exact reducing case the precise identity is
``` math
\Pi'=T\Pi T^\dagger+\Pi'_\perp,
```
where $`\Pi'_\perp`$ projects onto the zero modes in $`(\mathrm{Ran}T)^\perp`$. Equality of the whole projectors requires $`\Pi'_\perp=0`$; the retained intertwining identity needs no such assumption.

For approximate comparisons, the spectral object must also be fixed correctly. A small positive perturbation of a zero eigenvalue changes its literal kernel, although an isolated spectral cluster can persist. On a common Hilbert space let $`A,B`$ be self-adjoint, let $`A-B`$ extend to a bounded operator on their common operator domain, and let a common rectifiable resolvent contour $`\Gamma`$ isolate the two clusters being compared. Writing $`M_A=\sup_{z\in\Gamma}\left\lVert (z-A)^{-1} \right\rVert`$, and similarly $`M_B`$, the resolvent identity and contour integral give
``` math
\left\lVert \Pi_A-\Pi_B \right\rVert
 \leq \frac{\operatorname{length}(\Gamma)}{2\pi}
 M_A M_B\left\lVert A-B \right\rVert.
```
Indeed, subtract the two Riesz integrals and insert $`(z-A)^{-1}-(z-B)^{-1}=(z-A)^{-1}(A-B)(z-B)^{-1}`$. This is a cluster-comparison estimate, not a bound derived from an embedding residual alone. Identifying either cluster with the full physical harmonic sector requires a separate completeness certificate.

For a non-isometric Fourier–Mukai or BHT transform, derived equivalence alone is insufficient. It may preserve Ext groups, Yoneda products, and the formal Maurer–Cartan deformation problem after dg enhancement \[[20](#ref-LuntsOrlov2009),[98](#ref-Wei2015),[6](#ref-BrinzanescuHalanayTrautmann2010)\]. It does not automatically preserve the Hermitian metric, adjoint, Hodge spectrum, or numerical kernel. Those require a transported metric theorem or a quantified comparison defect.

The transported-metric result makes the latter task concrete. For a bounded invertible chain/product map $`T`$, with domains also carried by $`T`$, set
``` math
g_{\rm tr}=(T^{-1})^\dagger g\,T^{-1}.
```
Then $`T`$ is unitary for this transported metric. If a separately selected physical metric is $`g_{\rm phys}(x,y)=g_{\rm tr}(x,Ey)`$, its positive distortion $`E`$ changes the degree-$`k`$ adjoint by
``` math
D_k^{\dagger_{\rm phys}}
 =E_k^{-1}D_k^{\dagger_{\rm tr}}E_{k+1},\qquad
C_k=E_{k+1}D_k-D_kE_k .
```
Thus $`C_k=0`$ is the metric-chain compatibility test. The exact witness in the transported-metric record has transported Hodge matrix $`I_2`$ but physical matrix $`\operatorname{diag}(4,1/9)`$. Polar normalization does not automatically repair the product: if $`T=US`$, its positive factor must itself respect the differential and product for $`U`$ to be a dg-algebra map. These are explicit comparison tests, not a construction of the physical BHT operator or its HYM metric.

<a id="sec:compression-transfer"></a>

# What survives a projection: compression, elimination and transfer

A retained space can inherit an operator without inheriting its entire algebra. Agreement of quadratic forms, products, Green operators and interaction vertices are different requirements. The following comparison integrates the finite compression and transfer results without identifying their carriers with a physical mass matrix. The general transfer machinery is standard homological algebra \[[22](#ref-MarklTransfer2004),[24](#ref-Merkulov1998)\]; the source-specific content is the exact finite realization and its constraints.

<a id="sec:q79-coh-test"></a>

## What three pulses require of a repair map

A projector can reduce the linear Hodge operator and still discard a direction sourced at the next order. The following finite test uses the paired shift and clock links in the Q79 Fourier chart. It concerns the signed link potential, not the three-column Yukawa quartic of *Closure Geometry*. It asks what a proposed positive addition to the repair functional must do.

Start at the common diagonal $`b\mathbf 1`$, $`b>0`$. Perturb the clock by $`v`$ times each of $`(1,0,-1),(-1,1,0),(0,-1,1)`$, leaving the shift fixed. For a normal variation $`g\in\mathbb R^3`$ of the forward shift use its paired cyclic translate on the reverse link and subtract $`r\mathbf 1`$ from the clock, $`r=\sum g_i/3`$. In the diagonal product metric the squared norm is $`G(g)=\sum g_i^2/3+r^2`$. The combined variation is orthogonal to the common mean and to the traceless clock pulses.

In the normalization of the paired-link calculation, the mixed squared gaps at pulse $`i`$ have weights $`v^2(4,1,1)`$, with the four at $`i`$ after cyclic indexing. The opposite-shift square has zero derivative there. The coefficient of $`v^2`$ in the normal derivative is therefore
``` math
S_i(g)=\frac b3\left(4g_i+\sum_{j\ne i}g_j\right)=b(g_i+r),
 \qquad
 \sum_i S_i(g)^2=3b^2 G(g)+6b^2r^2 .
```
Thus three pulses in a plane can detect three normal directions: the test is quadratic in the pulse, not linear.

Now add $`\|R\|^2/2`$ in an orthonormal residual frame at a common zero. Write $`R_i(v)=v j_i+v^2 k_i+O(v^3)`$ along the pulses and $`D_gR_i(v)=Ng+O(v)`$. Preservation of each pulse Hessian with no other compensating term gives $`\|j_i\|^2=0`$. Cancellation at the next order requires
``` math
\langle k_i,Ng\rangle=-S_i(g)\qquad(i=1,2,3).
```
If $`Ng=0`$, the displayed sum of squares forces $`g=0`$. The differential must therefore have rank at least three on this normal space. Responses proportional to one common pattern fail even if several equations carry that pattern. Passing the rank test would not fix the three pairings, much less select a physical kinetic term. The assumptions on the positive square and the unchanged Hessians are essential; the argument does not constrain every signed interaction.

<a id="sec:compression-leakage"></a>

## Leakage measures the failure of an algebra to descend

Let $`P`$ be an orthogonal projector, $`Q=I-P`$, and write $`\Phi_P(S)=PSP|_{P\mathcal H}`$. For bounded operators,
``` math
\Phi_P(S)\Phi_P(T)-\Phi_P(ST)=-PSQTP.
```
Insert $`I=P+Q`$ between $`S`$ and $`T`$ to prove the identity. The missing term is an excursion out of the retained space and back. Compression is multiplicative on a chosen algebra only when its excursions vanish, for example when the space reduces that algebra.

For commuting self-adjoint $`A,B`$, put $`L_A=QAP`$ and $`L_B=QBP`$. Then
``` math
[\Phi_P(A),\Phi_P(B)]=L_B^\dagger L_A-L_A^\dagger L_B,
 \qquad \left\lVert [\Phi_P(A),\Phi_P(B)] \right\rVert\leq2\left\lVert L_A \right\rVert\left\lVert L_B \right\rVert.
```
The exact three-dimensional witness takes $`Q=\frac13\mathbf1\mathbf1^{\mathsf T}`$, $`A=\operatorname{diag}(1,0,0)`$, $`B=\operatorname{diag}(0,1,0)`$. Its compressed commutator, embedded in the ambient space, is
``` math
\frac19\begin{pmatrix}0&-1&1\\1&0&-1\\-1&1&0\end{pmatrix}.
```
Commuting observables can therefore acquire a noncommutative compression. This does not prove that every projection does so, or derive canonical commutation relations, a Born state or Planck’s constant \[[34](#ref-CBFCompression2026)\].

The gauge-descent example supplies a concrete origin for this projector. On $`\mathbb R^3`$, set $`H_0=2P+5Q`$ and $`F(u)=H_0u+(u^{\mathsf T}u)u`$, with repair equation $`\dot u=-F(u)`$. The inner product with $`u`$ shows that $`F(u)=0`$ only at zero. The tangent operator is $`H_0`$; its isolated eigenvalue-two space selects $`P`$. Signed permutations preserve the construction. Their conjugation action on the retained full matrix algebra has kernel $`\{\pm I\}`$, leaving a faithful quotient of order six. In general one must use the stabilizer of the chosen fixed point and an isolated spectral subspace. This is a descent mechanism, not selection of the Standard Model gauge group \[[68](#ref-CBFGaugeDescent2026)\].

<a id="sec:excursion-comparison"></a>

## The internal operator cannot be omitted

For $`R=QRQ`$, write
``` math
E_R(S,T)=PSRTP,\qquad E_R(S,T)-E_Q(S,T)=PS(R-Q)TP.
```
Raw compression uses $`R=Q`$. Feshbach elimination uses the inverse of $`Q(H-z)Q`$ on $`Q\mathcal H`$, when it exists, and gives
``` math
P(H-z)P-PHQ\,[Q(H-z)Q]^{-1}QHP.
```
For $`P`$ the first two coordinates of
``` math
H=\begin{pmatrix}1&0&1/2&0\\0&2&0&0\\1/2&0&3&0\\0&0&0&4\end{pmatrix},
```
the raw $`PHQHP`$ is $`\operatorname{diag}(1/4,0)`$, whereas the inverse-weighted term at zero is $`\operatorname{diag}(1/12,0)`$. The effective operator is $`\operatorname{diag}(11/12,2)`$.

Homotopy transfer inserts a different object again: $`h=d^\dagger G`$, of degree minus one, rather than a degree-zero projector or resolvent. Its ternary operation has three inputs and two signed tree terms. An exterior differential algebra makes the distinction tangible: take $`da=db=0`$, $`dc=ab`$, an orthonormal monomial basis and harmonic complement spanned by $`ab,c`$. Here $`G=Q`$, but $`h(ab)=c`$; the source sign convention gives $`m_3(a,a,b)=ac`$. Equality of $`G`$ and $`Q`$ has not removed the differential or changed a ternary map into a binary compression defect. This Heisenberg differential-algebra example is an auxiliary witness, not the global q79 topology \[[32](#ref-CBFTransferComparison2026)\].

<a id="sec:joint-covariant-residual"></a>

## When does an instantaneous cancellation persist?

There is an exact way to distinguish a vanishing insertion from a vanishing return. In a fixed positive metric let $`F(t)`$ be a differentiable isometry, $`P=FF^*`$ and $`Q=I-P`$. For a Hermitian generator $`H`$ write
``` math
B=Q(HF-i\dot F),\qquad H_{\rm red}=F^*HF-iF^*\dot F .
```
This discussion is finite dimensional. An unbounded realization would also require a common invariant domain and propagators. Substitution of $`\psi=F\chi`$ into $`i\dot\psi=H\psi`$ gives the reduced equation and the untested equation $`B\chi=0`$. Thus the moving restriction is exact for every initial vector if and only if $`B=0`$ throughout the interval. A moving change of input frame $`F\mapsto FU`$ sends $`B`$ to $`BU`$. A moving ambient frame $`V`$ acts by
``` math
F\mapsto VF,\qquad H\mapsto VHV^*+i\dot V V^*,
 \qquad B\mapsto VB .
```
Keeping only $`QHF`$ would assign leakage even to a pure frame change. Conversely saturating an inserted charge matrix $`J`$, so that $`QJF=0`$, says nothing about $`B`$ for the generator between two insertions.

Choose a differentiable orthonormal complement $`N`$. In the resulting two frames the off-diagonal generator is $`D=N^*B`$. For a frozen complement with positive Hermitian inverse denominator $`yI+C`$, $`y>0,\ C\ge0`$, the correction in a Schur elimination uses
``` math
\frac{D^*D}{y+\|C\|}\ \le\ D^*(yI+C)^{-1}D
                         \ \le\ \frac{D^*D}{y}.
```
It vanishes as an operator exactly when $`B=0`$. This estimate is about a positive denominator, not a general Lorentzian inverse. It can fail to detect a response if only a vector in $`\ker D`$ is tested. For the actual time-dependent equation, substitution of the complementary solution instead leaves the initial complement amplitude and the causal term
``` math
-i\int_{t_0}^t D(t)^* U_N(t,s)D(s)\chi(s)\,ds ,
```
where $`U_N`$ uses $`N^*HN-iN^*\dot N`$. This term is part of the retained equation for $`i\dot\chi`$. It is neither the norm of the leakage nor a second copy of the charge matrix.

In the graded test of *The Q79 Construction in Modal Triplet Theory*, manuscript 10, covariant motion respecting the grade cannot cancel the total grade-changing block. That test concerns the literal restriction above. Solving an omitted equation can produce a nonlocal response instead. In particular zero additional sequential return in a minimal model retaining all ordinary states does not say that the ordinary propagator is zero. No heat semigroup has been identified with the unitary $`U_N`$ by this comparison.

<a id="sec:finite-weyl-completion"></a>

## Covariance completion changes the harmonic content

Start with $`A=M_3(\mathbb Q(\omega))`$, $`\omega^2+\omega+1=0`$, a qutrit Weyl pair $`ZX=\omega XZ`$, and commuting automorphisms $`\alpha=\operatorname{Ad}X`$, $`\beta=\operatorname{Ad}Z`$. The two-direction crossed exterior calculus has
``` math
K_W=A\oplus(A\theta_x\oplus A\theta_z)\oplus A\theta_x\theta_z,
 \qquad\dim K_W=(9,18,9).
```
Its relations are $`\theta_xa=\alpha(a)\theta_x`$, $`\theta_za=\beta(a)\theta_z`$, with anticommuting square-zero forms, and $`da=(\alpha(a)-a)\theta_x+(\beta(a)-a)\theta_z`$. The finite metric gives Weyl-mode Laplacian eigenvalues $`0,3,6`$, with multiplicities $`1,4,4`$ before tensoring by forms. Harmonic dimensions are $`(1,2,1)`$. Their scalar-coefficient representatives form an exterior subalgebra, so transfer to these harmonics has $`m_n=0`$ for $`n\geq3`$. A Hodge package alone does not manufacture nonzero interactions \[[72](#ref-CBFWeylHodge2026)\].

On harmonic degree one reflection acts as $`-I_2`$, and the quarter-turn as $`\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)`$. The associated determinant-twisted rank-six local-system construction has a rank-two Reynolds sector and four complementary strain directions. But the selected full-chain reflection and quarter-turn fail to preserve the old product. Cohomological compatibility is not full differential graded algebra (DGA) compatibility \[[65](#ref-CBFWeylMonodromy2026)\].

Closing the direction orbit under inversion and the quarter-turn gives $`+x,-x,+z,-z`$, hence a symmetric DGA $`A_{\rm sym}`$ with degree dimensions $`(9,36,54,36,9)`$, totaling 144. Squared norm $`1/2`$ per signed edge retains the eigenvalues $`0,3,6`$. The finite order-36 group $`(\mathbb Z_3\times\mathbb Z_3)\rtimes C_4`$ now acts by DGA automorphisms. The old complex embeds isometrically as a reducing cochain summand, but not as a product subalgebra; its orthogonally compressed product is nonassociative off harmonics \[[81](#ref-CBFSymmetricWeyl2026)\].

The completion has harmonic dimensions $`(1,4,6,4,1)`$, not $`(1,2,1)`$. The twelve extra classes exemplify the ambient modes that a retained intertwiner cannot exclude. These complexes are not quasi-isomorphic. Their dimensions are neither spacetime dimension, the 27-dimensional finite carrier, nor the rank-102 continuum response bundle.

<a id="sec:q79-relative-test"></a>

## Which curvature selects the clock mean?

The choice of residual matters even in dimension nine over $`\mathbb C`$. Work in the particle frame with $`A_0=\operatorname{diag}(1,\omega^2,\omega)`$, $`B_0 e_j=e_{j+1}`$ and $`C=\operatorname{Ad}_{B_0 A_0}`$. This notation distinguishes the clock from the two individual automorphisms above. In the linearized link square, a first coefficient $`x`$ and a second coefficient $`z`$ give the entry on the unit
``` math
N x=(I-C)x+(\operatorname{Ad}_{A_0}-I)r,\qquad
 r=z+\operatorname{Ad}_{B_0}x .
```
A response rule supplies $`z`$ real-linearly in $`x`$. In the two-position comparison of \[[58](#ref-q79two)\], assume a skew relative $`r`$ and zero second variation of the matched overlap for every $`x`$, with at least one nonzero particle weight. The last term then vanishes. For every positive clock-invariant inner product $`G`$ on the underlying real space the resulting identities are
``` math
P_C=\tfrac13(I+C+C^2),\qquad
 N^{*_{G}}N=3(I-P_C),\qquad
 \|Nx\|_G^2=3\|x-P_Cx\|_G^2 .
```
The nearest flat coefficient is $`P_Cx`$. The normalization follows from the Gram operator of the residual.

For example, $`B_0A_0`$ commutes with itself and has zero trace. The clock projection fixes it, while the scalar harmonic projection of the two-direction Weyl Laplacian sends it to zero. This distinction also affects repair. With the half squared residual as cost, the linear negative gradient flow holds the clock mean fixed and multiplies its complement by $`e^{-3t}`$. Changing the physical time scale or replacing the residual changes the interpretation of this rate.

#### The same rate on a normalized profile.

Restrict this quadratic comparison to a real positive diagonal unit coefficient
``` math
v(\xi)=\operatorname{diag}(\cos\xi,\sin\xi/\sqrt2,\sin\xi/\sqrt2),
 \qquad 0<\xi<\pi/2,\qquad \tan\xi_0=\sqrt2 .
```
On diagonals the clock conjugation cycles the entries. In the ordinary Hilbert–Schmidt metric the mean is the component on $`I/\sqrt3`$, with amplitude $`\cos(\xi-\xi_0)`$. Hence the half squared residual restricts to $`(3/2)\sin^2(\xi-\xi_0)`$. The tangent has unit norm. Negative gradient on this curve gives exactly
``` math
\frac{d}{dt}\tan(\xi-\xi_0)=-3\tan(\xi-\xi_0).
```
It is the tangent of the displacement that obeys a linear return, not the displacement itself. This is a restriction of the stated quadratic model, not an assertion that the full nonlinear curvature agrees with its linearization. It describes recovery after a drive, but cannot start motion from its minimum. Nor does the current position identify the input history: the gap between its least cost and the cost actually spent is computed in the storage test above. Distinguish this use of the state metric from the input metric on the active residual. For the physical comparison see *Full Q79: can matter follow a geometry that recovers?*, Sections 4–5.

<a id="sec:first-jet-quotient"></a>

## A first-jet quotient is not a deletion theorem

Let $`O`$ span the odd differences $`o_i=\theta_{+i}-\theta_{-i}`$, and $`E`$ the even sums $`e_i=\theta_{+i}+\theta_{-i}`$, for $`i=x,z`$. Formal connection transport along one direction gives
``` math
\frac{(e^{h\nabla_i}-1)\theta_{+i}+(e^{-h\nabla_i}-1)\theta_{-i}}{h}
 =\frac{\sinh(h\nabla_i)}{h}o_i+
   \frac{\cosh(h\nabla_i)-1}{h}e_i.
```
The first jet is $`\nabla_i o_i`$; the even channel starts with $`h\nabla_i^2e_i/2`$. Reversal selects $`O`$ as the universal first-symbol landing plane, with unique orthogonal projector $`(I-f^2)/2`$ for the quarter-turn $`f`$. This formal identity does not construct a small-spacing family for the finite qutrit translations \[[73](#ref-CBFSignedJet2026)\].

The exact harmonic quotient is
``` math
\mathcal J=\langle E\rangle\subset\Lambda(O\oplus E),\qquad
 \Lambda(O\oplus E)/\mathcal J\simeq\Lambda(O).
```
The ideal has dimensions $`(0,2,5,4,1)`$, totaling twelve. This is a strict associative quotient of the harmonic algebra, not the nonassociative compression of the old full cochain complex.

Scaling $`o_i\mapsto o_i`$, $`e_i\mapsto h e_i`$ defines a family of algebra maps. At nonzero scalar $`h`$ it is invertible; at zero its image has dimension four and kernel $`\mathcal J`$. This statement about specialized images is not a flat family whose fiber dimension drops from sixteen to four. Specialization of the image module over $`\mathbb Q(\omega)[h]`$ need not equal the image of the specialized map. The quotient and suppression order are exact; a flat Rees degeneration requires a separate construction. Higher-jet data are not thereby physically absent modes.

<a id="sec:response-retract"></a>

## The response retract keeps the missing classes

An actual strong deformation retract keeps these classes instead of discarding cohomology. Its target is
``` math
T=K_W\oplus\mathcal J,\qquad
 \dim T=(9,20,14,4,1),\qquad\dim T=48.
```
For inclusion $`i`$, projection $`p`$ and degree-minus-one homotopy $`\mathsf h`$, the certified identities are
``` math
pi=I_T,\qquad d\mathsf h+\mathsf h d=I-ip,
 \qquad \mathsf h^2=p\mathsf h=\mathsf h i=0.
```
The target differential $`m_1=d_T`$ is not zero. This is a response model, not a minimal model consisting only of cohomology. Transfer gives $`m_2=p\mu(i\otimes i)`$ and, in the source convention,
``` math
\begin{align*}
 m_3(a,b,c)={}&p\mu(\mathsf h\mu(ia,ib),ic)\\
 &-(-1)^{|a|}p\mu(ia,\mathsf h\mu(ib,ic)).
\end{align*}
```
The arity-three identity expresses the associator of $`m_2`$ as the corresponding differential of $`m_3`$: strict associativity has a controlled chain-level replacement \[[79](#ref-CBFResponseMthree2026)\].

The frozen computation evaluates every target basis pair and triple and then all degree-admissible quadruples. Both $`m_3,m_4`$ are nonzero; the arity-three and arity-four identities pass exactly. The quadruple audit checks 3,869,500 degree-admissible inputs, with 693,208 nonzero $`m_4`$ values \[[80](#ref-CBFResponseMfour2026)\]. These archived computations are not rerun here. The nonzero inputs use response modes, so they do not contradict the vanishing of higher products on the harmonic subalgebra.

There is also an all-arity proof. In the fixed source basis take degree-one $`x,y,w`$ and degree-zero $`z`$, labeled $`x=C_{0,0,1}`$, $`y=C_{1,0,1}`$, $`z=C_{1,0,0}`$, $`w=C_{2,0,1}`$. The final index is an exterior-basis mask, not a third Weyl charge. A two-parity state recurrence proves
``` math
\begin{align*}
 m_{2r+3}(x^{\otimes(2r+1)},y,z)&=\frac{2+\omega}{4\,12^r}w,\\
 m_{2r+4}(x^{\otimes(2r+2)},y,z)&=-\frac{\omega}{8\,12^r}w
 \qquad(r\geq0).
\end{align*}
```
The hierarchy therefore does not truncate. A separate invariant-subspace argument gives $`m_n=0`$ for $`n\geq3`$ when at least $`n-1`$ inputs lie in $`\mathcal J`$ \[[47](#ref-CBFHigherTransfer2026)\]. These are not exhaustive tables: the cited snapshot does not compute the complete $`m_5`$ table or enumerate every arity-five Stasheff residual. The transfer theorem supplies formal identities; exhaustive table verification is a distinct implementation check.

<a id="sec:all-arity-source-map"></a>

## One source map can transport the whole hierarchy

Let $`\varphi:A\to A'`$ be a degree-zero DGA morphism and $`\psi:T\to T'`$ a retained chain map between normalized contractions. If
``` math
\varphi i=i'\psi,\qquad p'\varphi=\psi p,
 \qquad\varphi\mathsf h=\mathsf h'\varphi,
```
then $`\psi m_n=m'_n\psi^{\otimes n}`$ for every $`n\geq1`$. Move $`\varphi`$ through each decorated transfer tree: its product identity handles vertices, the homotopy square handles internal edges, and the other squares handle leaves and root. Degrees, hence signs, are unchanged. This proves all-arity naturality rather than extrapolating from low-order tests \[[26](#ref-CBFAllArity2026)\].

The finite translation and Fourier generators preserve the complete 144-to-48 contraction. Their order-36 covariance therefore acts on every transferred operation. At the continuum level a same-source product-preserving map, reducing domains, metric and physical symmetry lift must still be supplied. Approximate squares require defect bounds; they do not give exact naturality.

The finite program thus has an exact response hierarchy and a finite set of sufficient source identities for transporting it. It has not selected the continuum HYM source or its Lorentzian/cyclic action. These $`m_n`$ are not measured Yukawa or gauge couplings: they specify what must be preserved before that physical interpretation is justified.

<a id="sec:apolar-repair"></a>

# Primitive repair as a quotient, not a chosen plane

The preceding projection results ask what survives after a complex is compressed. A complementary question occurs in the component-20 algebraic calculation: what is the correct target of the repair map itself? Eight source records, UST.G3GMS–G3GMZ, successively replace matching ranks, ordering conventions and embedded complements by a typed boundary map and an intrinsic quotient. Their proofs and archived arrays remain owned by the cited source records. Here we explain how their conclusions fit the repair language, rather than introducing eight duplicate theorems.

These are finite algebraic results. The campaign consists of eight primes with six selected roots each, hence 48 fibers. The complete ordering calculations in G3GMT and G3GMU are at the anchor $`k=\mathbb F_{21817}`$, $`\gamma=5`$. They are not automatically 48-fiber ordering theorems. The degree-15 polynomial carrier has dimension $`\binom{17}{2}=136`$; it is neither the finite 27-state carrier nor a physical mass matrix. *Repair* below first means an algebraic retraction, not a positive heat generator or a new spacetime dynamics.

<a id="sec:pbw-intertwiner"></a>

## The PBW correction identifies maps, not just ranks

The Poincare–Birkhoff–Witt (PBW) calculation measures a defect in an ordered presentation of the selected response complex. Two earlier constructions had rank-six corrections in different spaces. Their equal ranks alone gave no reason to identify them. The G3GMS result supplies the missing typed identification \[[48](#ref-UnifiedPBWIntertwiner2026)\]. With an injective response boundary $`N`$, invertible adjugate normalization $`R_H`$, and anomaly factor $`R_{Q,H}`$, write <a id="eq:pbw-normalization"></a>
``` math
N_H=NR_H,\qquad
 A_{\mathrm{PBW}}=R_H^{-1}R_{Q,H},\qquad
 N_HA_{\mathrm{PBW}}=NR_{Q,H}.
 \tag{P1}
```
The response splitting provides maps $`J,W,L_H`$ with
``` math
[\,J\ N_H\,]^{-1}=
 \begin{bmatrix}W\\L_H\end{bmatrix}.
```
Thus the lifted coefficient action is <a id="eq:pbw-response-lift"></a>
``` math
\Lambda_H(A)=JAW+N_HAL_H
 =[\,J\ N_H\,]\operatorname{diag}(A,A)[\,J\ N_H\,]^{-1}.
 \tag{P2}
```
This explains why a rank-six coefficient action lifts to rank twelve, and why its algebraic relations survive. The archived response differential and homotopy commute with this lift.

At the anchor, the 36 row/column block orders yield distinct raw presentations but one response-boundary image. Explicit invertible six-by-six matrices relate their boundary bases. This does not say that the raw matrices or their transfer determinants coincide. At all 48 fibers the normalized anomaly and response lift have ranks six and twelve, respectively, with the recorded chart covariance. The common boundary image is the invariant at this stage, not a preferred ordering.

<a id="sec:pbw-apolar-orbit"></a>

## The ordering orbit has a canonical finite decomposition

G3GMT next constructs the left coefficient presentation \[[31](#ref-UnifiedCoefficientFitting2026)\]. Let $`F_o`$ be the structural tail evaluator for an ordering $`o`$, and $`C_{qr}`$ the concatenated $`q`$-principal, $`q`$-commutator and $`r`$-commutator blocks. For every anchor ordering,
``` math
\operatorname{rank}F_o=120,\quad
 \operatorname{rank}C_{qr}=18,\quad
 \operatorname{rank}[\,F_o\ C_{qr}\,]=136.
```
Consequently the presentation has a two-dimensional relation space: <a id="eq:pbw-presentation"></a>
``` math
0\longrightarrow k^2\longrightarrow k^{120}\oplus k^{18}
 \longrightarrow \operatorname{Sym}^{15}(k^3)\longrightarrow0.
 \tag{P3}
```
The two-plane is a genuine overlap, not an extra physical freedom.

The source minimal polynomial of $`A_{\mathrm{PBW}}`$ is $`xf(x)`$, where $`f`$ has degree six and $`f(0)\ne0`$. Coprimality gives the Fitting split and its polynomial projector: <a id="eq:pbw-fitting"></a>
``` math
k^{18}=\ker(A_{\mathrm{PBW}})_{12}\oplus
          \operatorname{im}(A_{\mathrm{PBW}})_6,\qquad
 P=I-\frac{f(A_{\mathrm{PBW}})}{f(0)},\quad Q=I-P.
 \tag{P4}
```
Here $`P`$ is algebraic, not a Hilbert-space orthogonal projector.

G3GMU uses the supplied factorial-apolar symmetric pairing on the three quadratic blocks to connect these factors \[[27](#ref-UnifiedApolarOrbit2026)\]. Writing an overlap basis as $`X_o`$, put $`K_o=QX_o`$, $`Y_o=PX_o`$. The nondegenerate restricted Gram forms define, for example,
``` math
T_o=Y_o(K_o^tGK_o)^{-1}K_o^tGQ.
```
The reverse arrow is defined by exchanging the two factors. Averaging the 36 arrows, then normalizing the return on $`\operatorname{im}P`$, gives <a id="eq:apolar-arrows"></a>
``` math
T^2=S^2=0,\qquad TS=P,\qquad ST=R,\qquad
 I=P+R+(Q-R).
 \tag{P5}
```
All three summands have rank six; $`T+S`$ is a partial involution, $`(T+S)^2=P+R`$, rather than a square-zero differential. A square-zero mapping cone instead uses the lifted arrow and the correct opposite differential on its second diagonal block.

This distinction matters in the cohesive language: an off-diagonal extension can be exact without being the final coefficient compiler. The source-first tests reject seven elementary averaging/cross-term outputs in G3GMT, six direct-arrow outputs and nine central-character outputs in G3GMU. They reject those finite candidates, not all repair maps. The later quotient construction below is not a claim that a rejected right multiplication suddenly works.

<a id="sec:apolar-natural-retraction"></a>

## From chart retraction to a tensor-natural extension

For the selected graded ideal $`I\subset k[x,y,z]`$, let $`I_{15}`$ be its degree-15 part and $`K=I_{15}^{\perp}`$ its inverse system, using the dual divided-power coordinates. The source ranks are
``` math
\dim I_{15}=100,\qquad \dim K=36,\qquad
 K=H\oplus C,\quad \dim H=\dim C=18.
```
The inherited derivative space $`H`$ is intrinsic to the supplied ideal and derivative filtration; the displayed complement $`C`$ is initially a normalized chart. G3GMV constructs an idempotent ambient retraction onto that complement \[[71](#ref-UnifiedSelectedRetraction2026)\]. It reconstructs the 48 quotient bases before opening the comparison archive.

G3GMW improves the extension away from $`K`$ \[[41](#ref-UnifiedNaturalRetraction2026)\]. With $`B=[\,H\ C\,]`$, use the supplied factorial-apolar form $`G_{15}`$, whose displayed monomial diagonal is $`a!b!c!`$ for $`a+b+c=15`$, and define <a id="eq:apolar-natural-map"></a>
``` math
G_B=B^tG_{15}B,\qquad
 F_B=[\,0\ I_{18}\,]G_B^{-1}B^tG_{15},\qquad
 R_{\mathrm{nat}}=CF_B.
 \tag{P6}
```
Invertibility of $`G_B`$ is a separate verified condition at every archived fiber; nondegeneracy of the ambient form alone would not imply it. All campaign primes exceed 15. The form is nondegenerate and symmetric over those finite fields, not a positive physical metric.

The identities $`F_BH=0`$, $`F_BC=I_{18}`$ imply $`R_{\mathrm{nat}}^2=R_{\mathrm{nat}}`$ and rank eighteen. It is the specified projection on $`K`$, extended by zero on $`K^{\perp_{G_{15}}}`$. It need not be self-adjoint: $`H`$ and $`C`$ are not assumed orthogonal. Changing bases within $`H`$ and $`C`$ leaves the operator unchanged. An ambient change $`U`$ requires transporting the pairing as a tensor: <a id="eq:apolar-tensor-law"></a>
``` math
B'=UB,\qquad G'_{15}=U^{-t}G_{15}U^{-1}
 \quad\Longrightarrow\quad
 R'_{\mathrm{nat}}=UR_{\mathrm{nat}}U^{-1}.
 \tag{P7}
```
This is covariance of the full supplied datum, not invariance under arbitrary $`U`$ while keeping a fixed numerical diagonal.

The actual anchor source return $`M_{\mathrm{act}}`$ satisfies $`\operatorname{rank}(F_BM_{\mathrm{act}})=18`$. Therefore
``` math
R_{\mathrm{nat}}M_{\mathrm{act}}
 (F_BM_{\mathrm{act}})^{-1}=C.
```
Normalization recovers the source-derived quotient exactly. The 48 reconstructed quotient bases are not 48 independently executed actual source returns. This is an important distinction in interpreting the frozen comparison, even though both calculations use exact arithmetic.

<a id="sec:apolar-quotient-descent"></a>

## The complement disappears in the quotient

The stronger target is $`\mathcal Q=K/H`$, not an embedded $`C`$. G3GMX proves the adapted change-of-frame law \[[28](#ref-UnifiedQuotientDescent2026)\]. If
``` math
B'=UB\begin{bmatrix}A&E\\0&D\end{bmatrix},\qquad
 G'_{15}=U^{-t}G_{15}U^{-1},
```
then <a id="eq:apolar-quotient-law"></a>
``` math
F_{B'}=D^{-1}F_BU^{-1}.
 \tag{P8}
```
The mixing block $`E`$ disappears because the bottom block row of the inverse adapted frame is $`[\,0\ D^{-1}\,]`$. Thus no preferred global complement is needed. Once $`K,H`$ are subbundles and the pairing and overlaps are compatible, these formulas give the quotient-map descent. They do not by themselves construct those subbundles in characteristic zero.

A small example clarifies what is and is not independent of splitting. Take $`K=k^2`$, $`H=ke_1`$, $`C=ke_2`$, and the identity pairing. The quotient coordinate is $`F=(0,1)`$. Replacing $`e_2`$ by $`e_2+a e_1`$ leaves $`F`$ unchanged, but changes its ambient lift to
``` math
R_a=\begin{pmatrix}0&a\\0&1\end{pmatrix}.
```
Every $`R_a`$ is idempotent. The common output is the class modulo $`H`$, not a unique matrix of representatives. A physical orthogonal projector would require additional compatible structure.

The same source record also binds a concrete input carrier: for $`q=xz-y^2`$, the restriction
``` math
q^4\operatorname{Sym}^7(k^3)\longrightarrow K/H
```
is surjective at all 48 archived fibers. Its source has dimension 36 and target dimension 18, with an emitted kernel relation matrix. This is stronger than guessing eighteen ambient vectors and weaker than a global physical-source selection theorem.

<a id="sec:apolar-socle"></a>

## The quotient is dual to the socle

G3GMY identifies why this quotient occurs \[[29](#ref-UnifiedSocleDuality2026)\]. Put $`\mathcal A=k[x,y,z]/I`$, and $`K_d=\mathcal A_d^*`$ in divided-power coordinates. The socle is the part annihilated by multiplication by all three variables. At degree 15,
``` math
\operatorname{Soc}(\mathcal A)_{15}
 =\ker\bigl[\mathcal A_{15}\xrightarrow{(x,y,z)}
                  \mathcal A_{16}^{\oplus3}\bigr].
```
Multiplication is dual to divided-power differentiation. Hence <a id="eq:apolar-socle-duality"></a>
``` math
\operatorname{Soc}(\mathcal A)_{15}^*
 \simeq K_{15}/
 (\partial_xK_{16}+\partial_yK_{16}+\partial_zK_{16})
 =K/H.
 \tag{P9}
```
Here $`\dim K_{16}=11`$, while the combined derivative image has rank 18. Its three summands need not be independent. This dual pairing is the multiplication/derivative pairing; it should not silently be replaced by the auxiliary ambient Gram form in [({P6)](#eq:apolar-natural-map). Divided-power conventions are described in the standard inverse-system documentation \[[21](#ref-MacaulayInverseSystems)\].

For intuition, in $`k[x,y,z]/(x,y,z)^2`$ all degree-one classes are socle classes. There is no degree-two inverse system to differentiate, so the primitive degree-one quotient is the entire dual three-space. The selected component-20 quotient obeys the same kernel/cokernel logic, but with a nonzero inherited derivative space. Its rank eighteen is therefore explained by an algebraic duality, not by a particle count.

<a id="sec:apolar-terminal-map"></a>

## The terminal resolution supplies the actual comparison map

For an Artinian quotient of a three-variable polynomial ring, top Koszul homology gives $`\beta_{3,j}=\dim\operatorname{Soc}(\mathcal A)_{j-3}`$. The source terminal row is
``` math
R(-18)^{18}\oplus R(-19)\oplus R(-22),
 \qquad R=k[x,y,z].
```
Thus the degree-18 terminal block matches the degree-15 socle in rank. G3GMZ supplies more than this numerical match: it emits a chain comparison at all 48 fibers \[[82](#ref-UnifiedTerminalChain2026)\].

For the selected free resolution $`F_\bullet`$ and the Koszul complex $`K_\bullet(x,y,z)`$, use $`D=d_F+(-1)^p d_K`$ on $`F_p\otimes K_q`$. A terminal generator $`u_3`$ is completed to a total cycle through <a id="eq:apolar-terminal-zigzag"></a>
``` math
d_Ku_2=-d_3u_3,\qquad
 d_Ku_1=d_2u_2,\qquad
 d_Ku_0=-d_1u_1.
 \tag{P10}
```
The final coefficient modulo $`I_{15}`$ lies in the socle. The emitted eighteen classes are independent and pair nondegenerately with $`K/H`$. Forward and reverse choices of Koszul preimages give the same quotient classes. Their polynomial representatives need not agree. This is the appropriate comparison-up-to-homotopy principle, not a claim of unique contracting matrices \[[96](#ref-StacksResolutionComparison)\].

Together, these records remove an arbitrary complement and a separate terminal-to-socle identification from the finite construction. They do not select a positive HYM Hessian, establish an analytic semigroup or derive a physical value. The general formulas apply beyond the finite campaign when their source complex, ranks and pairings are supplied. These eight certificates alone do not supply a symbolic common complex over $`\mathbb Q(\gamma)`$ or the other 47 actual source returns. Historical open sentences in G3GMS–G3GMY are read through the later refinements above, not reimported as current research blockers. Broader promotion belongs to the current source ledger; this section records the precise contribution of these eight archived results.

<a id="sec:nested-transfer"></a>

# Nested repair and curvature-preserving transfer

There are two different places where a differential can act: inside a configuration, and on the space of configurations. Keeping them distinct allows a curved internal charge to coexist with an ordinary outer complex. The six source records discussed here join that observation to the Heisenberg example in [8.3](#sec:excursion-comparison), then pass from central curvature to a positive noncentral coefficient algebra. They are finite or local structural results, not a new physical endpoint.

<a id="sec:nested-witten"></a>

## Inner curvature and an outer nilpotent differential

Let $`M`$ be a smooth Riemannian configuration manifold with a smooth internal charge $`Q_x`$, defect $`\Phi(x)=Q_x^2`$, and a declared positive fiber metric. Put $`V=\frac12\left\lVert \Phi \right\rVert^2`$, allowing an explicitly normalized trace in the finite examples below. On forms over $`M`$, define
``` math
d_{\beta,V}=e^{-\beta V}d_M e^{\beta V}
             =d_M+\beta\,dV\wedge,\qquad \beta\geq0.
```
This is Witten deformation \[[101](#ref-WittenMorse1982)\]. Conjugation gives $`d_{\beta,V}^2=0`$ for every smooth $`V`$, whether or not the internal defect vanishes \[[51](#ref-PreprojectionNestedWitten2026)\]. Thus $`[Q_x,-]^2=[\Phi(x),-]`$ can be nonzero while the outer differential is nilpotent. These operators act on different spaces; neither identity repairs the other by changing its meaning.

For a closed compact $`M`$, the usual elliptic realization gives the positive operator
``` math
H_{\beta,V}=d_{\beta,V}d_{\beta,V}^{\dagger}
            +d_{\beta,V}^{\dagger}d_{\beta,V}
```
and its contractive heat semigroup. Boundary or noncompact settings need compatible adjoints and self-adjoint domains; the polynomial computations below are formal differential-operator identities, not domain certificates. On the configuration line let $`A_V=\partial_x+\beta V'`$. Then
``` math
\begin{align*}
 H_0=A_V^\dagger A_V&=-\partial_x^2+\beta^2(V')^2-\beta V'',\\
 H_1=A_V A_V^\dagger&=-\partial_x^2+\beta^2(V')^2+\beta V''.
\end{align*}
```
At a critical point, $`V''`$ contains the full residual-Hessian term from [2.1](#thm:residual-hessian), not just the Gram term. For $`\Phi(x)=1+x^2`$, one has $`V=\frac12(1+x^2)^2`$ and, at zero,
``` math
\Phi=1,\quad \Phi'=0,\quad V'=0,\qquad
 |\Phi'|^2=0,\quad \Phi\Phi''=2,\quad V''=2.
```
The opposite potential terms $`-2\beta`$ and $`2\beta`$ are not opposite spectral-positivity claims: positivity belongs to the factorized differential operators, including their kinetic terms.

This construction retains the defect’s full second jet, but it does not make the Witten operator equal to the internal curvature or to the finite-dimensional Hessian matrix. On a closed compact $`M`$, multiplication by $`e^{\beta V}`$ identifies its cohomology with de Rham cohomology. Nilpotence alone therefore does not select zero defect or a unique physical configuration. The supplied $`\beta`$ is a localization parameter, not Lorentzian time or a derived thermodynamic temperature.

<a id="sec:nil-minimal-model"></a>

## What the eliminated pair leaves behind

For the auxiliary algebra $`\Lambda(a,b,c)`$ with $`dc=ab`$, the six harmonic representatives are
``` math
H=\operatorname{span}(1,a,b,ac,bc,abc).
```
Let $`i`$ include them, let $`p`$ remove the pair $`c,ab`$, and set $`h(ab)=c`$, with $`h=0`$ otherwise. Then
``` math
pi=I_H,\quad dh+hd=I-ip,\quad h^2=ph=hi=0.
```
Under the transfer convention already used in [8.8](#sec:response-retract), the two nonzero examples are
``` math
m_3(a,a,b)=ac,\qquad m_3(a,b,b)=-bc
 \quad\cite{PreprojectionNilTransfer2026}.
```
They remember the removed relation $`dc=ab`$; a cohomology-dimension count does not encode them. Minimal-model and strict-unital constructions are standard homological algebra \[[19](#ref-KellerAInfinity2001),[8](#ref-BurkeUnital2018)\].

With weights $`w(a)=w(b)=1`$, $`w(c)=2`$, every source operation and contraction map preserves total integer weight, hence also its reduction modulo three. This is a representation-level phase statement, not a construction of the continuum shared line or an identification of Heisenberg/Nil with the global q79 manifold.

The top-form functional $`\tau_A(u)=[abc]u`$ is graded cyclic but is not a positive Hilbert norm. It also carries weight four: under the stated circle action, $`\tau_A(g_\theta u)=e^{4i\theta}\tau_A(u)`$. Thus its pairing is covariant with that character, not automatically an invariant scalar pairing. An invariant scalar interpretation needs the inverse-character line or equivalent compensating data. Preserving a cyclic contraction and preserving weights are compatible assertions; neither supplies that additional scalar trivialization.

<a id="sec:restricted-nested-arrow"></a>

## Which data a nested contraction must preserve

A quasi-isomorphism is insufficient for this purpose. The restricted transfer record requires the same admissible base, typing and boundary data; maps $`p,i,h`$ satisfying the contraction and side identities; first-order and adjoint intertwiners; compatible cyclic and Hilbert pairings; a unit and equal normalized repair potentials; and shared-line equivariance \[[69](#ref-PreprojectionRestrictedNested2026)\]. The maps must be parallel over the configuration base, with a common $`\beta`$, to intertwine the outer Witten operators. Transfer trees also need a terminating filtration or a proved convergence domain.

For two algebraically compatible contractions the composite is
``` math
p=p_2p_1,\qquad i=i_1i_2,\qquad h=h_1+i_1h_2p_1.
```
These formulas preserve the normalized contraction identities. Analytic admissibility of the composite still needs a common transfer-control class; convergence on unrelated domains is not automatically enough. Likewise, local arrows alone do not prove effective overlap descent.

Here is the same-source central example. Let $`\Gamma_A`$ be form parity, take $`S=\mathbb R^{2|2}`$, and define
``` math
R(x)=\begin{pmatrix}1&x\\-x&1\end{pmatrix},\qquad
 C(x)=\begin{pmatrix}0&R(x)\\R(x)^{\mathsf T}&0\end{pmatrix},\qquad
 Q_A=d\otimes I_4+\Gamma_A\otimes C(x).
```
Since $`C(x)^2=(1+x^2)I_4`$ and $`d\Gamma_A=-\Gamma_A d`$,
``` math
Q_A^2=(1+x^2)I_{32},\qquad
 Q_H=\Gamma_H\otimes C(x),\qquad Q_H^2=(1+x^2)I_{24}.
```
Tensor the preceding contraction with $`I_4`$. It intertwines $`Q`$, its declared adjoint and curvature. Rank-normalized trace gives $`V=\frac12(1+x^2)^2`$ on both fibers; raw traces would differ with rank. Because $`p`$ is independent of $`x`$, it also intertwines the formal outer Witten blocks. The same $`p,i,h`$ produce the nonzero $`m_3`$.

Strict intertwining and transfer remain different claims: the source DGA has no ternary operation to project, while its minimal model has one. Equality of normalized costs is verified for this source, not inferred from any arbitrary rank-reducing map.

<a id="sec:noncentral-nested"></a>

## Two ways to retain noncentral curvature

The infinitesimal route works over $`D=\mathbb Q[\epsilon]/(\epsilon^2)`$, with matrix indices starting at zero and parities $`(0,1,0)`$. Put
``` math
q=E_{10}+\epsilon E_{21},\qquad
 F=q^2=\epsilon E_{20},\qquad [F,E_{00}]=F\ne0.
```
For homogeneous $`X`$, the graded commutator $`d_qX=qX-(-1)^{|X|}Xq`$ satisfies $`d_q^2X=[F,X]`$ and $`d_qF=0`$. Every two-curvature product $`FXF`$ vanishes over $`D`$. For the Heisenberg contraction and $`\delta=\Gamma_A\otimes q`$,
``` math
(h\delta)^2=(\delta h)^2=0,\qquad
 (I-h\delta)^{-1}=I+h\delta.
```
This is exact algebraic termination, not a small numerical error \[[52](#ref-PreprojectionNoncentralTransfer2026)\]. The $`24`$-to-$`18`$ module ranks are over $`D`$, hence double over $`\mathbb Q`$. The coefficient-of-$`\epsilon`$ supertrace is nondegenerate and graded cyclic, not positive. No nonzero nilpotent self-adjoint operator can represent this $`F`$ on a positive finite Hilbert space.

The positive route instead takes $`S=\mathbb R^{1|2}`$ and
``` math
q(x)=\begin{pmatrix}0&1&x\\1&0&0\\x&0&0\end{pmatrix},\qquad
 F(x)=q(x)^2=
 \begin{pmatrix}1+x^2&0&0\\0&1&x\\0&x&x^2\end{pmatrix}.
```
Here $`q=q^{\mathsf T}`$, $`F=q^{\mathsf T}q\geq0`$, and $`[F(0),E_{12}]=E_{12}`$. The same form contraction gives $`Q_A=d\otimes I_3+\Gamma_A\otimes q`$ on 24 module directions and $`Q_H=\Gamma_H\otimes q`$ on 18. It retains $`Q_A^2=I_A\otimes F`$, adjoint intertwining and the normalized cost
``` math
V(x)=\tfrac13(1+x^2)^2,\qquad
 V''(0)=\tfrac13\left\lVert F'(0) \right\rVert_{\mathrm{HS}}^2+
         \tfrac13\langle F(0),F''(0)\rangle_{\mathrm{HS}}
       =\tfrac23+\tfrac23=\tfrac43
 \quad\cite{PreprojectionPositiveNested2026}.
```
The omitted half would be a genuine error in a Gram-only Hessian. The positive norm uses ordinary trace; graded cyclicity uses supertrace. They are separate pairings, not one automatically positive cyclic form.

A wording correction is necessary here. The self-adjoint coefficient matrix is $`q`$, not the full module superconnection:
``` math
Q_A-Q_A^\dagger=(d-d^\dagger)\otimes I_3\ne0.
```
Indeed $`d(c)=ab`$ while $`d^\dagger(c)=0`$ in the monomial metric. The positive square $`Q_A^2=I_A\otimes F`$ and all displayed intertwiners remain exact, but $`Q_A^2`$ must not be renamed $`Q_A^\dagger Q_A`$. Neither this module dimension nor the central example’s outer-form dimension identifies the different CBF response carrier, the physical 27-carrier, or the rank-102 bundle.

<a id="sec:unital-curved-coefficients"></a>

## Curvature as retained coefficients

The positive curvature is not nilpotent. Nevertheless the strict-unital extension record closes the local curvature-insertion problem for this particular tensor construction \[[77](#ref-PreprojectionUnitalCurvature2026)\]. Keep $`B=\operatorname{End}(\mathbb R^{1|2})[x]`$, with $`d_B=[q,-]`$ graded and $`d_B^2=[F,-]`$, as the coefficient algebra. Transfer only the Heisenberg form factor.

For this six-class minimal model, $`m_n=0`$ for $`n\geq4`$. A nonzero internal homotopy introduces $`c`$; a later homotopy cannot remove it to recover $`ab`$, and two branches carrying $`c`$ multiply to zero. Hence every tree with at least two homotopies vanishes. This is specific to the displayed exterior algebra and contraction, not a universal termination theorem.

Use total $`\mathbb Z_2`$ grading for the supermatrix extension; the integer form grading alone does not give an integer grading of the finite matrices. On $`K=H\otimes B`$, the source convention is
``` math
\begin{align*}
 M_0&=-1_H\otimes F,\\
 M_1(u\otimes b)&=(-1)^{|u|}u\otimes d_Bb,\\
 M_n(u_1\otimes b_1,\ldots,u_n\otimes b_n)
 &=(-1)^\chi m_n(u_1,\ldots,u_n)\otimes b_1\cdots b_n
 \quad(n=2,3),\\
 \chi&=\sum_{i<j}|b_i||u_j|,\qquad M_n=0\quad(n\geq4).
\end{align*}
```
The ordered coefficient product is essential; $`B`$ is not commutative. At fixed $`x`$, $`K`$ has dimension $`6\cdot9=54`$, an operator algebra carrier rather than the 18-dimensional module above.

The curved arity-one identity reads
``` math
M_1^2(X)+M_2(M_0,X)-M_2(X,M_0)=0.
```
Thus $`M_0=-F`$ is a sign convention, not a claim that positive curvature became a negative repair norm. In every higher curvature insertion the $`H`$ factor is the strict unit, so $`M_n(\ldots,M_0,\ldots)=0`$ for $`n\geq3`$. The remaining identities reduce to Bianchi, the graded derivation rule and the Heisenberg $`m_2/m_3`$ identities through arity five. No term remains at higher arity. The frozen record checks the 20,736 and 248,832 form/parity cases at arities four and five; those tables are not rerun here.

The scalar-curvature notation $`m_0=\lambda1`$ in the earlier finite example must likewise be interpreted in parity grading, or with a formal parameter of degree two if integer cohomological degrees are required. A real degree-zero scalar is not an integer-degree-two curvature merely because it is called even.

This closes the local algebraic conjunction of noncentral curvature, positive cost, outer nilpotent repair and transferred interactions. It does not require an infinite curvature-insertion sum in this model. There is no contradiction with the nontruncating CBF hierarchy of [8.8](#sec:response-retract): that target is a different, nonminimal 48-dimensional response retract. A selected physical factorization, global descent, domains, shared differential line, signed action and normalization still require their own evidence. The examples explain what those data could organize; they do not select them.

<a id="sec:morita-hirsch"></a>

# Global descent and the actual rational topology

The local tensor examples answer how a coherent algebra can retain curvature under transfer. Two further records separate the global questions: how projective charts glue that algebra, and which rational form factor the q79 topology actually supplies. Neither question is answered by identifying every circle construction with the auxiliary Heisenberg example.

<a id="sec:morita-curved-descent"></a>

## What descends through projective overlaps

Keep the projective atlas of [4.1](#thm:end-untwist). On a good cover, let $`G_{ij}`$ be even unitary transitions satisfying $`G_{ij}G_{jk}G_{ki}=\alpha_{ijk}I`$, and suppose odd coefficient charges obey $`q_i=G_{ij}q_jG_{ij}^{-1}`$. Set
``` math
B_i=\mathop{\mathrm{End}}(E_i),\qquad F_i=q_i^2,\qquad d_i=[q_i,-].
```
Conjugation is an honest algebra cocycle even though the module cocycle is projective. Squaring and taking graded commutators give
``` math
F_i=\operatorname{Ad}(G_{ij})F_j,\qquad
 d_i\operatorname{Ad}(G_{ij})=\operatorname{Ad}(G_{ij})d_j .
```
Thus the earlier endomorphism untwisting extends to a curved differential, not just to the zero-curvature case \[[83](#ref-PreprojectionMoritaDescent2026)\]. The coefficient charge need not commute with the transitions; it need only transform correctly.

Suppose the form-factor contractions have honest overlaps $`T_{ij}`$ preserving the unit and intertwining their transferred $`m_n`$. Then
``` math
R_{ij}=T_{ij}\widehat\otimes\operatorname{Ad}(G_{ij})
```
has an honest triple law. For the coefficient operations of [10.5](#sec:unital-curved-coefficients),
``` math
R_{ij}M_{n,j}=M_{n,i}R_{ij}^{\otimes n},\qquad n\geq0.
```
For $`n=0`$ this means transport of curvature. For $`n\geq2`$ it follows from transport of $`m_n`$ and the ordered coefficient product; even transitions preserve the Koszul signs. Hence the local curved identities glue without introducing another curvature-insertion series. This imports the overlap extension; it does not duplicate the untwisting proof.

An ordinary endomorphism sheaf is not necessarily a globally split matrix algebra. In the locally free case it can be an Azumaya algebra with nontrivial Brauer class \[[9](#ref-CaldararuTwisted2000)\]. The scalar twist cancels from conjugation, not from the original module. For the same reason, central shared-line holonomy cannot be reconstructed from this adjoint action alone. The Hermitian differential line remains separate source data.

<a id="sec:morita-metric-boundary"></a>

## A noncommuting witness and its metric boundary

Let $`X,Z`$ be the qutrit shift and clock, with $`X e_j=e_{j+1}`$, $`Z e_j=\omega^j e_j`$, and $`\omega^3=1`$. On $`\mathbb C^{1|2}\otimes\mathbb C^3`$, take
``` math
G_{01}=I_3\otimes X,\quad G_{12}=I_3\otimes Z,\quad
 G_{20}=\omega(G_{01}G_{12})^{-1},
```
so their product is $`\omega I_9`$, while the adjoint triple is the identity. A nonidentity triple in this chosen atlas does not by itself certify that a global gerbe class is nonzero. The source charge is
``` math
q_0=(E_{01}+E_{10})\otimes I_3
       +E_{02}\otimes X+E_{20}\otimes X^\dagger .
```
It is odd and self-adjoint, and a clock overlap moves it nontrivially. The transformed charges glue, their $`F_i=q_i^\dagger q_i=q_i^2`$ are positive and noncentral, and every chart has
``` math
V_i=\frac1{18}\operatorname{Tr}(F_i^\dagger F_i)=\frac43.
```
Here self-adjointness concerns the displayed coefficient $`q_i`$, not the full form-module operator corrected in [10.4](#sec:noncentral-nested). The witness tests actual conjugation, not a commuting-factor substitute.

There is also a useful limit to this example. Its Heisenberg overlap acts by $`\omega^{w}`$, where the top form $`abc`$ has weight four. Consequently its top-form functional satisfies
``` math
\tau_A(Ta\,Tb)=\omega\,\tau_A(ab),
```
not scalar invariance. The finite check certifies algebraic equivariance and the triple law, not all scalar cyclic-pairing hypotheses of the general descent theorem. A line-valued pairing, or the inverse-character line, supplies the needed compensation. This does not invalidate the algebraic descent or the positive coefficient trace.

Likewise, coordinate-dependent transitions require the connection law, not only matrix conjugation. In a local trivialization it has the form
``` math
{\cal A}_i=G_{ij}{\cal A}_jG_{ij}^{-1}
                 -(dG_{ij})G_{ij}^{-1},
```
up to central terms invisible on endomorphisms. Parallel overlap maps, compatible adjoints and common domains are needed before concluding that the corresponding Hodge and Witten operators glue. Unitary conjugation does preserve the normalized coefficient cost; it does not select those connection or physical-domain data.

<a id="sec:q79-hirsch-model"></a>

## The q79 circle extension, not a Nil replacement

Let $`B`$ be the selected K3 surface, with classes
``` math
H^2=2,\qquad \delta^2=-4,\qquad H\cdot\delta=0,
```
and primitive $`\delta`$. The topology under discussion is $`X_{q79}=P_\delta\times S^1_{\rm shared}`$, where the principal circle bundle $`P_\delta\to B`$ has Euler class $`\delta`$. K3 formality and the circle-extension model give the rational CDGA
``` math
{\cal A}_{q79}=H^*(B;\mathbb Q)\otimes\Lambda(u,v),\qquad
 |u|=|v|=1,\quad du=\delta,\quad dv=0
 \quad\cite{DGMS1975,GorokhovskySullivanXie2017}.
```
The source-specific calculation uses the full intersection lattice $`3U\oplus2E_8(-1)`$, not a fitted list of Betti numbers \[[60](#ref-PreprojectionQ79Hirsch2026)\]. There are $`24\cdot2\cdot2=96`$ rational basis states. This is not the physical 96-dimensional Dirac carrier merely because the numbers agree. The generator $`v`$ records the shared circle topologically, not its connection, charge spectrum or Lorentzian time.

Write $`t`$ for the K3 top class, with $`xy=(x\cdot y)t`$ in degree four, and put
``` math
\gamma=\frac{\delta}{\delta^2}=-\frac14\delta,\qquad
 x_\perp=x-\frac{\delta\cdot x}{\delta^2}\delta.
```
On the factor without $`v`$, the source projection $`p`$ and homotopy $`h`$ are
``` math
\begin{array}{c|cccccc}
z&1&x&t&u&ux&ut\\ \hline
p(z)&1&x_\perp&0&0&u x_\perp&ut\\
h(z)&0&\dfrac{\delta\cdot x}{\delta^2}u&u\gamma&0&0&0
\end{array}
```
and extend by tensoring with the identity on $`\Lambda(v)`$. Here $`p`$ is the ambient idempotent onto representatives; factoring it through its image gives the usual projection and inclusion. They obey
``` math
dh+hd=I-p,\qquad p^2=p,\qquad h^2=ph=hp=0.
```
This orthogonality is for the indefinite K3 intersection form, not a selected positive HYM inner product.

Since $`\dim\delta^\perp=21`$, the retained representatives are $`1,v,x,ux,xv,uxv,ut,utv`$, with $`x\in\delta^\perp`$. Thus
``` math
(b_0,\ldots,b_6)=(1,1,21,42,21,1,1),\qquad
 \dim H^*(X_{q79};\mathbb Q)=88.
```
The smaller algebra generated by $`H,\delta,u,v`$ has 16 source states and only eight cohomology states, of ranks $`(1,1,1,2,1,1,1)`$. It is a submodel, not the full compactification. The cyclic pairing is the coefficient of $`tuv`$ in a product. It is nondegenerate but not a positive Hilbert norm.

<a id="sec:q79-hirsch-interactions"></a>

## Strict topology does not mean a free physical theory

For these representatives, $`m_2(a,b)=p(ab)`$. A nonzero $`h(ab)`$ is proportional to $`u\gamma`$, possibly with $`v`$. Its product with a retained $`\delta^\perp`$ class vanishes because $`\gamma\cdot\delta^\perp=0`$; its other products project to zero. Both terms of the ternary transfer therefore vanish:
``` math
m_3=0.
```
All homotopy images contain $`u`$, their pairwise products vanish, and another homotopy annihilates a product already containing $`u`$. These facts also kill every binary transfer tree of arity at least four. The source record confirms all $`88^3=681472`$ triples and gives the structural all-arity argument. Hence, at this topology-only tier,
``` math
m_1=0,\qquad m_2\ \hbox{survives},\qquad m_n=0\quad(n\geq3).
```

Strict transferred operations do not make the displayed representative inclusion multiplicative. For example,
``` math
p(H)=H,\qquad H H=2t,\qquad p(HH)=0,\qquad h(HH)=2u\gamma .
```
The homotopy carries the difference. Nor does algebraic $`p`$ supply a spectral gap, an analytic Hodge projector or a low-energy truncation.

This result identifies where additional structure is needed, not a no-go for physical interactions. It concerns higher operations transferred from this particular rational cup-product DGA. A nonlinear residual with nonzero higher jets, twisted bundle coefficients, Yoneda operations or analytic overlap data is a different source of vertices. The repair-jet mechanism already explained in [13](#sec:graphs) remains valid; its physical coefficients must still be evaluated. The full Hull–Strominger source is not proved formal, and no spacetime scattering amplitude vanishes merely because the topology model has $`m_3=0`$.

The contrast with the auxiliary Heisenberg model is deliberate: $`dc=ab`$ leaves a nonzero ternary operation there; the selected q79 Hirsch contraction does not. The nonminimal CBF response hierarchy is a third object. None should replace either of the others solely because it is finite-dimensional.

<a id="sec:morita-compiler-range"></a>

## How the compiler uses these results

The hidden projective rank-nine module contributes an honestly descending traceless adjoint of rank $`9^2-1=80`$. This fits the declared $`3+8+8+80+3=102`$ deformation block, but does not evaluate its endpoint arrays. The twisted coefficient model on the relative Jacobian $`J`$ and the Hirsch model on $`X_{q79}`$ cannot simply be tensored as if they already lived on the same differential-geometric source. A typed realization between those presentations and the metric/domain comparison of the preceding projection section are required.

For a supplied isometry $`U`$, operations transport exactly to its intrinsic range:
``` math
\widetilde M_n(y_1,\ldots,y_n)
 =U M_n(U^\dagger y_1,\ldots,U^\dagger y_n).
```
At arity zero this means $`\widetilde M_0=UM_0`$. The unit, cyclic functional and pairings must also be transported to that range. Using an unrelated ambient unit or ambient rank-normalized trace is not the same construction. This is consistent with the corrected embedded-intertwiner and whole-projector results above.

Thus two obligations are resolved at their stated tiers: projective coefficient descent and rational q79 topology transfer. A selected physical coefficient-to-carrier map, common connection and analytic domains, signed action, and independent map to the accepted 27-state algebra remain distinct tasks. No numerical dimension equality closes those maps.

<a id="sec:deligne-family"></a>

# Auxiliary pencils and the global gerbe problem

Endomorphism descent does not neutralize the original module gerbe. The distinction in [11.1](#sec:morita-curved-descent) leads to a concrete question: can a spectral object be obtained on a suitable cover even when no trivialization exists over the whole family? The eight source records here answer preparatory questions. They do not identify a topological family class with the normalized analytic gerbe value at one physical endpoint.

<a id="sec:deligne-rank-separation"></a>

## Fix the spectral class before using a matrix size

Let $`J=S\times E`$, where $`S`$ is a K3 surface with ample polarization $`H^2=2`$, and $`D_0=S\times\{p\}`$. For a smooth ample surface $`C_m\in|mH+3D_0|`$, adjunction and Noether’s formula give <a id="eq:deligne-surface-ranks"></a>
``` math
\begin{align}
 C_m^3&=18m^2,& c_2(J)\cdot C_m&=72,\nonumber\\
 \chi(\mathcal O_{C_m})&=3m^2+6,& q(C_m)&=1,\nonumber\\
 p_g(C_m)&=3m^2+6,& b_2(C_m)&=18m^2+74 .
 \tag{D1}
\end{align}
```
Only the cubic product with two K3 factors and one elliptic divisor survives. Weak Lefschetz gives $`b_1=2`$. Subtracting the injected ambient $`H^2(J)`$, with Hodge dimensions $`(1,21,1)`$, gives <a id="eq:deligne-vanishing-ranks"></a>
``` math
(h^{2,0},h^{1,1},h^{0,2})_{\rm van}
   =(3m^2+5,12m^2+41,3m^2+5),\qquad
 \operatorname{rk}V_m=18m^2+51 .
 \tag{D2}
```
Also $`h^0(J,\mathcal O(mH+3D_0))=3(m^2+2)`$, by K3 and elliptic Riemann–Roch. Hence the projective parameter dimension equals the first and last vanishing Hodge dimensions \[[76](#ref-PreprojectionSpectralRanks2026)\].

<div class="center">

| Quantity                       | Auxiliary $`m=3`$ | Physical eta9 $`m=9`$ |
|:-------------------------------|------------------:|----------------------:|
| Section-space dimension        |                33 |                   249 |
| Projective parameter dimension |                32 |                   248 |
| Vanishing Hodge dimensions     |     $`32,149,32`$ |      $`248,1013,248`$ |
| Vanishing local-system rank    |               213 |                  1509 |
| Affine homogenization rank     |               214 |                  1510 |

</div>

Both covers have degree three over $`S`$; that degree does not fix the K3 polarization. The 792-node pencil and lattice below concern $`m=3`$ only. The physical eta9 source uses $`m=9`$, matching its existing compiler. A new physical rank-213 compiler would use the wrong carrier. Equal ranks of a compiler frame and an affine extension are nevertheless only a consistency check, not an isomorphism of filtered differential objects.

<a id="sec:deligne-incidence"></a>

## Fiberwise triviality need not glue

For $`\mathcal L=\mathcal O_J(3H+3D_0)`$, global generation gives
``` math
0\to\mathcal K\to H^0(J,\mathcal L)\otimes\mathcal O_J
       \to\mathcal L\to0,\qquad \operatorname{rk}\mathcal K=32 .
```
The universal incidence is $`\mathcal C=\mathbb P_J(\mathcal K)`$: over each point of $`J`$, sections vanishing there form a $`\mathbb P^{31}`$. With $`q:\mathcal C\to J`$ and $`\eta=c_1(\mathcal O_q(1))`$, the projective-bundle formula gives <a id="eq:deligne-incidence"></a>
``` math
H^3(\mathcal C;\mathbb Z)=
 q^*H^3(J;\mathbb Z)\oplus\eta q^*H^1(J;\mathbb Z).
 \tag{D3}
```
Its rank is $`44+2=46`$. For the source class $`h=\delta\smile x`$, with $`\delta\cdot H=0`$ and $`0\ne x\in H^1(E;\mathbb Z)`$, one therefore has $`q^*h\ne0`$. Yet $`h|_C=0`$ on every smooth cover: its degree-three pairings vanish by $`x^2=0`$ and $`\delta\cdot H=0`$, with torsion-free cohomology as supplied by the source hypotheses \[[84](#ref-PreprojectionIncidenceDD2026)\].

A trivialization on each fiber need not vary compatibly around parameter loops. Nonzero $`q^*h`$ excludes a universal compatible trivialization, hence a universal rank-one twisted line, on the whole incidence. It does not exclude one on a selected cover. Topological DD zero on that cover is also weaker than analytic gerbe zero.

Removing the discriminant does not remove this family class. The source computes <a id="eq:deligne-support"></a>
``` math
\operatorname{im}\{H^3_{\mathcal D}(\mathcal C;\mathbb Q)
                         \to H^3(\mathcal C;\mathbb Q)\}
 =\eta q^*H^1(J;\mathbb Q),\qquad
 q^*h|_{\mathcal C_U}\ne0 .
 \tag{D4}
```
The boundary double-incidence resolution has four degree-one generators from a cover point $`z`$ and its marked singular point $`w`$. The $`z`$ generators map to $`792\eta q^*H^1(J)`$; the $`w`$ generators vanish because odd degree cannot integrate against even Chern classes to the real top degree six of $`J_w`$. The full boundary resolution and mixed-Hodge strictness are also required: lower-weight singular gluing cannot enter pure weight-three cohomology \[[75](#ref-PreprojectionSmoothDD2026)\]. The small Gysin matrix alone would not prove that it describes every boundary contribution. This decides the earlier survival/boundary dichotomy in favor of survival, but does not evaluate the physical eta9 residual.

<a id="sec:deligne-leray"></a>

## The horizontal characteristic and its integral typing

Since $`h\smile(3H+3D_0)=0`$, the tube construction gives <a id="eq:deligne-leray"></a>
``` math
0\ne\kappa_{h,\mathbb Q}\in H^1(U,V_{\mathbb Q}),\qquad
 \operatorname{rk}V_{\mathbb Q}=213 .
 \tag{D5}
```
The primitive ambient space has rank $`44-2=42`$. The universal-hyperplane map is rationally injective; its pencil version detects the class on a Lefschetz pencil \[[56](#ref-PreprojectionLerayDD2026),[92](#ref-SchnellTube2009)\]. This is horizontal information about incompatible local trivializations, not a nonzero DD class on an individual fiber.

An integral qualification matters. Set $`L_C=H^2(C;\mathbb Z)`$, $`A_{\mathbb Z}=i^*H^2(J;\mathbb Z)`$ and $`V_{\mathbb Z}=A_{\mathbb Z}^{\perp}`$. For the source’s primitive ambient embedding in the unimodular surface lattice, restriction of the pairing gives <a id="eq:deligne-integral-comparison"></a>
``` math
L_C/A_{\mathbb Z}\simeq V_{\mathbb Z}^{\vee},\qquad
 [V_{\mathbb Z}^{\vee}:V_{\mathbb Z}]=2\cdot3^{23}.
 \tag{D6}
```
Thus the integral quotient is not the vanishing lattice itself. An integral trivialization torsor must retain its actual coefficient lattice. A rational edge does not by notation become a canonically normalized class in $`H^1(U,V_{\mathbb Z})`$; that requires a lattice comparison or explicitly declared denominator clearing. Nonzero rationalization proves non-torsion for an integral representative when supplied, but does not construct that lift. Schnell explicitly distinguishes the integral quotient and vanishing lattices \[[92](#ref-SchnellTube2009)\]. We retain rational nonvanishing, the family obstruction and the following lattice theorem, while qualifying the stronger integral identification in the abbreviated source formulation.

<a id="sec:deligne-local-global"></a>

## Local double traversal and a common global origin

The auxiliary surface has signature $`(67,169)`$. For the K3 Gram matrix $`Q`$ and polarization vector $`a`$, its ambient form is
``` math
3\begin{pmatrix}Q&Qa\\a^tQ&0\end{pmatrix}
       \simeq3\bigl(Q\oplus\langle-2\rangle\bigr).
```
Its Smith invariants are twenty-two 3s and one 6. The even orthogonal vanishing lattice has signature $`(64,149)`$ and discriminant group $`(\mathbb Z/3)^{22}\oplus\mathbb Z/6`$ \[[49](#ref-PreprojectionPencilLattice2026)\]. Its roots $`e_i^2=-2`$ generate it integrally and form a monodromy orbit. If all had divisibility two, every Gram entry would be even, forcing $`2^{213}\mid\det V_{\mathbb Z}`$; the determinant actually has 2-adic valuation one. Therefore every root has divisibility one.

For $`T_i(v)=v+(v,e_i)e_i`$, this implies <a id="eq:deligne-local"></a>
``` math
(T_i-I)V_{\mathbb Z}=\mathbb Z e_i,\qquad
 \lambda_i=a_i e_i\ (a_i\in\mathbb Z)
 \ \Longrightarrow\
 [\lambda_i]_{\rm local}=0,\quad(I+T_i)\lambda_i=0 .
 \tag{D7}
```
The local conclusion holds on $`V_{\mathbb Z}^{\vee}`$ as well: divisibility one gives $`V_{\mathbb Z}^{\vee}\cap\mathbb Qe_i=\mathbb Ze_i`$; primitivity gives $`(T_i-I)V_{\mathbb Z}^{\vee}=\mathbb Ze_i`$. The integral comparison qualification therefore does not undo the local root calculation. The selected torsor’s meridian must still be identified with that rational vanishing line.

The earlier isolated sign-line model had $`H^1(C_2,\mathbb Z_-)=\mathbb Z/2`$; this is not the answer for the full auxiliary lattice. In general, $`(v\mapsto Tv+a)^2`$ translates by $`(I+T)a`$, so invariant translations double, not vanish. It is the selected local root calculation, not double traversal alone, that removes the local component here \[[44](#ref-PreprojectionDeligneCutset2026)\].

For a simple global counterexample, let two free generators act linearly by the swap $`T(x,y)=(y,x)`$, with translations $`0`$ and $`(1,-1)`$. Each affine generator squares to the identity and can separately be conjugated integrally to $`T`$. A common origin would require both $`(T-I)b=0`$ and $`(T-I)b=(1,-1)`$, which is impossible. This illustrates, without replacing the geometric proof, why zero local components can coexist with a globally nonzero characteristic. The marking-dependent translations are not independent physical constants.

<a id="sec:deligne-explicit-pencil"></a>

## An explicit pencil, not a physical endpoint

Two integer $`3\times11`$ section matrices realize the auxiliary existence statement. The basis is the ten cubic K3 monomials and its weight-three coordinate, tensored with three elliptic sections. For $`C(u)=C_{\rm second}+uC_{\rm smooth}`$, nine product charts certify smoothness of the base locus modulo 101. All critical points lie in one dense chart, with algebra <a id="eq:deligne-pencil"></a>
``` math
A_{101}\simeq\mathbb F_{101}[u]/(f_{101}),\qquad
 \deg f_{101}=792,\qquad \gcd(f_{101},f'_{101})=1 .
 \tag{D8}
```
Product-minor and ratio-minor elimination and an independent rational-univariate computation give the same polynomial \[[40](#ref-PreprojectionExplicitPencil2026)\]. Equality of algebra length and eliminant degree makes $`u`$ separating; squarefreeness gives distinct geometric points, not 792 rational points over the finite field.

Together with the universal degree-792 discriminant and smooth member at infinity, good reduction gives 792 distinct characteristic-zero A1 fibers. Merely finding modular points would not suffice; the finite critical scheme, proper pencil and degree bound matter. The modular nodal anchor at $`u=0`$ also does not assert that the integer member is singular over $`\mathbb Q`$. This is an explicit auxiliary witness, not an upstream uniqueness rule or an eta9 physical path. This editorial review reads the recorded argument and arithmetic; it does not rerun the large elimination campaign.

<a id="sec:deligne-affine-connection"></a>

## Compress the representation, not the source obligations

For a specified integral lattice $`\Lambda`$ and cocycle $`\lambda(gh)=\lambda(g)+\rho(g)\lambda(h)`$, set <a id="eq:deligne-affine"></a>
``` math
\widetilde\rho(g)=
 \begin{pmatrix}\rho(g)&\lambda(g)\\0&1\end{pmatrix},
 \qquad
 0\to\Lambda\to\widetilde\Lambda\to\mathbb Z\to0 .
 \tag{D9}
```
Block multiplication proves the representation law. Changing one common origin gives a coboundary; splitting means vanishing of that class. This works for either correctly specified integral lattice, not only a rational basis \[[70](#ref-PreprojectionAffineGM2026)\].

On the auxiliary punctured pencil the rank is $`213+1=214`$. For a local A1 reflection put $`P_-=(I-T)/2`$. The convention $`\nabla=d-\tfrac12P_-\,dt/t`$ has monodromy $`T`$; after $`t=s^2`$, its monodromy is trivial on the local cover. The order-two root stack records the sign in its isotropy. This gives local regular boundary charts, not a global splitting; the usual parabolic correspondence requires the appropriate normal-crossing boundary data \[[4](#ref-BorneLaaroussi2021)\].

A regular-singular extension connection
``` math
\nabla_{\rm ext}=
 \begin{pmatrix}\nabla_{\rm GM}&\vartheta\\0&d\end{pmatrix}
```
can encode all marked meridian matrices and translations. This packaging does not evaluate $`\vartheta`$, supply an integral marking or normalize the differential-gerbe lift. A complex connection alone does not recover the period lattice. Affine homogenization transfers to eta9; the auxiliary ranks, 792 critical values and divisibility-one proof do not. Its application requires the actual rank-1509 source and comparison with its rank-1510 augmentation.

<a id="sec:deligne-zero-boundary"></a>

## What would prove an individual analytic zero?

The Euler sequence gives $`H^0(\mathbb P^{32},\Omega^1)=0`$. For one smooth irreducible divisor of degree $`d>0`$, the residue sequence also gives $`H^0(\Omega^1(\log\Delta))=0`$: the connecting map sends $`1`$ to $`dH`$. Neither is a vector bundle carrying the proposed nonconstant global lift. The value $`c_{32}(\Omega^1_{\mathbb P^{32}})=33`$ is not its zero count. The actual discriminant is singular; the smooth-boundary calculation tests a shortcut, not its resolved logarithmic bundle \[[44](#ref-PreprojectionDeligneCutset2026)\].

The target must keep the normalized gerbe, actual integral image and differential refinement. A quotient such as $`H^2(C,\mathcal O_C)/\operatorname{im}H^2(C,\mathbb Z)`$ is not automatically a Hausdorff complex torus. Standard intermediate-Jacobian Neron models concern polarized weight-minus-one variations \[[93](#ref-SchnellNeron2010)\]; they do not apply to this degree-two gerbe quotient just by renaming it a normal function. The filtered/derived comparison and representability argument must be supplied. Likewise an algebraic zero-locus theorem does not prove a nonempty zero \[[7](#ref-BrosnanPearlstein2009)\].

If a correctly typed extended group or torsor object, section and localized zero-section intersection are constructed, then <a id="eq:deligne-zero-degree"></a>
``` math
\deg Z_{\rm interior}
       =\deg Z_{\rm total}-\deg Z_{\rm boundary}.
 \tag{D10}
```
Positive interior degree forces nonempty support under those intersection hypotheses; it is not obtained from the diagnostic 33. An intrinsic construction may retain nonzero global characteristic and boundary components. Demanding that every class vanish would unnecessarily force the different global-vector route.

The resulting division of work is coherent: the auxiliary family explains why local and global repair differ; the physical eta9 compiler supplies the correct carrier for selected calculation; a normalized analytic comparison, certified global transport and period decision remain necessary for that endpoint. Existing finite-quotient and small-chart results are retained. This synthesis neither sets $`\beta_C=0`$, supplies $`b_C`$, nor reopens established hidden-carrier existence at its separate tier.

<a id="sec:graphs"></a>

# Higher repair jets and graph shadows

The operator is only the quadratic shadow of nonlinear repair. Higher derivatives of the same cost provide its formal interaction tensors.

Let $`E`$ and $`F`$ be finite-dimensional inner-product spaces, let $`\Phi:E\to F`$, and allow a positive residual metric field $`W(a)`$. At a background $`a_*`$, write
``` math
R_m=D^m\Phi(a_*),
\qquad
W_m=D^mW(a_*),
\qquad
V_n=D^n\mathcal{C}(a_*),
```
where
``` math
\mathcal{C}(a)=\frac12\left\langle \Phi(a),\,W(a)\Phi(a) \right\rangle.
```

<div id="thm:repair-jet" class="theorem">

**Theorem 14** (Complete repair-jet formula). *For every ordered three-color partition $`[n]=A\sqcup B\sqcup C`$, preserving the original argument order within each block, <a id="eq:three-color-jet"></a>
``` math
\begin{equation}
V_n(v_1,\ldots,v_n)
=\frac12\sum_{A\sqcup B\sqcup C=[n]}
\left\langle R_{|A|}(v_A),\,W_{|B|}(v_B)R_{|C|}(v_C) \right\rangle.

\end{equation}
```
At a zero-defect background,
``` math
V_2(v,w)=\left\langle R_1(v),\,W_0R_1(w) \right\rangle.
```
If $`W`$ is constant and $`\Phi`$ is polynomial of degree $`r`$, then $`V_n=0`$ for $`n>2r`$.*

</div>

<div class="proof">

*Proof.* Apply the multivariable Leibniz rule to the three factors $`\Phi,W,\Phi`$. Each derivative label is assigned exactly once to the left residual, metric, or right residual. Summing over all assignments gives [(13.1)](#eq:three-color-jet). If $`R_0=0`$, the terms with an empty left or right residual block vanish at order two. Polynomial termination is immediate from the maximum derivative order of the two residual factors. ◻

</div>

For the Maurer–Cartan residual $`F(a)=da+a^2`$ with constant metric, the repair cost therefore has only quadratic, cubic, and quartic vertices. They are not independent knobs: they are derivatives of one residual and one metric.

Once the reduced inverse $`G`$ of $`V_2`$ is declared, Wick contraction organizes the formal coefficients by graphs \[[100](#ref-Wick1950)\]. The modal diagrammatics paper proves this graph expansion and its compatible projection theorem \[[85](#ref-MTTDiagrammatics2026)\]. The present theorem adds the missing upstream arrow:
``` math
(\Phi,W,a_*)
\longmapsto
\bigl(V_2,G,\{V_n\}_{n\geq3}\bigr)
\longmapsto
\text{formal repair graphs}.
```

This explains why Gaussian and graph structures recur. Every sufficiently smooth local repair process has a quadratic tangent shadow, and every formal quadratic expansion admits Wick organization. What is universal is the grammar. A physical Feynman rule additionally needs a signed action, grading, gauge complex, state, causal prescription, and renormalization.

<a id="sec:action-boundary"></a>

# Why repair is not automatically action

This section is not a caveat added after the fact. It is a theorem-level separation. Without it, the preceding construction would overclaim exactly where it becomes most physically interesting.

## The variational-anchor test

Let $`E,F`$ be finite-dimensional real Hilbert spaces and $`\Phi:E\to F`$. A constant variational anchor is a map $`A:F\to E^*`$ defining the one-form
``` math
\alpha_a(v)=(A\Phi(a))(v).
```

<div id="thm:helmholtz" class="theorem">

**Theorem 15** (Finite Helmholtz gate). *On a star-shaped domain, a scalar functional $`S_{\mathrm{var}}`$ with $`\mathrm{d}S_{\mathrm{var}}=\alpha`$ exists if and only if $`\alpha`$ is closed, equivalently <a id="eq:helmholtz"></a>
``` math
\begin{equation}
D(A\Phi)(a)=D(A\Phi)(a)^{T}

\end{equation}
```
for every $`a`$. When it exists, one reconstruction is <a id="eq:radial-action"></a>
``` math
\begin{equation}
S_{\mathrm{var}}(a)=S_{\mathrm{var}}(0)
+\int_0^1\alpha_{ta}(a)\,\mathrm{d}t.

\end{equation}
```*

</div>

<div class="proof">

*Proof.* Exact one-forms are closed. Conversely, [(14.2)](#eq:radial-action) is the Poincare radial homotopy on a star-shaped domain; differentiation and $`\mathrm{d}\alpha=0`$ give $`\mathrm{d}S_{\mathrm{var}}=\alpha`$. The coordinate form of closedness is [(14.1)](#eq:helmholtz). ◻

</div>

In local field theory the same question becomes the graded formal-adjoint Helmholtz problem on jet bundles, with boundary terms and operator domains retained explicitly \[[97](#ref-Voronov2003)\]. A positive metric on residual space does not supply this anchor.

## The universal first-order lift

Even when a direct anchor is absent, introduce a multiplier $`\lambda\in F`$ and define <a id="eq:multiplier-action"></a>
``` math
\begin{equation}
S_{\mathrm{mult}}(a,\lambda)=\left\langle \lambda,\,\Phi(a) \right\rangle.

\end{equation}
```

<div id="thm:multiplier" class="theorem">

**Theorem 16** (Multiplier lift and normal square). *Every exact closure state $`a_*`$ gives a lifted critical point $`(a_*,0)`$. If $`J=D\Phi(a_*)`$, the Hessian is <a id="eq:multiplier-square"></a>
``` math
\begin{equation}
\mathcal{D}_J=
\begin{bmatrix}
0&J^{\dagger}\\
J&0
\end{bmatrix},
\qquad
\mathcal{D}_J^2=
\begin{bmatrix}
J^{\dagger}J&0\\
0&JJ^{\dagger}
\end{bmatrix}.

\end{equation}
```
Moreover,
``` math
\ker\mathcal{D}_J=\ker J\oplus\ker J^{\dagger}.
```*

</div>

<div class="proof">

*Proof.* Varying [(14.3)](#eq:multiplier-action) gives $`\Phi(a)=0`$ and $`D\Phi(a)^{\dagger}\lambda=0`$. Differentiating again at $`(a_*,0)`$ gives the off-diagonal block operator. Direct multiplication gives its square and kernel. ◻

</div>

The multiplier lift is a genuine first-order square root of the repair normal operator. It does not decide whether the multiplier is an ordinary field, response field, antifield, or unphysical auxiliary variable. That typing belongs to a later physical construction, such as a selected BV complex \[[89](#ref-PTVV2011)\].

## Information erased by the square

<div id="prop:square-no-go" class="proposition">

**Proposition 17** (Normal-square nonselection). *The positive operator $`J^{\dagger}J`$ does not determine the sign or phase of $`J`$, the signed action Hessian, a causal inverse, or the first-order response. In particular,
``` math
J_+=\operatorname{diag}(2,3),
\qquad
J_- =\operatorname{diag}(-2,3)
```
have the same normal square $`\operatorname{diag}(4,9)`$, but their inverse responses differ in the sign of the first channel.*

</div>

If a signed self-adjoint action Hessian $`H_{\mathrm{var}}`$ is identified with $`J`$, then the repair Hessian is $`H_{\mathrm{var}}^2`$ in the simplest equal-metric case. Squaring erases the Morse index. A saddle direction of the physical action becomes a positive repair direction.

The interaction vertices also differ. If
``` math
S_{\mathrm{var}}(x)=\frac m2x^2+\frac g6x^3,
\qquad
\Phi(x)=S_{\mathrm{var}}'(x)=mx+\frac g2x^2,
```
then
``` math
S_{\mathrm{rep}}(x)=\frac12\Phi(x)^2
=\frac{m^2}{2}x^2+\frac{mg}{2}x^3+\frac{g^2}{8}x^4.
```
The signed-action rows $`(V_2,V_3,V_4)=(m,g,0)`$ become the repair rows $`(m^2,3mg,3g^2)`$. Repair graphs are therefore not physical Feynman graphs unless a separate theorem identifies the physical perturbative datum with the repair functional.

## When a signed action does exist

Let $`\mathcal{A}`$ be a differential graded associative algebra with a degree-three cyclic trace $`\tau`$ satisfying
``` math
\tau(dx)=0,
\qquad
\tau(xy)=(-1)^{|x||y|}\tau(yx).
```
For $`a\in\mathcal{A}^1`$, define <a id="eq:mc-action"></a>
``` math
\begin{equation}
S_{\mathrm{MC}}(a)=\frac12\tau(a\,da)+\frac13\tau(a^3).

\end{equation}
```

<div id="thm:cyclic-action" class="theorem">

**Theorem 18** (Cyclic Maurer–Cartan action). *For every degree-one variation $`u`$, <a id="eq:mc-variation"></a>
``` math
\begin{equation}
DS_{\mathrm{MC}}(a)[u]=\tau\bigl(u(da+a^2)\bigr).

\end{equation}
```
If the pairing between degrees one and two is nondegenerate, the critical locus is exactly the Maurer–Cartan locus. The action is infinitesimally gauge invariant under $`\delta_\epsilon a=d\epsilon+[a,\epsilon]`$. It descends through even projective overlaps because the scalar cocycle cancels under conjugation and the cyclic trace is conjugation invariant.*

</div>

<div class="proof">

*Proof.* Differentiate the quadratic term. The Stokes identity moves $`d`$ from the variation to $`a`$, making the two contributions equal. Cyclicity makes the three cubic contributions equal. This gives [(14.6)](#eq:mc-variation). Pairing a gauge variation with the residual and integrating by parts yields the Bianchi identity. On overlaps, each monomial is conjugated by the same even transition, and the trace removes that conjugation. ◻

</div>

On a compact complex threefold with holomorphic volume form $`\Omega`$, the candidate trace is
``` math
\tau(x)=\int_X\Omega\wedge\mathop{\mathrm{Str}}(x),
```
and [(14.5)](#eq:mc-action) becomes holomorphic Chern–Simons theory \[[102](#ref-Witten1992),[11](#ref-Costello2004)\]. This supplies a signed action for the integrability lane. It does not automatically supply nondegenerate cyclic pairings for the HYM, balanced, anomaly, coframe, and Lorentzian lanes.

<a id="sec:string-repair"></a>

# From anomaly data to a constrained repair problem

There is a useful intermediate answer to the action question. The anomaly equation need not be an unrelated extra row appended to a bundle complex. It can help define the complex itself. Three existing source results make this precise: a string-algebroid constructor, a Bott–Chern lift of bundle deformations, and a moment-map interpretation of the remaining equations \[[63](#ref-PreprojectionStringConstructor2026),[57](#ref-PreprojectionBCLift2026),[78](#ref-PreprojectionCalabiRoles2026)\]. Their order matters. Constructing the complex does not solve its moment-map equations, and solving a form equation over real or complex coefficients does not select an integral flux sector.

<a id="sec:string-constructor"></a>

## The rank-102 carrier acquires structure

Let $`P`$ be the holomorphic product principal bundle for the tangent, visible and projective hidden factors, and let $`c`$ be a specified nondegenerate invariant bilinear pairing on its Lie algebra. Given a compatible connection $`\theta`$ and a form $`H\in\Omega^{3,0}\oplus\Omega^{2,1}`$ satisfying <a id="eq:string-anomaly"></a>
``` math
F_\theta^{0,2}=0,\qquad dH+c(F_\theta\wedge F_\theta)=0,
 \tag{S1}
```
the standard string-algebroid construction supplies the holomorphic Courant structure, including its anchor, pairing and bracket \[[15](#ref-GarciaRubioTiplerString2018)\]. It fits into
``` math
0\longrightarrow T^*X\longrightarrow Q\longrightarrow A_P
 \longrightarrow0,\qquad
 0\longrightarrow\operatorname{ad}P\longrightarrow A_P\longrightarrow TX
 \longrightarrow0.
```
Its smooth splitting has complex rank $`3+8+8+80+3=102`$. The finite central quotient of the hidden group leaves its rank-80 adjoint honest. It does not trivialize the hidden fundamental gerbe. Thus rank matching identifies the carrier type; the anomaly triple supplies its operations. Once that triple is given, a bracket is not another free choice.

The q79 promotion uses more than an invariant-form computation. The full real map $`H^{2,2}_{BC}(X)\to H^4_{\rm dR}(X;\mathbb R)`$ is injective on the specified q79 geometry. For supplied holomorphic product bundles with the required total characteristic cancellation, choose Chern connections. Their real, closed, pure-type form $`\Xi=c(F_\theta\wedge F_\theta)`$ is de Rham exact. Consequently one may write, in the source’s convention, <a id="eq:string-bc-primitive"></a>
``` math
\Xi=2i\partial\bar\partial\tau,\qquad
 H=2i\partial\tau,\qquad dH=-\Xi .
 \tag{S2}
```
The sign follows from $`\bar\partial\partial=-\partial\bar\partial`$. This is a conditional existence construction for the complex anomaly data, not a numerical solution of the HYM equations. Changing the primitive can change the string extension class. Nor is this complex truncated form automatically the real torsion $`H_{\mathbb R}=d^c\omega`$: reality, trace coefficients, integral refinements and the tangent-connection convention must still match. Existing existential hidden-bundle/HYM results are not reopened by these additional requirements on a common physical source.

A small exact witness checks the mechanism, not the continuum existence premises. Take $`\partial\tau=h`$, $`\bar\partial\tau=k`$, $`\partial k=v`$, $`\bar\partial h=-v`$, with all further maps zero. Three closed curvature labels with squares $`2v`$, weighted by $`(3/2,-1/2,-1/2)`$, give $`\Xi=v`$. Then $`H=h`$ solves $`dH+\Xi=0`$. This rational form complex verifies the transgression sign and product-gauge accounting; it is not a selected curvature table.

<a id="sec:string-mc-lift"></a>

## What the Bott–Chern lift actually lifts

The form lane remains visible in the deformation algebra. Write $`\mathfrak g^k=\Omega^{0,k}(\operatorname{ad}P)`$ and $`\mathfrak F^k=\bigoplus_{j=0}^k\Omega^{j+2,k-j}`$, omitting types outside the dimension of $`X`$. In nonnegative degrees the string differential graded Lie algebra $`\mathfrak L_Q`$ is an extension of $`\mathfrak g`$ by this abelian form complex. In the constructor’s convention,
``` math
d_Q(a,b)=\bigl(\bar\partial_\theta a,
             db-2c(\partial_\theta a\wedge F_\theta)\bigr).
```
The bracket also has a quadratic form component. In particular, for a bundle Maurer–Cartan solution $`\bar\partial_\theta a+\tfrac12[a,a]=0`$, define <a id="eq:string-deformation"></a>
``` math
\Delta(a)=2c(\partial_\theta a\wedge F_\theta)
                 +c(\partial_\theta a\wedge\partial_\theta a).
 \tag{S3}
```
The full equation is $`db=\Delta(a)`$, and the deformed anomaly triple is $`(\theta+a,H-b)`$, not $`(\theta+a,H+b)`$. On the fixed smooth bundle, $`\Delta(a)`$ is closed, pure $`(2,2)`$ and de Rham exact. Complexifying the full q79 Bott–Chern injectivity result gives $`\Delta(a)=2i\partial\bar\partial\tau_a`$; hence $`b=-2i\partial\tau_a`$ solves it exactly. The connection $`\theta+a`$ need not be the Chern connection of the old Hermitian metric.

An auxiliary Hermitian elliptic solution operator $`\mathcal K_{BC}`$ can select a primitive on this exact-form subspace. It defines a section of Maurer–Cartan *sets*, <a id="eq:string-mc-section"></a>
``` math
s_{\mathcal K}(a)=(a,\mathcal K_{BC}\Delta(a)),\qquad
 \pi s_{\mathcal K}(a)=a.
 \tag{S4}
```
For each $`a`$, its unquotiented fiber is affine over the closed degree-one form lane. The auxiliary metric chooses a representative, not a physical flux. The section is generally nonlinear, and gauge-equivariance, integral refinement or an $`L_\infty`$ equivalence do not follow from $`\pi s=1`$. The representable product-adjoint subcomplex embeds as a Lie dg algebra in the commutator algebra of cohesive endomorphisms. It is not an associative dg subalgebra: traceless matrices are closed under commutators, but $`E_{12}E_{21}=E_{11}`$ has nonzero trace. Arbitrary off-diagonal or higher cohesive deformations are not covered by this lift.

The finite source example makes the distinction tangible. In degree one use $`(e,b,z)`$, in degree two $`(c,v)`$, and set
``` math
de=c-2v,\quad db=v,\quad dz=0,\quad [e,e]=2c-2v,
```
with all other brackets and degree-two differentials zero. Its Maurer–Cartan residual at $`xe+yb+\lambda z`$ is
``` math
(x+x^2)c+(y-2x-x^2)v.
```
Thus $`s(x)=(x,2x+x^2,0)`$ lifts precisely the two base roots $`x=0,-1`$, and $`\lambda z`$ remains free. The polynomial extension obeys $`s(2)-2s(1)=2b`$, so it is not a linear splitting. A source section has been constructed; uniqueness of a complete physical deformation has not.

<a id="sec:string-calabi"></a>

## One moment map, with distinct volume-form roles

On a compact real form, the integrable positive horizontal-lift space has the Calabi moment-map description. For fixed positive volume $`\mu`$, put $`f_\omega=\tfrac12\log((\omega^n/n!)/\mu)`$. Its zero locus consists of
``` math
F_\theta\wedge\omega^{n-1}=0,\qquad
 d(e^{-\ell f_\omega}\omega^{n-1})=0,
```
together with the integrability equations $`F^{0,2}=0`$ and $`dd^c\omega+c(F\wedge F)=0`$. For $`n=3`$, $`\ell=1`$, and the holomorphic volume convention, $`e^{-f_\omega}=\|\Omega_{\rm hol}\|_\omega`$. This recovers the Hull–Strominger equations \[[16](#ref-GarciaRubioTiplerGauge2020)\]. For the MTT product group, the three HYM rows and the balanced row are components of one moment map; the integrability and anomaly equations instead define its configuration stratum. Matching the selected physical trace and real torsion conventions is required for this interpretation.

The normalization row has a different role again. If $`\mu_{\Omega_{\rm hol}}`$ is the positive volume of the holomorphic form, define <a id="eq:string-unit-volume"></a>
``` math
\Omega_{\rm unit}=e^{f_\omega}\Omega_{\rm hol},\qquad
 \mu_{\Omega_{\rm unit}}
 =e^{2f_\omega}\mu_{\Omega_{\rm hol}}=\omega^3/3!.
 \tag{S5}
```
This is a coordinate identity. In general $`d\Omega_{\rm unit}=e^{f_\omega}df_\omega\wedge\Omega_{\rm hol}\ne0`$. Requiring the same form to be both holomorphic and unit normalized adds a constant-norm restriction. The conformally balanced equation must use $`\Omega_{\rm hol}`$; replacing it by the unit representative would wrongly force $`d\omega^2=0`$. Thus the two uses of the symbol $`\Omega`$ in an ambient residual compiler must be separated before physical use.

<a id="sec:string-constrained-hessian"></a>

## Restrict the Hessian, not the ambient proof

Suppose an actual stratum inclusion $`\iota:\mathcal Z\to\mathcal C`$ implements the constructor, normalization chart and same-complex identification just described. At an exact solution, let $`j=D\iota`$. If $`\mathcal A\circ\iota=\mathcal N\circ\iota=0`$, then <a id="eq:string-restricted-gram"></a>
``` math
D\mathcal A\,j=D\mathcal N\,j=0,\qquad
 \operatorname{Hess}(\mathcal{C}\circ\iota)
       =j^\dagger D\Phi^\dagger W D\Phi j .
 \tag{S6}
```
Here $`W`$ is any chosen positive residual metric. All terms involving the vanished rows, including cross terms, vanish on this tangent space. The proof is the chain rule at $`D\mathcal{C}=0`$, not cancellation of positive terms in the ambient Hessian. The normal and obstruction complex is still needed. Gauge/diffeomorphism slices concern the quotient analysis; they are not additional physical residual equations.

For example, take an ambient $`\mathbb R^{11}`$ with coordinates $`(\phi,a,\mu_1,\ldots,\mu_4,n,g_1,\ldots,g_4)`$. Let $`J=(I_7\ 0)`$. Its Euclidean Gram matrix has rank seven. Inclusion of $`(\mu_1,\ldots,\mu_4,g_1,\ldots,g_4)`$, setting $`\phi=a=n=0`$, pulls it back to $`\operatorname{diag}(I_4,0_4)`$, of rank four. The three removed directions are transverse, not three newly discovered physical gauge modes. This conditional restriction does not contradict the ambient 25-block support in [19](#sec:q79), and is not proof of a reducing or isometric spectral intertwiner. Without the inclusion and convention match, deleting the anomaly row remains unjustified.

<a id="sec:string-positivity"></a>

## The action bridge and its positivity boundary

With convention $`d\langle\boldsymbol\mu,\xi\rangle
=\iota_{\rho_\xi}\varpi`$ and $`g(u,v)=\varpi(u,Iv)`$, one has $`\operatorname{grad}_g\langle\boldsymbol\mu,\xi\rangle=I\rho_\xi`$ where the metric is nondegenerate. This ties the moment-map components to infinitesimal complexified gauge motion. The rational witness on $`\mathbb R^4_x\oplus\mathbb R^4_y`$ has standard $`\varpi,I`$, $`g=I_8`$, $`\rho_i=-\partial_{y_i}`$ and $`\mu_i=x_i`$. Its orbit Jacobian is $`I_4`$. It illustrates a variational anchor but does not establish positivity in the geometric moduli problem.

In particular, the cited Calabi construction is generally *pseudo-Kahler*, possibly degenerate, not automatically a positive repair metric. A positive horizontal lift means that its underlying Hermitian form is positive; it does not give positivity of every field-space metric. The anomaly pairing has signed factor weights. Nondegeneracy, positive directions, convexity and coercive estimates need their own hypotheses; at degeneracy an inverse-metric gradient is not available. Neither a local orbit-potential argument nor the finite positive witness establishes global minimization or a Lorentzian physical action.

The later cyclic-cotangent result is already incorporated in the action discussion: the uncompleted string form lane does not automatically inherit a nondegenerate cyclic trace, whereas a shifted cotangent completion supplies dual variables. Shared-line compatibility on the neutral product-adjoint sector likewise does not identify every fundamental charged field. These three imports therefore remove independent bracket and form-lift searches on their stated domain, organize the residual roles, and feed the existing BV construction. They do not select the common physical endpoint, the remaining flux data or the four-dimensional action.

<a id="sec:bv-reduction"></a>

# From a cotangent lift to a four-dimensional BV theory

The action boundary has a constructive continuation. A multiplier pairs an equation with a dual variable; Batalin–Vilkovisky (BV) geometry organizes fields, ghosts and antifields with an odd symplectic pairing. Antifields are dual bookkeeping variables for the gauge equations, not additional observed particles. With consistent ghost degrees, the classical master equation $`\{S,S\}=0`$ expresses compatibility of the action and gauge differential. A volume element, integration prescription and quantum master equation are further data \[[94](#ref-SchwarzBV1992)\]. The following two source results explain what this construction preserves under reduction \[[36](#ref-PreprojectionCotangentReduction2026),[54](#ref-PreprojectionOrientationBV2026)\].

<a id="sec:bv-cotangent-retract"></a>

## Retain fields and their correct duals together

Let $`(L,d_L)`$ retract onto $`(H,d_H)`$ by cochain maps $`p,i`$ and a degree-minus-one map $`h`$, with
``` math
pi=1,\qquad d_Lh+hd_L=1-ip,\qquad h^2=ph=hi=0.
```
Assume finite-dimensional complexes, or locally perfect complexes with a specified density-valued dual and nondegenerate evaluation. A functional analytic realization must additionally specify domains and continuous duals. Write $`p^!,i^!`$ for the graded density transposes. In the cyclic DGLA convention used by the internal source, the cotangent complexes and maps are <a id="eq:bv-cotangent-lift"></a>
``` math
\begin{align}
 \widehat L&=L\oplus L^![-3],&
 \widehat H&=H\oplus H^![-3], \notag\\
 \widehat i&=i\oplus p^!,&
 \widehat p&=p\oplus i^!.

\end{align}
```
The suspension to field coordinates gives the degree-minus-one BV pairing; the bracket notation in [(16.1)](#eq:bv-cotangent-lift) is not itself a spacetime dimension. Transpose the homotopy with the same graded convention. For the ordinary block-matrix check, the differential and homotopy are
``` math
\widehat d=\operatorname{diag}(d_L,-d_L^T),\qquad
 \widehat h=\operatorname{diag}(h,-h^T).
```
Then
``` math
\widehat p\widehat i=1,\qquad
 \widehat d\widehat h+\widehat h\widehat d
   =1-\widehat i\widehat p,\qquad
 \widehat i^*\omega_L=\omega_H .
```
The pairing identity follows from $`(p^!\eta)(iy)=\eta(piy)=\eta(y)`$. Thus it is the *inclusion of the retained field–dual sector*, not the projection on the entire upper space, that preserves the nondegenerate pairing.

For example, retain $`r_1,r_2`$ from a complex with basis $`(r_1,r_2,u,v)`$, $`du=v`$, and $`h(v)=u`$. The cotangent lift has eight coordinates above and four below. A discarded pair $`u,u^*`$ has pairing one above and zero after projection. This elementary example explains why deleting modes is not automatically a symplectic equivalence. Restricting to the retained symplectic sector is exact; integrating the complement instead requires a suitable BV pushforward. Such effective-action constructions are established mathematics \[[10](#ref-CattaneoMnev2008)\]; the existing downstream q79 results apply after their four-dimensional BV complex and compatible split have been supplied.

A cochain contraction alone does not transport an arbitrary nonlinear action. If the retained nonlinear maps obey $`Q_L i=iQ_H`$, then
``` math
S_L(\widehat i(x,\eta))
 =\langle p^!\eta,Q_L(ix)\rangle
 =\langle\eta,Q_H(x)\rangle .
```
For a BV interpretation $`Q`$ must have the appropriate degree and satisfy $`Q^2=0`$; an arbitrary residual only defines a multiplier action. With non-strict transfer, all required higher brackets and the compatible cyclic map must be retained. Neither a bare projection nor a truncated residual proves that action identity.

<a id="sec:bv-zero-section"></a>

## Why the field-only action cannot be obtained by relabeling

The internal multiplier has $`S_{\mathrm{cot}}(x,0)=0`$. A supplied four-dimensional BV theory generally has
``` math
S_{\mathrm{BV}}(z,z^*)=S_0(z)+\sum_i z_i^*Q^i(z),
 \qquad S_{\mathrm{BV}}(z,0)=S_0(z)\not\equiv0.
```
Consequently a zero-section-preserving pullback cannot identify these actions without a field-only upper term that reduces to $`S_0`$. This is a restricted obstruction, not a theorem against every canonical transformation: a transformation mixing fields and antifields would need its own generating data and proof.

The cyclic integrability action in the preceding section supplies one signed field-only functional. It is not thereby the complete Standard Model action on a Lorentzian four-manifold. In particular, matching the abstract cotangent degree does not identify internal adjoint/form fields with gauge potentials, charged fermions, ghosts and the Higgs. Their representations, density, real structure, statistics and operator domains must be carried by the same reduction.

<a id="sec:bv-orientation-profile"></a>

## The exact unit–orientation construction

There is nevertheless a simple exact reduction mechanism. Use the rational q79 algebra of Section [11.3](#sec:q79-hirsch-model), and let $`\nu=utv`$ be its degree-six top class, with $`\tau(\nu)=1`$. The two-dimensional subalgebra
``` math
R=\operatorname{span}\{1,\nu\},\qquad
 1\nu=\nu1=\nu,\qquad \nu^2=0
```
has nondegenerate cyclic pairing
``` math
B_R=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```
These are two complementary *internal profiles*, not two physical fields or two universes. The raw topological trace has $`\tau(1)=0`$. A normalized density is therefore essential for a field-only term: $`\tau(\nu S_0)=S_0`$. Choosing an algebraic map $`\star1=\nu,\star\nu=1`$ gives $`B_R\star=I_2`$, but does not select the physical Hodge star or volume. For a Riemannian metric with volume $`V`$ and $`\nu=\mathrm{vol}/V`$, instead $`\star1=V\nu`$, $`\star\nu=1/V`$; the pairing matrix is $`\operatorname{diag}(V,1/V)`$. Topological normalization does not determine $`V`$.

Now supply an antifield-linear classical BV action with $`Q^2=0`$ and $`Q(S_0)=0`$, and assign profiles
``` math
z_i\longmapsto z_i\otimes1,\qquad
 z_i^*\longmapsto z_i^*\otimes\nu .
```
Declare the degree-minus-six fiber-integration shift, as well as the field/ghost gradings. Then both the action and odd pairing reduce exactly: <a id="eq:bv-orientation-action"></a><a id="eq:bv-orientation-pairing"></a>
``` math
\begin{align}
 \tau\!\left(\nu S_0(z\otimes1)
       +\sum_i(z_i^*\otimes\nu)Q^i(z\otimes1)\right)
   &=S_{\mathrm{BV}}(z,z^*), \\
 \omega_{\mathrm{red}}(z\otimes1,z^*\otimes\nu)
   &=\omega_4(z,z^*).
\end{align}
```
Without the degree shift these equations establish coefficient agreement, not agreement of BV degrees. The restriction to antifield-linear actions also matters: a term with two such antifield profiles would contain $`\nu^2=0`$. General open gauge algebras require additional structure.

A small example has even fields $`x,z`$, odd ghost $`c`$, and $`Qx=c,\ Qc=Qz=0`$. Choose
``` math
S_0(z)=\tfrac12z^2+\tfrac13z^3,\qquad
 S_{\mathrm{BV}}=S_0+x^*c .
```
Here $`Q^2=0`$ and $`Q(S_0)=0`$, so the classical master equation holds. Both terms return unchanged under [(16.2)](#eq:bv-orientation-action). The ghost is a Grassmann variable, not a freely substituted ordinary number; rational coefficient checks are not a replacement for that grading.

The construction has the precise direction $`\mathrm{Red}\circ\mathrm{Lift}=1`$. It reconstructs a theory already specified below and demonstrates that the reduction rules can fit together. It does not prove that the selected upper MTT source is this lift, or derive the chosen coefficients of $`S_0`$.

<a id="sec:bv-mode-completeness"></a>

## A consistent sector is not all low-energy modes

Tensoring the full internal contraction by an external cochain complex $`(E,d_E)`$ is exact. The total differential and homotopy are
``` math
D(e\otimes a)=d_Ee\otimes a+(-1)^{|e|}e\otimes d_Aa,\qquad
 K(e\otimes a)=(-1)^{|e|}e\otimes h(a).
```
With $`I=1\otimes i`$, $`P=1\otimes p`$, the signs cancel the mixed terms and give $`DK+KD=1-IP`$ and the normalized side conditions. For the archived three-state external example this is a $`288`$-to-$`264`$ contraction, retaining all $`88`$ internal cohomology profiles.

By contrast, the orientation choice keeps only two of them. The cyclic pairing splits
``` math
H(A)=R\oplus R^\perp,\qquad \dim R^\perp=86,
```
and its restriction to $`R^\perp`$ remains nondegenerate. These classes cannot be contracted away by the bare topology differential. Nor need $`R^\perp`$ be an ideal: the degree-one class $`v`$ and degree-five class $`ut`$ lie in the complement but $`v(ut)=-\nu`$. Thus the two-profile projection is not an algebra quotient of the full cohomology.

A consistent classical restriction is still possible when the full Hamiltonian vector field is tangent to the retained symplectic sector. Cyclicity, orthogonality and preservation by all source operations are sufficient for the usual cyclic construction; a newly added field-only term must satisfy the same tangency condition. This is stronger than having a subalgebra. It is weaker than proving that the discarded modes are absent or massive. A physical bundle/flux/Hessian operator would have to constrain or lift the extra profiles and certify the relevant energy scale. The number $`86`$ counts bare rational cohomology classes, not 86 predicted particles.

<a id="sec:bv-euler-lifting"></a>

## The topology-only lifting question is already decided

A stronger follow-on theorem sharpens the preceding boundary \[[64](#ref-PreprojectionTopologyLifting2026)\]. On the *unchanged graded* 88-dimensional carrier,
``` math
\chi(H)=1-1+21-42+21-1+1=0,\qquad
 \chi(R)=1+1=2.
```
Euler characteristic is invariant under replacing a finite cochain complex by its cohomology. Hence no degree-one square-zero differential on this carrier can leave exactly $`R`$ as cohomology. If it preserves $`H=R\oplus R^\perp`$ and is zero on $`R`$, then
``` math
\chi(R^\perp)=-2,\qquad
 \dim H(R^\perp,d_{\mathrm{eff}})\geq2.
```
Thus at most $`84`$ of the $`86`$ complement profiles can be lifted within this specified cochain model. This is not an unsolved numerical search.

The bound is attained, including cyclic compatibility. Choose rational Poincare-dual bases $`b_i,b_i^\vee`$ in degrees two and four and symplectic pairs $`w_i,z_i`$ in degree three, $`0\leq i\leq20`$. Set $`\langle b_i,b_j^\vee\rangle=\langle w_i,z_j\rangle=\delta_{ij}`$; let $`c_1=v`$, $`c_5=ut`$, so $`\langle c_1,c_5\rangle=-1`$ in the present orientation convention. Define the only nonzero arrows by
``` math
\begin{align*}
 d_{\mathrm{eff}}c_1&=b_0,&
 d_{\mathrm{eff}}b_i&=w_{i-1}\quad(1\leq i\leq20),\\
 d_{\mathrm{eff}}z_j&=-b_{j+1}^\vee\quad(0\leq j\leq19),&
 d_{\mathrm{eff}}b_0^\vee&=-c_5 .
\end{align*}
```
Each image has zero outgoing differential. The paired arrows give $`\langle da,b\rangle+(-1)^{|a|}\langle a,db\rangle=0`$. The degreewise differential ranks and cohomology ranks are respectively
``` math
(0,1,20,20,1,0,0),\qquad (1,0,0,2,0,0,1).
```
Declaring this adapted basis orthonormal yields $`\Delta_{\mathrm{aux}}=d^\dagger d+dd^\dagger`$ with four zero eigenvalues and $`84`$ eigenvalues equal to one. The extra survivors are $`w_{20},z_{20}`$. This is a cyclic cochain witness; it is not asserted to be a derivation of the original cup product. The metric and unit gap are auxiliary choices, not an HYM metric or a physical mass prediction.

This theorem rules out only the unchanged-carrier differential route. Bundle-valued coefficients, a larger BV complex, a derived gauge quotient, or an independently sourced noncochain mass Hessian change its premises. It does not predict two extra particles. Nor is the topology count $`88`$ the $`8+80`$ gauge-adjoint fiber count, despite the numerical coincidence. The rank-102 deformation block and the index-bearing matter complex must remain separately typed.

<a id="sec:bv-physical-bridge"></a>

## Where physical representations must enter

If a group acts trivially on the topology factor, then
``` math
(V\otimes A)_\chi=V_\chi\otimes A.
```
Tensoring changes multiplicities, not character support. This elementary obstruction does not identify the shared differential line with hypercharge, and does not say that every adjoint is neutral under every subgroup. An adjoint of a larger group can acquire nonzero weights on restriction. The no-go concerns a *specified action that is trivial on the source*. Charged/chiral modes may instead enter through bundle-valued cohomology, off-diagonal Hom sectors or an index-bearing Dirac complex.

The selected physical comparison must therefore supply one compatible chain: an externalized source and field-only action; its charged fields and duals; density, degree and real-structure maps; a BV-compatible low-energy contraction; Lorentzian gauge-fixed domains; and, for a quantum claim, the measure, integration cycle and master-equation transport. Sections [11.2](#sec:morita-metric-boundary) and [11.5](#sec:morita-compiler-range) still govern the global pairing and normalization. The exact two-profile construction removes the need to invent abstract product reduction. It neither replaces those physical inputs nor reopens the accepted downstream BV results at their declared scope.

<a id="sec:matter-index-theta"></a>

# From background repair to a chiral matter test

The preceding topology obstruction makes bundle-valued matter a natural next construction, but a background deformation and a particle field do not have the same job. Four source results connect the first-order index, associated representation, spectral localization and mirror test \[[39](#ref-PreprojectionIndexFirst2026),[38](#ref-PreprojectionMatterCompiler2026),[61](#ref-PreprojectionMatterTheta2026),[53](#ref-PreprojectionBHTLocalization2026)\]. Their contribution here is an ordered calculation, not a new derivation of the already-established finite Standard Model representation.

<a id="sec:matter-index-first"></a>

## Keep the grading before taking the square

Let $`D_+:\mathcal H_+\to\mathcal H_-`$ be a closed densely defined Fredholm operator with its Hilbert adjoint. With their natural domains,
``` math
H_+=D_+^\dagger D_+,\qquad H_-=D_+D_+^\dagger,\qquad
 \operatorname{ind}D_+=\dim\ker H_+-\dim\ker H_- .
```
The nonzero spectra pair; the kernels need not. Replacing $`D_+`$ by its adjoint reverses the index and exchanges the two positive blocks. Consequently the *ungraded* direct sum $`H_+\oplus H_-`$ does not determine the sign of chirality. This is not a claim that a positive operator loses its index when its grading has actually been retained.

For an exact finite example take $`D_+=(1,0,0,0):\mathbb Q^4\to\mathbb Q`$. Its index is $`3`$; the adjoint has index $`-3`$. The full normal matrices have diagonals
``` math
(1,0,0,0,1),\qquad (1,1,0,0,0),
```
related by a permutation. With $`\Gamma=+1`$ on the source and $`-1`$ on the target, however,
``` math
\operatorname{Tr}\!\left(\Gamma f(H_+\oplus H_-)\right)
 =\operatorname{ind}D_+,\qquad f(0)=1.
```
This identity holds for every function on the finite spectrum. In an infinite-dimensional realization the trace must exist; for heat kernels this is the graded heat-trace/index mechanism \[[23](#ref-McKeanSinger1967),[1](#ref-BerlineGetzlerVergne2004)\]. Compact ellipticity supplies the usual trace-class setting. A general noncompact Fredholm operator alone does not.

If a finite abelian unitary group action commutes with $`D_+`$, the same argument works in every character block, giving
``` math
k_{+,\chi}+k_{-,\chi}\geq |I_\chi|,
 \qquad I_\chi=k_{+,\chi}-k_{-,\chi}.
```
An inverse-character pairing requires the *equivariant* duality data. Serre duality pairs $`F`$ with $`F^\vee\otimes K_X`$; $`K_X\simeq\mathcal O_X`$ as a line bundle does not by itself identify their group actions. For an equivariantly self-dual, dual-complete carrier with an invariant holomorphic volume form, the familiar relation is $`I_{\chi^{-1}}=-I_\chi`$. If the canonical line has a nontrivial character, that character must be included in the pairing. The source’s finite inverse-character witness uses the invariant-volume case; it does not select the physical q79 character assignment.

On a compact complex threefold with $`c_1(TX)=c_1(F)=0`$, Hirzebruch–Riemann–Roch gives
``` math
\chi(X,F)=\int_X\operatorname{ch}_3(F)
          =\frac12\int_Xc_3(F).
```
Thus a valid bundle with $`|\int_Xc_3(F)|=6`$ has net index magnitude three. This is a difference of multiplicities, not their separate values. By duality $`\chi(X,\operatorname{End}_0F)=0`$ when $`K_X`$ is trivial; the tangent and cotangent contributions also cancel. These facts explain why the rank-$`102`$ background deformation carrier is not itself the associated chiral matter complex. Index zero does not mean invertibility.

<a id="sec:matter-projector-lift"></a>

## A representation projector is not a zero-mode count

The existing representation construction supplies $`27=16_1\oplus10_{-2}\oplus1_4`$. The $`16`$ here includes the neutral right-handed-neutrino slot of the adopted carrier; it is not a claim that the minimal Standard Model requires this additional field. Let $`Q_\psi`$ have the three indicated eigenvalues. Its polynomial projectors are
``` math
\begin{align*}
 P_{16}&=-\frac{(Q_\psi+2I)(Q_\psi-4I)}9,\\
 P_{10}&=\frac{(Q_\psi-I)(Q_\psi-4I)}{18},&
 P_1&=\frac{(Q_\psi-I)(Q_\psi+2I)}{18}.
\end{align*}
```
They sum to the identity, are pairwise orthogonal, and have ranks $`16,10,1`$. If the associated differential has the form $`D_V\otimes I_{27}`$, or commutes with a parallel $`Q_\psi`$, they are chain projectors. A merely pointwise branching is insufficient when the differential mixes those sectors. The choice of $`Q_\psi`$ here does not establish a surviving physical current or require a Wilson line in the independent direct MTT gauge-group construction.

Write $`k_+-k_-=3`$ and $`m=k_-`$. The associated $`16`$ and conjugate lanes then contain
``` math
16(k_++k_-)=48+32m
```
component zero modes. The net count is $`48`$, but the total is $`48`$ only if the opposite kernel vanishes. Each mirror pair adds $`32`$ components without changing the index. The accepted $`48`$-dimensional representation and anomaly calculation remain valid at their original tier; this condition asks whether one particular geometric operator realizes exactly that spectrum.

<a id="sec:matter-exotic-ranks"></a>

## What a one-doublet lifting witness does establish

Under the three-copy, no-mirror premise, the remaining $`3(10\oplus1)`$ sector has dimension $`33`$. In each copy its Standard Model representations have dimensions $`3,3,2,2,1`$, denoted $`D,D^c,H_u,H_d,S`$, with hypercharges $`-1/3,1/3,1/2,-1/2,0`$. A complex-linear, gauge-equivariant Hermitian normal acts through the multiplicity spaces:
``` math
H_{\mathrm{ex}}
 = (M_D\otimes I_3)\oplus(M_{D^c}\otimes I_3)
 \oplus(M_{H_u}\otimes I_2)\oplus(M_{H_d}\otimes I_2)\oplus M_S .
```
Each $`M_s`$ is a positive semidefinite $`3\times3`$ matrix. Ranks $`(3,3,2,3,3)`$ give
``` math
\operatorname{rank}H_{\mathrm{ex}}=9+9+4+6+3=31,\qquad
 \dim\ker H_{\mathrm{ex}}=2.
```
The exact witness takes all blocks equal to $`I_3`$, except $`M_{H_u}=\operatorname{diag}(0,1,1)`$. Its kernel carries one positive-hypercharge weak doublet. In contrast, $`m_H I_3`$ has either zero or three family-kernel directions, never one.

This is an equivariant operator feasibility result. It neither selects a physical mass scale nor turns a fermionic matter component into a bosonic Higgs. Field statistics, conjugation and the signed action must supply that interpretation. Nor may every such positive normal be identified with an arbitrary conjugate-pair mass term: a single square $`3\times3`$ map $`B`$ pairing two conjugate families has normals $`B^\dagger B`$ and $`BB^\dagger`$ of equal rank, so cannot alone realize the unequal doublet ranks $`2`$ and $`3`$. Additional bosonic terms, symmetry breaking or another explicitly typed field construction must justify the proposed physical realization. The unit positive gap of the witness is only its chosen normalization.

<a id="sec:matter-bht-localization"></a>

## Localizing the family question on a curve

The family multiplicity can be tested before normalizing harmonic wavefunctions. For this route take a holomorphic principal elliptic bundle $`\pi:X\to B`$, with translation structure group and relative Jacobian $`J=B\times E^\vee`$. The zero section is $`\sigma:B\to J`$, with image $`D_0`$. Use the normalized BHT analytic gerbe $`\alpha`$, its specified zero-section trivialization $`t_0`$, and the dual normalized universal kernel $`\mathcal P^\vee`$. The underlying twisted transform is established in \[[6](#ref-BrinzanescuHalanayTrautmann2010)\]; spectral cohomology localization also has the classical bundle-theoretic precedent \[[14](#ref-FriedmanMorganWitten1997)\].

Let $`i:C\hookrightarrow J`$ be a smooth surface finite flat over $`B`$ carrying an $`\alpha|_C`$-twisted line $`\mathcal L_\alpha`$. Assume a smooth transverse intersection $`\Sigma=C\cap D_0`$. The trivialization $`t_0`$ makes the restriction an ordinary line $`M`$ on $`\Sigma`$. In the normalized convention of the source result, <a id="eq:matter-bht-localization"></a>
``` math
\begin{align}
 R\pi_*V&=s_*M[-1],&
 R\Gamma(X,V)&=R\Gamma(\Sigma,M)[-1],

\end{align}
```
where $`V=\Psi(i_*\mathcal L_\alpha)`$ and $`s:\Sigma\to B`$.

The shift has content. Locally the elliptic transform of the normalized Poincare kernel is $`\mathcal O_0[-1]`$. A derived fiber at the origin has two adjacent classes because the skyscraper’s Cartier resolution acquires a zero differential there. Transverse intersection eliminates the extra Tor terms when the spectral surface is inserted. Principal translations and the specified normalization supply the global zero-section identity without an unprinted base line. A differently normalized kernel, nonprincipal fibration or nontransverse support requires its own formula; it is not covered by [(17.1)](#eq:matter-bht-localization).

In particular,
``` math
h^0(X,V)=h^3(X,V)=0,\qquad
 h^1(X,V)=h^0(\Sigma,M),\quad h^2(X,V)=h^1(\Sigma,M).
```
The Euler characteristic changes sign. This upgrades the earlier unordered localization contract to an exact oriented statement on the declared domain, without asserting that its selected physical inputs have already been supplied.

<a id="sec:matter-graph-prym"></a>

## The ordinary representative fails, but the selected line decides

For the frozen eta9 graph-Prym route, the product Jacobian has $`H^2=2`$, $`D_0^2=0`$, and spectral class $`9H+3D_0`$. Consequently the smooth matter curve has class $`9H`$ on the K3,
``` math
g(\Sigma)=1+\frac{(9H)^2}{2}=82,\qquad \deg(H|_\Sigma)=18.
```
The three graph degrees $`3,3,6`$ cut a length-$`12`$ cycle $`Z`$; the ordinary restricted line is
``` math
M_{\mathrm{alg}}=\mathcal O_\Sigma(5H)(-Z),\qquad
 \deg M_{\mathrm{alg}}=78,\qquad \chi(M_{\mathrm{alg}})=-3.
```
The K3 restriction sequence from $`\mathcal O_B(-4H)`$ to $`\mathcal O_B(5H)`$, with Kodaira/Serre vanishing, gives $`h^0(\Sigma,\mathcal O_\Sigma(5H))=27`$. Twelve point conditions remove at most twelve sections. Hence
``` math
h^0(M_{\mathrm{alg}})\geq15,\qquad
 h^1(M_{\mathrm{alg}})\geq18.
```
Under the localization hypotheses the corresponding component count is at least $`16(15+18)=528`$, not $`48`$. This rejects the *uncorrected ordinary representative* as a mirror-free source. It does not construct that representative as an admissible twisted endpoint or exclude the completed twisted construction.

The relevant line is instead
``` math
M_\ast=M_{\mathrm{alg}}\otimes F_\alpha,\qquad
 F_\alpha\in\operatorname{Pic}^0(\Sigma).
```
Here $`F_\alpha`$ compares an explicit cover trivialization $`b_C`$, available after the cover obstruction vanishes, with $`t_0`$ on the intersection. Degree zero follows after enforcing the fixed Chern/index rows in the same normalization. Zero obstruction is an existence condition, not the printed cochain or its comparison line. Ambient zero-section normalization does not force $`F_\alpha`$ to be trivial.

For smooth ample $`C\subset B\times E^\vee`$, weak Lefschetz identifies $`\operatorname{Pic}^0(C)`$ with the elliptic-factor Picard variety. Those lines restrict trivially to $`\Sigma\subset B\times\{0\}`$. Thus the ordinary fixed-Chern ambiguity on the cover is not a knob that freely tunes the matter line. This conclusion uses ampleness; changing that domain would require a fresh restriction calculation.

<a id="sec:matter-theta-test"></a>

## A finite test, not a substitute matrix

Mirror freedom on this route is the exact condition $`h^0(M_\ast)=0`$. The effective locus $`W^0_{78}(\Sigma)\subset\operatorname{Pic}^{78}(\Sigma)`$ has dimension at most $`78`$, while the Picard variety has dimension $`82`$. Generic degree-zero twists therefore avoid it, but this says nothing about where the selected $`F_\alpha`$ lands. The *theta test* here means this line-cohomology non-speciality test; it is not a weak-angle prediction or a reuse of observed flavor data.

Choose an effective divisor $`A`$ of degree $`85`$. Then
``` math
\deg M_\ast(A)=163>2g-2=162,\qquad h^0(M_\ast(A))=82.
```
The evaluation sequence gives one map
``` math
\operatorname{Ev}_A:H^0(M_\ast(A))\longrightarrow
 H^0(M_\ast(A)|_A),\qquad \text{matrix size }85\times82.
```
If its rank is $`r`$, exactness gives the entire multiplicity calculation:
``` math
h^0(M_\ast)=82-r,\qquad h^1(M_\ast)=85-r.
```
Full column rank, certified by one nonzero $`82\times82`$ minor, is therefore equivalent to mirror freedom. A rank deficiency $`m=82-r`$ gives $`48+32m`$ components. An identity block padded with three rows shows algebraic feasibility, not the value of this geometric map. Its entries must be evaluations of sections of the same selected line, with bases, divisor and exactness certificate.

For the $`c_3(V)=+6`$ normalization, the derived shift fixes
``` math
\chi(X,V)=3,\qquad (h^1(X,V),h^2(X,V))=(0,3)
```
when the test passes. Dualization swaps the middle lanes; the naming of matter and antimatter follows the representation convention. This is not a new selection of a time arrow. Dimensions do not require a metric, but normalized harmonic representatives and their Yukawa overlaps do. The physical exotic/Higgs operator remains a separate same-source export.

The resulting order is now concrete: selected cover and twisted line, normalized restriction and transversality, evaluation-map rank, then harmonic normalization and physical lifting. The localization theorem and finite test are available. A completed obstruction calculation must still emit its trivialization and line before it can instantiate them. This organization preserves the existing finite SM/profile results while identifying what connects them to this geometric source.

<a id="sec:master"></a>

# The cohesive closure-repair theorem

A single quadratic form must do two jobs. It is the second derivative of the cost on admissible variations and it determines a generator on the space in which velocities are measured. We specify both spaces to make this assertion testable.

#### Variation and velocity spaces.

Work in a chart centred at $`p_*=0`$, using real inner products, including the real parts of Hermitian products. Write $`j:V\to\mathcal{H}`$ for the continuous, dense, injective inclusion of the Hilbert space of variations into the Hilbert space of velocities. In a local metric frame put $`J=D\Phi(0)`$. We require the form $`\left\langle Ju,\,Jv \right\rangle`$ to be closed on $`jV`$ and its form norm to give the chart topology. Thus we can equip $`V`$ with the equivalent inner product
``` math
\left\langle u,\,v \right\rangle_V=\left\langle ju,\,jv \right\rangle_{\mathcal{H}}+\left\langle Ju,\,Jv \right\rangle.
```
Assume $`j`$ compact in the discrete spectral case below. On a closed elliptic complex these are the graph norm and compact embedding conditions for the specified differential and gauge slice. They must be checked after imposing any constraints. In infinite dimension $`j`$ cannot also be onto. Otherwise the bounded inverse theorem would make the identity compact, contradicting Riesz’s lemma.

<div id="thm:master" class="theorem">

**Theorem 19** (Cohesive closure-repair and shadow theorem). *Suppose the following data are supplied:*

1.  *a metric configuration space with a smooth defect section $`\Phi`$, smooth metric data and an exact-zero background $`p_*`$ (a $`C^N`$ source gives only the cost jet through the available order);*

2.  *the compact form inclusion just described and compatible local metric identifications. For flow statements assume existence and uniqueness on the intervals under comparison,*

3.  *on the cohesive branch, an integrable possibly twisted superconnection whose endomorphism algebra realizes the defect complex;*

4.  *the closed realization of this defect variation, including any gauge condition needed to identify its normal square with the stated elliptic Laplacian, and*

5.  *any declared orthogonal projection or isometric transform reducing that realization.*

*Then the following objects come from the same data. The gradient is taken wherever its first variation has a velocity representative. The inverse acts on the harmonic complement. <a id="eq:master-chain"></a>
``` math
\begin{equation}
\begin{gathered}
\mathcal{C}=\tfrac12\left\lVert \Phi \right\rVert^2,
\qquad
X=-\mathop{\mathrm{grad}}\mathcal{C},
\qquad
H=D\Phi(p_*)^{\dagger}D\Phi(p_*),\\
e^{-sH},
\qquad
P_0,
\qquad
G=H^{-1}(I-P_0),
\qquad
\chi_I(H),
\qquad
K_f(x,y)=\langle x|f(H)|y\rangle,\\
\{D^n\mathcal{C}(p_*)\}_{n\geq3}
\quad\text{and their finite formal graphs on the harmonic complement}.
\end{gathered}

\end{equation}
```
The nonlinear flow and existing basin limits descend on common overlaps. Reducing projections transport the tangent functional calculus. Linear chart equivalences preserving the local defect norm and the velocity inner product transport the full jet and operator data in [(18.1)](#eq:master-chain). Under general smooth chart changes one pulls back the scalar cost before taking its jet. Higher derivatives in nonlinear coordinates need the higher chain rule.*

*For $`K_f`$ assume a smoothing multiplier and compatible chart evaluations. For finite graphs supply the typed vertices, grading and contraction rules in the diagrammatics theorem. The value is preserved when the whole table is transported. An embedded nonlinear subsystem additionally requires invariance of its repair field. Reduction of the quadratic operator alone gives neither nonlinear invariance nor equality after deleting graph assignments.*

*The theorem does not identify $`\mathcal{C}`$ with a signed physical action. Such an identification requires a variational anchor or a separately typed multiplier/cyclic construction. Nor does the theorem select the original defect, metric, background, causal domain, state, or projection.*

</div>

<div class="proof">

*Proof.* *The cost fixes the graph.* By <a href="#thm:residual-hessian,cor:zero-normal-square" data-reference-type="ref+label" data-reference="thm:residual-hessian,cor:zero-normal-square">[thm:residual-hessian,cor:zero-normal-square]</a>, $`D^2\mathcal{C}(0)[u,v]=\left\langle Ju,\,Jv \right\rangle`$. Define $`H`$ through all variations,
``` math
(x,y)\in\operatorname{graph}H
 \quad\Longleftrightarrow\quad
 x=ju,\qquad D^2\mathcal{C}(0)[u,v]=\left\langle y,\,jv \right\rangle\quad(v\in V).
```
Here $`u`$ is existentially quantified. The representative $`y`$ is unique by density. With $`j^*`$ formed using the displayed inner product on $`V`$, this is exactly
``` math
jj^*(x+y)=x .
```
Indeed the test equation says $`u=j^*(x+y)`$, and the reverse substitution recovers every test. Thus $`R=jj^*`$ is the compact positive shifted inverse. The graph is closed, nonnegative, and $`Hju=0`$ holds exactly when $`Ju=0`$. Symmetry follows by exchanging the tests. Conversely an adjoint pair $`(x,y)`$ tested on $`(Rw,w-Rw)`$ satisfies $`\left\langle R(x+y),\,w \right\rangle=\left\langle x,\,w \right\rangle`$ for all $`w`$. It therefore belongs to the graph.

*The graph fixes the heat scale.* For clarity, the complete family of modes can be constructed directly. On a nonzero closed $`R`$-invariant subspace $`S`$, maximize the norm on the compact closure of $`S\cap j(\overline B_V(0,1))`$. The maximum $`m`$ is positive since $`R`$ is injective. For a maximizer $`x`$, approximation by $`jw`$ with $`\|w\|_V\le1`$ gives $`m^2\le\|j^*x\|_V`$. Invariance gives $`\|Rx\|\le m\|j^*x\|_V`$. Expanding the square now gives
``` math
\|Rx-m^2x\|^2
 \le m^6-m^2\|j^*x\|_V^2\le0 .
```
The orthogonal complement of a maximal orthonormal family of eigenvectors is invariant and must therefore vanish. Every such mode lies in the operator domain, which proves density. If $`Rb_i=\mu_i b_i`$, put $`\lambda_i=\mu_i^{-1}-1\ge0`$. The graph equation is precisely $`y_i=\lambda_i x_i`$ in these coordinates.

The argument of [6.1](#thm:hodge-kernel) now gives finite bounded bands, a positive gap above zero and every bounded multiplier on these modes. A multiplier is characterized by its value on *every* eigenvector, so multiplicity creates no basis choice. Put $`T_s=e^{-sH}`$. For $`s,t\ge a>0`$ the scalar exponential estimate gives $`\|T_s-T_t\|\le |s-t|/a`$. Hence the reduced family is measurable in operator norm and the gap gives $`G=\int_0^\infty(T_s-P_0)\,\mathrm{d}s`$, with no negative-time assumption. On the whole graph, integrating each mode gives
``` math
T_t x=x-\int_0^t T_s y\,\mathrm{d}s \quad(t\ge0).
```
Strong continuity at zero follows by approximating with finite sums and using contractivity. The right derivative at zero is therefore $`-y`$. Conversely, a right derivative equal to $`-y`$ recovers $`y_i=\lambda_i x_i`$ on every mode. This proves equality of domains as well as the identifications $`HG=I-P_0`$ and $`GHx=x-P_0x`$ on their respective domains.

*Compatibility with the nonlinear source.* In fixed velocity coordinates $`v`$ represents repair at $`u`$ if $`\left\langle v,\,jw \right\rangle=-D\mathcal{C}(u)[w]`$ for every $`w`$. Along a differentiable repair path with $`v=j\dot u`$, testing on $`\dot u`$ gives $`\dot{\mathcal{C}}=-\|v\|^2`$. Differentiating a family of these test identities at the zero defect gives $`(j\,\delta u,-\delta v)\in\operatorname{graph}H`$. For a varying metric its first derivative multiplies the zero background velocity and drops out. Existence and uniqueness of the nonlinear evolution enter separately in <a href="#thm:repair-flow,thm:repair-descent" data-reference-type="ref+label" data-reference="thm:repair-flow,thm:repair-descent">[thm:repair-flow,thm:repair-descent]</a>. The cohesive realization and cancellation of the central twist use <a href="#thm:end-untwist,thm:mc-repair" data-reference-type="ref+label" data-reference="thm:end-untwist,thm:mc-repair">[thm:end-untwist,thm:mc-repair]</a>.

*Change of chart.* Consider an onto linear change $`U`$ of variations and a unitary change $`L`$ of velocities, with $`j'U=Lj`$. Equality of local defect norms gives $`\mathcal{C}'\circ U=\mathcal{C}`$ near the background. Differentiating gives all the pulled-back vertices of [13.1](#thm:repair-jet). Testing the second derivative on $`Uw`$, which exhausts the target variations, gives equality of the two operator graphs under $`L`$. The first derivative gives the corresponding velocity identity wherever the costs agree locally. Uniqueness transports the paths, and continuity transports their existing limits. Even a one-way graph map suffices for the linear calculus, by checking each eigenvector and using density as in [7.2](#thm:projection-calculus).

For the local kernel row, let $`U`$ now identify the Hilbert spaces and $`S_x,R_y`$ identify the two fibres. If $`a'_x U=S_x a_x`$, $`b'_y U=R_y b_y`$ and $`M'U=UM`$, taking adjoints gives $`(b'_y)^\dagger R_y=U b_y^\dagger`$, so $`K'(x,y)R_y=S_x K(x,y)`$ in corresponding charts.

For a finite contraction table the contribution at an assignment $`i`$ can be written in real coordinates as
``` math
c_i \prod_{\nu} D^{n_\nu}\mathcal{C}(0)[a_{i,\nu}]
 \prod_{e}\left\langle \ell_{i,e},\,G r_{i,e} \right\rangle .
```
Here $`a_{i,\nu}`$ is the ordered list of variations at a vertex, $`\ell_{i,e},r_{i,e}`$ are the two velocity-space legs of an edge, and $`c_i`$ includes the typed contraction coefficients and grading sign. Each vertex is preserved by the jet identity, and each edge by the Green identity and isometry. Reindexing assignments with compatible coefficients preserves their sum. Retaining a subset gives equality exactly when the omitted sum vanishes. The Wick rule itself is the input from the diagrammatics paper. The final nonidentification statement follows from <a href="#thm:helmholtz,thm:multiplier,prop:square-no-go,thm:cyclic-action" data-reference-type="ref+label" data-reference="thm:helmholtz,thm:multiplier,prop:square-no-go,thm:cyclic-action">[thm:helmholtz,thm:multiplier,prop:square-no-go,thm:cyclic-action]</a>. ◻

</div>

#### Which inverse enters a repair graph?

On a finite reducing space write $`Z=P_0`$ for the harmonic projection. The Green operator satisfies
``` math
GH=HG=I-Z,\qquad HZ=ZH=ZG=0 .
```
Let $`P`$ be the retained idempotent commuting with $`H`$. It preserves $`\ker H`$ and $`\operatorname{im}H`$, so the decomposition $`x=Zx+HGx`$ gives $`ZP=PZ`$. Now $`GPx`$ and $`PGx`$ both belong to $`\ker Z`$, and applying $`H`$ gives $`Px-PZx`$ in each case. Their difference is zero since $`GH=I-Z`$. Thus $`H`$ and $`G`$ are inverse on $`\ker Z\cap\operatorname{im}P`$. This is the space on which the nondegenerate Wick rule of the diagrammatics paper applies. Harmonic variables can be held fixed as external parameters. Integrating them requires an additional prescription, especially when mixed vertices couple them to the complement. On an unbounded realization the argument requires invariance of the operator domain and the stated spectral reduction.

#### When does the normalized series descend?

Fix the harmonic parameters and choose homogeneous labels on the complement, adapted to the even splitting $`P`$. Let $`B`$ be the pairing used for the edge $`C(x,y)=B(x,Gy)`$. Assume $`B(Px,y)=B(x,Py)`$. For $`Px=x`$ and $`Py=0`$,
``` math
C(x,y)=B(Px,Gy)=B(x,PGy)=B(x,GPy)=0 .
```
The reverse mixed block vanishes by the same calculation with $`P`$ on the other leg. For two retained labels the reduced contraction $`B(Px,PGPy)`$ equals $`C(x,y)`$.

Now suppose the positive-order interaction splits at these parameter values into two even sector interactions and the insertions are retained. The closed-sector corollary of the diagrammatics paper then identifies the normalized series to every order. The discarded vacuum factor is the same in the numerator and denominator. For example, two uncoupled quadratic modes can still have a mixed fourth derivative of the cost. The mixed quartic calculation in that paper shows exactly where this invalidates the argument. The commutator test on the Hessian alone cannot certify this stronger conclusion.

<a id="sec:paired-four"></a>

## Can a different linear splitting separate the Q79 links?

Return to the paired shift and clock links of [8.1](#sec:q79-coh-test). Hold both means fixed at $`b>0`$. This removes the relative mean as well as the common mean from the test. The potential is flat on the two scalar links, so assigning them an inverse Hessian would be invalid. Write the forward shift and clock diagonals as
``` math
f=(b+2u,b-u+h,b-u-h),\qquad
 d=(b+v+w,b-2w,b-v+w).
```
These coordinates cover both traceless planes. For instance $`u=(f_0-b)/2,\ h=(f_1-f_2)/2,\ v=(d_0-d_2)/2,\ w=(b-d_1)/2`$. Use the cyclic translate $`f_{i+1}`$ on the reverse shift, and $`d_i`$ on the reverse clock. This is the adjoint-paired family, with zero gauge row. The opposite shifts contribute the first sum below, the four mixed pairs give the second, and the two clock links commute. With indices modulo three the six curvature squares give
``` math
V_b=\frac1{24}\sum_i(f_i^2-f_{i+1}^2)^2+
       \frac16\sum_i f_i^2(d_{i-1}-d_i)^2 .
```
Put $`U=u^2+h^2/3,\ R=v^2+3w^2`$. The squared kinetic norm of a variation is $`2U+2R/3`$. Direct expansion gives
``` math
\begin{align*}
 V_b&=b^2(3U+R)+C+Q,\\
 C&=3bu(u^2-h^2)+2bu(v^2-3w^2)+4bhvw,\\
 Q&=\tfrac34 U^2+M,\qquad
 M=UR+2(uv-hw)^2.
\end{align*}
```
The kinetic Hessian rate $`3b^2`$ is the same in all four directions. The next result tests whether that degeneracy permits a change of basis that removes the interactions between two groups of modes.

<div id="thm:paired-four" class="theorem">

**Theorem 20** (Linear inseparability of the four paired shapes). *Let $`A,B`$ be real linear subspaces spanning the four shape coordinates. If $`V_b(x+y)=V_b(x)+V_b(y)`$ for every $`x\in A,\ y\in B`$, then $`A=0`$ or $`B=0`$. The same conclusion holds for $`Q`$ alone.*

</div>

<div class="proof">

*Proof.* The combination $`V_b(2x)+V_b(-2x)-4V_b(x)-4V_b(-x)`$ equals $`24Q(x)`$, so a split of $`V_b`$ also splits $`Q`$. The quartic is nonnegative and vanishes exactly on the pure clock plane $`u=h=0`$. Decompose a nonzero pure clock vector as a sum from $`A,B`$. Both summands have zero quartic. After interchanging the spaces if necessary, take a nonzero pure clock summand $`z\in A`$. For $`x\in B`$ additivity makes
``` math
Q(x+z)+Q(x-z)-2Q(x)=0 .
```
Direct expansion gives twice $`M`$ evaluated on the shift part of $`x`$ and clock part of $`z`$. Since $`M\ge UR`$, the shift part of $`x`$ vanishes. Hence $`B`$ lies in the pure clock plane. If it contains a nonzero vector, the same argument forces $`A`$ into that plane as well, contradicting the spanning assumption. ◻

</div>

This excludes even nonorthogonal linear splits of this restricted potential. It leaves open nonlinear redefinitions, extra terms in a physical action and splittings that leave the four-dimensional family. Whether an observable actually changes requires a contraction calculation.

The cohesive closure-repair theorem says something stronger than “an operator generates repair.” The nonlinear repair field exists first. Its derivative produces the operator. Yet it also says something more careful than “closure explains all operators.” Only the displayed class of positive tangent operators is obtained, and only after its source data are supplied.

<a id="sec:q79"></a>

# The q79 benchmark and its exact boundary

## What is already constructed

The current q79 research program provides a hash-bound $`\alpha`$-twisted cohesive benchmark $`\mathcal{S}_{\mathrm{HS}}`$ on $`J`$. On that object, the following are exact:

1.  the twisted cohesive representative and ordinary global endomorphism dg algebra;

2.  the canonical Maurer–Cartan curvature residual;

3.  the positive Hodge repair Hessian after a Hermitian choice;

4.  the tangent heat semigroup, harmonic projector, and reduced Green operator on the global total space;

5.  projective local descent of the finite coherent repair witness; and

6.  conditional transport of Ext, Yoneda, and formal Maurer–Cartan data through a dg-enhanced BHT/Fourier–Mukai equivalence.

The q79 result is not merely a finite analogy. It applies the general mathematics to one explicit twisted perfect-complex atlas. But it is a benchmark object, not yet the selected physical visible/hidden endpoint.

<a id="sec:q79-fitting-descent"></a>

## Global support without untwisting the source

The Fitting-descent record \[[45](#ref-Q79FittingDescent2026)\] answers a question that precedes metric selection: do the rank strata of the twisted object make sense globally? For a finitely presented module, its Fitting ideals are independent of its presentation and commute with restriction \[[95](#ref-StacksFitting)\]. Trivialize an invertible transition line on an overlap. Tensoring by that line then changes the presentation only by invertible local operations. Its minors generate the same ideals; the scalar gerbe units also leave the ideals unchanged. Consequently
``` math
\operatorname{Fitt}_k\bigl(\mathcal H^j(\mathcal{S}_{\mathrm{HS}})\bigr)
```
is an ordinary ideal sheaf on $`J`$, even when $`\mathcal H^j(\mathcal{S}_{\mathrm{HS}})`$ is $`\alpha`$-twisted. This is intrinsic descent, not an execution of the literal overlap matrices.

The selected local differential is equivalent to three two-by-two blocks: <a id="eq:q79-fitting-blocks"></a>
``` math
\begin{equation}
 M_0\simeq B_a\oplus B_1\oplus B_1,\qquad
 B_c=\begin{pmatrix}c&r\\-t&0\end{pmatrix},
 \qquad \det M_0=(rt)^3 .
 \tag{Q1}
\end{equation}
```
Eliminating the two unit pivots leaves $`B_a\oplus(rt)\oplus(rt)`$. Its minors give the ladder <a id="eq:q79-fitting-ladder"></a>
``` math
\begin{equation}
\begin{aligned}
 \operatorname{Fitt}_0&=((rt)^3),&
 \operatorname{Fitt}_1&=((rt)^2),&
 \operatorname{Fitt}_2&=(rt),\\
 \operatorname{Fitt}_3&=(a,r,t),&
 \operatorname{Fitt}_4&=R .
\end{aligned}
\tag{Q2}
\end{equation}
```
Thus the presentation matrix has rank six off $`rt=0`$, rank three generically on that divisor, and rank two at $`a=r=t=0`$. These are presentation ranks, not particle multiplicities. The selected chart has two reduced points in the deepest stratum, at the two zeros $`(u,W)=(0,\pm3)`$ of the degree-two section.

The global source identifies $`\operatorname{div}(r)`$ with the class-$`H`$ support and $`\operatorname{div}(t)`$ with $`D_0`$. The leading Fitting divisor therefore has class $`3H+3D_0`$, agreeing with the independent BHT virtual class and determinant line $`\mathcal O_J(3H+3D_0)`$. The first two higher ideal sheaves are $`\mathcal O_J(-2H-2D_0)`$ and $`\mathcal O_J(-H-D_0)`$. The agreement is about this Hartshorne–Serre benchmark, not an identification with the physical eta9 class $`9H+3D_0`$ in [12.1](#sec:deligne-rank-separation).

Why is this useful without a smooth spectral line? It supplies an invariant description of where the source loses rank, so local operator calculations can refer to the same strata. But multiplicity three in a determinant does not make the cokernel a line: its generic corank here is three, not one. Neither ordinary Fitting ideals nor their determinant trivialize the gerbe. Purity, WIT, a recombined rank-one spectral sheaf and literal connection overlaps require their own arguments. The packet’s older open HYM labels are not current authority: later hidden-carrier and existential HYM results remain retained. This support theorem does not by itself supply the common visible/hidden physical endpoint.

## The proposed full defect and why it remains proposed

The physical source program organizes the Hull–Strominger obligations into a multi-lane residual of the schematic form <a id="eq:seven-lane"></a>
``` math
\begin{equation}
\Phi_{\mathrm{phys}}=
(\Phi_0,\mu_{TX},\mu_V,\mu_W,
\Phi_{\mathrm{bal}},\Phi_{\mathrm{AB}},\Phi_{\mathrm{SU(3)}}).

\end{equation}
```
Here $`\Phi_0`$ denotes integrability, the $`\mu`$-rows denote HYM moment maps, $`\Phi_{\mathrm{bal}}`$ balanced geometry, $`\Phi_{\mathrm{AB}}`$ anomaly/Bianchi closure, and the final row the declared $`\mathrm{SU}(3)`$ normalization or coordinate constraint.

If a selected endpoint $`s_*`$ satisfies $`\Phi_{\mathrm{phys}}(s_*)=0`$, then the positive physical repair Hessian is exactly <a id="eq:physical-candidate"></a>
``` math
\begin{equation}
A_*=D\Phi_{\mathrm{phys}}(s_*)^{\dagger}
D\Phi_{\mathrm{phys}}(s_*).

\end{equation}
```
Writing the linearization as a deformation-complex block $`J_*`$ and additional physical rows $`K_*`$ gives <a id="eq:augmented-hessian"></a>
``` math
\begin{equation}
A_*=J_*^{\dagger}J_*+K_*^{\dagger}K_*.

\end{equation}
```
This is an exact identity *if the same selected endpoint, metric, and domains supply every row*. The current corpus has not yet supplied that complete physical object. Equation [(19.3)](#eq:augmented-hessian) is therefore the correct target theorem, not a declaration that the target has already been reached.

## The explicit residual and its block support

The full-residual record improves the schematic notation in [(19.1)](#eq:seven-lane) to an explicit differential-operator compiler. Write $`\nu=\|\Omega_{\rm hol}\|_\omega`$, and reserve $`c_{\rm vol}`$ for the volume normalization constant, not a third Chern class. Let $`\Psi`$ denote the independently varied volume-form representative in the ambient compiler; it is not silently identified with $`\Omega_{\rm hol}`$. The six extra rows are <a id="eq:explicit-six-rows"></a>
``` math
\begin{align}
\mu_{TX}&=R_\Theta\wedge\omega^2,&
\mu_V&=F_V\wedge\omega^2,&
\mu_W&=F_W\wedge\omega^2,\nonumber\\
\mathcal B&=d(\nu\omega^2),\nonumber\\
\mathcal A&=dH-\frac{\alpha'}4
 \bigl(\operatorname{tr}R_\Theta^2-\operatorname{tr}F_V^2
                         -\operatorname{tr}F_W^2\bigr),\nonumber\\
\mathcal N&=i\Psi\wedge\bar\Psi-c_{\rm vol}\omega^3.

\end{align}
```
Their target is the orthogonal sum of the six spaces
``` math
\begin{gathered}
\Omega^6(\operatorname{ad}TX),\quad\Omega^6(\operatorname{ad}V_3),\quad\Omega^6(\operatorname{ad}W_9^\tau),\\
\Omega^5,\quad\Omega^4,\quad\Omega^6 .
\end{gathered}
```
This is a choice of positive repair metric after a common scale is factored out. It is not an identification with a Lorentzian action.

At a fixed complex-structure chart, put $`a=(a_{TX},a_V,a_W)`$. Exterior differentiation and the covariant curvature variation give <a id="eq:explicit-K"></a>
``` math
\begin{align}
K_{TX}v&=d_\Theta a_{TX}\wedge\omega^2+
               2R_\Theta\wedge\omega\wedge\dot\omega,\nonumber\\
K_Vv&=d_{A_V}a_V\wedge\omega^2+
               2F_V\wedge\omega\wedge\dot\omega,\nonumber\\
K_Wv&=d_{A_W}a_W\wedge\omega^2+
               2F_W\wedge\omega\wedge\dot\omega,\nonumber\\
K_{\mathcal B}v&=d\{\nu(2\omega\wedge\dot\omega+
                                \dot{\log\nu}\,\omega^2)\},\nonumber\\
K_{\mathcal A}v&=d\dot H-\frac{\alpha'}2
  \{\operatorname{tr}(R_\Theta\wedge d_\Theta a_{TX})
       -\operatorname{tr}(F_V\wedge d_{A_V}a_V)
       -\operatorname{tr}(F_W\wedge d_{A_W}a_W)\},\nonumber\\
K_{\mathcal N}v&=i(\dot\Psi\wedge\bar\Psi+
                      \Psi\wedge\dot{\bar\Psi})
                      -3c_{\rm vol}\omega^2\wedge\dot\omega .

\end{align}
```
Here $`\dot{\log\nu}=\operatorname{Re}\langle\dot\Omega_{\rm hol},
\Omega_{\rm hol}\rangle/
\|\Omega_{\rm hol}\|^2-\tfrac12\operatorname{tr}_g\dot g`$ in the fixed-chart metric convention. Varying complex structure requires the corresponding typed chart terms as well; these formulas do not supply their endpoint coefficients. In particular the factor $`\alpha'/2`$, rather than $`\alpha'/4`$, is forced by differentiating the curvature square. On the normalized chart $`\Psi=\Omega_{\rm unit}`$, with matching volume constants, $`\mathcal N`$ is an identity and its tangent derivative vanishes. If instead $`\Psi=\Omega_{\rm hol}`$, its vanishing imposes the additional constant-norm condition discussed in [15.3](#sec:string-calabi). This role clarification preserves the six-row ambient differentiation, while avoiding an unintended restriction on conformally balanced solutions.

The rank-102 complex fiber is
``` math
\mathcal Q=T^*X\oplus\operatorname{ad}(TX)\oplus\operatorname{ad}(V_3)
              \oplus\operatorname{ad}(W_9^\tau)\oplus TX,\qquad
\mathbf r=(3,8,8,80,3).
```
It is not the full form-augmented Hilbert space and not a finite discretization dimension. In this lane order the extra-row incidence is
``` math
I_K=\begin{pmatrix}
1&1&0&0&1\\
1&0&1&0&1\\
1&0&0&1&1\\
1&0&0&0&1\\
1&1&1&1&1\\
1&0&0&0&1
\end{pmatrix}.
```
A one means allowed dependence, not a certified nonzero coefficient. The anomaly row has a common target for all five lanes. Its Gram square therefore allows all 25 ordered blocks and $`102^2=10\,404`$ ordered fiber positions. Omitting it had allowed only 19 blocks and 7 716 positions. The six cross-gauge blocks contribute $`2(8\cdot8+8\cdot80+8\cdot80)=2\,688`$ positions. They must not be forced to zero before evaluating the same-source operator. Nor may the real Bianchi row be deleted as already contained in the complex without a same-domain isometry proving that exact redundancy.

This correction changes the possible coupling pattern, not the positivity identity. On the common closed form domain,
``` math
H_{\rm phys}=\Delta_{\mathcal Y,1}+K^\dagger K
 \ \geq\ \Delta_{\mathcal Y,1},\qquad
\ker H_{\rm phys}=\ker\Delta_{\mathcal Y,1}\cap\ker K .
```
The finite witness in the source has $`\Delta=\operatorname{diag}(0,0,1,2,4)`$ and $`K=(1,1,0,0,0)`$. It removes one of two harmonic directions and retains a positive gap of one. That example shows why neither the harmonic projector nor a scalar rescaling of the bare Hodge operator can be assumed.

There is also a lawful conditional sparsification. If the physical endpoint, residual, metric and Galerkin projection all respect the projective $`E[3]`$ action, character orthogonality removes unequal-character blocks. The hidden adjoint multiplicities are 8 for the trivial character and 9 for each of eight others. If, additionally, all 22 non-hidden modes are trivial, the count becomes
``` math
30^2+8\cdot9^2=1\,548 .
```
The general count is $`\sum_\chi(m_{{\rm ext},\chi}+m_{{\rm hid},\chi})^2`$. The value 1 548 is not a selected physical matrix count until these representation and invariance hypotheses are verified. It complements, and does not retract, the unconditioned 25-block support.

These are imported compiler results, not newly proved source existence. The earlier candidate audit in that record is historical. In particular, later hidden-carrier and existential HYM progress retained in the Flux paper is not undone by its old status fields. A common physical visible endpoint, all differential residual rows and their numerical coefficients are the stronger input needed here.

## The shared circle

The shared circle enters this construction as a differential line $`(L_{\mathrm{sh}},\nabla_{\mathrm{sh}})`$ and its equivariance, not as an extra coordinate and not as physical time. The finite q79 theorem already shows that one universal flat cyclic line acts compatibly on the selected finite carriers and commutes with their projectors and finite Hessian. The continuum promotion must prove the corresponding relation
``` math
[\nabla_{\mathrm{sh}},D\Phi_{\mathrm{phys}}]=0
```
in the appropriate equivariant sense. It would then follow that the repair Hessian and all its functional-calculus shadows preserve the shared charge sectors. This is a serious unification condition. It does not identify compact phase with Lorentzian time.

<a id="sec:q79-bk3-kernel"></a>

## What the rank-zero large-gauge kernel actually means

The selected real K3 benchmark has $`\mathrm{NS}(S)=\langle H,\delta\rangle`$ with Gram matrix $`\operatorname{diag}(2,-4)`$, Picard rank two and transcendental rank twenty. The imported exact certificate \[[67](#ref-Q79BK3Kernel2026)\] resolves a global ambiguity of its two-real-parameter $`B`$-field plane, not of the repair Hessian. Put $`L=H^2(S,\mathbb Z)`$ and $`W=\operatorname{span}_{\mathbb R}\{\operatorname{Re}\Omega,
\operatorname{Im}\Omega\}`$. For the stated $`X_{q79}=P_\delta\times S^1_{\rm sh}`$ topology, the free large-gauge identification gives <a id="eq:q79-bk3-kernel"></a>
``` math
\begin{equation}
 \Lambda_b=W\cap(L+\mathbb R\delta),\qquad
 b_{K3}:W/\Lambda_b\longrightarrow B_{\rm flat}(X_{q79}).
 \tag{Q3}
\end{equation}
```
Pairing $`w=\ell+c\delta`$ with $`\delta`$, using $`w\perp\delta`$ and $`\delta^2=-4`$, makes $`c`$ rational; indeed $`4w`$ is integral. Thus a nonzero gauge identification would give a rational period vector. Two independent such vectors would make $`W`$ rational, forcing twenty algebraic directions, contrary to Picard rank two.

Here is the additional argument that excludes rank one. Real conjugation preserves $`W`$ and $`L`$, so its one-dimensional rational resonance space would have a generator $`v`$ of eigenvalue $`+1`$ or $`-1`$. The rational orthogonal reflection $`s_v`$, composed with conjugation, is a Hodge endomorphism of the transcendental space. The simplicity of that polarized Hodge structure implies that an endomorphism vanishing on $`H^{2,0}`$ is zero \[[18](#ref-HuybrechtsTranscendental)\]. Accordingly $`s_vc=-I`$ in the $`+1`$ case and $`s_vc=I`$ in the $`-1`$ case. Conjugation would have transcendental eigendimensions $`(1,19)`$ or $`(19,1)`$.

The certificate excludes both possibilities without numerical periods. Its squarefree critical-value resultant has degree thirty and six real roots; exact regular-fiber counts are
``` math
(2,0,2,0,2,0,2).
```
The two regular points at infinity join the outer arcs. This gives three real branch ovals. Allowing every nesting and sign yields $`\chi(S(\mathbb R))\in\{-4,-2,0,2,4,6\}`$. The real Lefschetz formula $`\chi(S(\mathbb R))=2+\operatorname{tr}(c^*|H^2)`$, together with the two real divisor classes in the minus eigenspace, gives transcendental pairs from $`(8,12)`$ through $`(13,7)`$. None is an extreme pair. Hence $`\Lambda_b=\{0\}`$ exactly. This paragraph imports the frozen Sturm/topology certificate; it does not rerun its large elimination.

There is no contradiction between injectivity and density. Integral characters annihilating $`W`$ are $`\mathrm{NS}(S)\cap\delta^\perp`$, of rank one inside the rank-21 character lattice. Its image therefore has a twenty-dimensional compact torus as closure: <a id="eq:q79-bk3-dense"></a>
``` math
\begin{equation}
 b_{K3}:\mathbb R^2\hookrightarrow \mathbb T^{20},
 \qquad \overline{b_{K3}(\mathbb R^2)}=\mathbb T^{20}.
 \tag{Q4}
\end{equation}
```
The map is an injective immersion with dense nonclosed image, not an embedding with the subspace topology. The exact torus lattice includes discriminant gluing: it is $`\operatorname{sat}_L(T(S)+\mathbb Z\delta)/\mathbb Z\delta`$, not automatically the unmodified transcendental lattice.

Thus *rank zero* removes periodic identifications; it does not remove the two continuous coordinates or turn them into twenty independent parameters. It does not count $`\ker A_*`$, decide the unrelated eta9 $`F_0`$ lift, select the shared-circle action, or fix a kinetic scale. Period normalization and the physical source remain separate questions.

## Status table

<div class="center">

| Object or arrow | Status | Boundary |
|:---|:---|:---|
| General covariant residual Hessian | Exact here | Includes nonzero-defect correction |
| Exact-zero normal square and repair semigroup | Exact here | Requires selected metric and domain |
| Twisted cohesive endomorphism dg algebra on $`\mathcal{S}_{\mathrm{HS}}`$ | Exact structural benchmark | Scalar twist cancels in $`\mathop{\mathrm{End}}`$ |
| Maurer–Cartan repair and Hodge tangent on $`\mathcal{S}_{\mathrm{HS}}`$ | Exact structural benchmark | Hermitian metric exists but is not physically selected |
| Local nonlinear repair descent | Exact here | Does not select one basin |
| Isometric functional-calculus transport | Exact conditional | Arbitrary derived equivalence is not unitary |
| Repair jet to formal graph data | Exact finite/formal | Not a physical QFT action |
| Cyclic action for the integrability lane | Exact conditional | Requires cyclic trace and domain hypotheses |
| Anomaly triple to string algebroid | Exact constructor | Supplied holomorphic bundles, pairing and anomaly data |
| q79 Bott–Chern MC lift | Exact on stated sublocus | Nonlinear section, not a full cohesive equivalence |
| Calabi role reduction | Exact conditional | Matched conventions; pseudo-Kahler is not automatically positive |
| Selected physical $`V_3/W_9`$ cohesive or pure-bundle endpoint | Open | Current source-selection frontier |
| Full HYM/balanced/anomaly action and real slice | Open | Current action frontier |
| Lorentzian causal operator and state | Open | Cannot be inferred from the positive square |
| Continuum-to-finite product/Hodge intertwiner | Open | Current geometry frontier |

</div>

# What the theorem changes downstream

## Fixed points

The fixed-point theory keeps its existing theorem ownership. It proves existence, uniqueness under suitable hypotheses, smoothing, projection control, and convergence. The present paper supplies one principled source for the energy and tangent generator to which those theorems may be applied. It does not repeat their analytic hypotheses or promote a finite witness to an infinite-dimensional flow.

## Wave and particle representations

The positive filtered operator in the wave–particle paper no longer needs to be viewed as mathematically arbitrary on the cohesive benchmark. It can be the functional calculus of a repair Hessian. Its local and spectral descriptions then become the localized and normal-mode shadows of one tangent repair process. The quantum state, Born bridge, instrument, and physical time evolution remain separate obligations.

<a id="sec:q79-pathwise-repair"></a>

## Repair convergence and an operational record trajectory

A repair semigroup is not already a law for which detector record occurs. The pathwise q79 result \[[59](#ref-Q79PathwiseRepair2026)\] makes this distinction explicit using the same finite Hessian projectors. Let $`P=\frac13\mathbf1\mathbf1^\dagger`$ on $`\mathbb C^3`$, with $`\mathbf1=(1,1,1)^{\mathsf T}`$, and $`Q=I-P`$. For the initial ray $`e_0`$, $`p_0=\langle e_0,Pe_0\rangle=1/3`$. Normalized repair by $`R_t=P+e^{-t}Q`$ gives <a id="eq:q79-repair-weight"></a>
``` math
\begin{equation}
 p(t)=\frac{p_0}{p_0+e^{-2t}(1-p_0)}\longrightarrow1 .
 \tag{Q5}
\end{equation}
```
The outcome is deterministic attraction to the coherent subspace, not $`P/Q`$ frequencies $`1/3,2/3`$. The invariant set $`p_0=0`$ remains in $`Q`$. Nor does the binary-variance alternative $`p(1-p)`$ solve the problem: in the source Fubini–Study normalization its negative gradient has $`\dot p=4p(1-p)(2p-1)`$, so the root flows to $`Q`$. Haar measure on $`\mathbb{CP}^2`$ has marginal density $`2(1-p)`$; the two basin masses are $`1/4,3/4`$, not the required pair. Haar preparation is also not a pure-state ensemble representing this particular root.

The stronger obstruction is elementary and narrowly scoped. If $`\rho_0=|e_0\rangle\langle e_0|=\int |z\rangle\langle z|\,d\mu(z)`$ for normalized rays, then
``` math
\int\|(I-\rho_0)z\|^2\,d\mu(z)
 =\operatorname{tr}((I-\rho_0)\rho_0)=0 .
```
Nonnegativity forces $`\mu`$ onto the root ray. Any deterministic record map whose complete state is only that ray then gives a single delta outcome. This does not exclude a richer preprojection microstate projecting to the ray; it requires that richer state and its preparation law to be specified. It is not a general impossibility theorem for deterministic MTT.

The accepted operational construction instead supplies a marked first-count instrument. In its dimensionless clock convention,
``` math
L_P=\sqrt{\gamma}\,P,\qquad L_Q=\sqrt{\gamma}\,Q,
 \qquad \gamma=\log448,\qquad \sum_aL_a^\dagger L_a=\gamma I .
```
Quantum-jump unravelling is standard mathematics \[[90](#ref-PlenioKnight1998)\]; here the projectors, context and clock are inherited source data. With no additional Hamiltonian in this finite recorder frame, the normalized no-count state stays fixed. Survival is $`e^{-\gamma u}`$; a first mark $`a`$ at time $`s`$ has density $`\gamma e^{-\gamma s}\operatorname{tr}(\rho P_a)\,ds`$ and update $`P_a\rho P_a/\operatorname{tr}(\rho P_a)`$ when its denominator is positive. A zero-weight mark has zero probability and needs no conditional state. Stopping at the first count, or retaining only its mark, gives <a id="eq:q79-path-instrument"></a>
``` math
\begin{equation}
 \mathcal M_{{\rm ready},u}(\rho)=e^{-\gamma u}\rho,\qquad
 \mathcal M_{a,u}(\rho)=(1-e^{-\gamma u})P_a\rho P_a .
 \tag{Q6}
\end{equation}
```
This is not a claim that the un-stopped counting process can jump only once. For the root at $`u=1`$, its probabilities are
``` math
(\Pr({\rm ready}),\Pr(P),\Pr(Q))
 =\left(\frac1{448},\frac{149}{448},\frac{149}{224}\right).
```
The normalized $`P`$ state is $`P`$; the normalized $`Q`$ state is the projector onto $`(2,-1,-1)/\sqrt6`$. Their probability-weighted sum, including the ready state, is the finite nonselective channel <a id="eq:q79-record-state"></a>
``` math
\begin{equation}
 \rho_1=\frac1{1344}
 \begin{pmatrix}
 748&-149&-149\\
 -149&298&298\\
 -149&298&298
 \end{pmatrix}.
 \tag{Q7}
\end{equation}
```
For a general mixed input the conditional $`Q`$ state need not have rank one. No additional empirical probabilities are inserted by this disintegration, but its inherited clock and apparatus context are inputs, not zero-input physical predictions.

Unitary overlap conjugation preserves hazards and intertwines conditional updates. Scalar shared-line phases cancel, so the marked law descends on the established open stratum. This does not extend it automatically across the exceptional stratum. A detector is an ordinary coupled physical system, not a privileged observer or an extra act of measurement. The continuum repair-to-recorder compiler is conditional on the selected invariant modes, isometry and coupling; an abstract compiler is not those physical inputs.

Finally, a probability measure does not identify its realized sample. A single compatible path, a richer deterministic upper completion and an operational-only interpretation must be distinguished from the proved instrument. None is selected merely by the presence of the shared circle, and compact phase is not Lorentzian time. These qualifications retain the canonical operational result instead of relabeling it as open.

## Perturbative graphs

The graph paper begins with typed quadratic and higher tensors. The repair jet theorem derives one entire such tensor family from $`(\Phi,W)`$. This removes independent repair vertices as source inputs. It does not remove physical couplings from a QFT until the repair functional is proved to be the physical signed action or is related to it by a certified variational map.

## Quantum field theory

The existing selected free q79 CAR/AQFT result uses standard quantum-field machinery after its geometric input is supplied. The present paper does not rederive that machinery. It clarifies the upstream division of labor: positive repair controls stabilization and Euclidean/Hodge localization; the signed gauge-fixed action controls physical response and causal Green operators; the state and renormalization prescription complete the quantum theory.

## Gravity

If a gravitational defect system is selected, its positive repair Hessian and kernel follow by the same theorem. This supports the MTT intuition that geometry may respond to closure pressure. It does not prove that Einstein’s equations are the selected repair equation, that the stress tensor has the required normalization, or that the resulting theory is UV complete. The Lorentzian principal symbol and causal domains must be derived from the signed physical system, not guessed from a positive Hilbert-space metric.

<a id="sec:ownership"></a>

# Theorem ownership and corpus placement

This paper is intended to prevent the same upstream theorem from being reproved in several downstream papers.

<div class="center">

| Result | Canonical owner | Use elsewhere |
|:---|:---|:---|
| Covariant residual Hessian and exact-zero normal square | This paper | Downstream encodings may cite; foundational Fixed Points stay independent |
| Repair flow to tangent heat semigroup | This paper | Wave–particle and stabilization papers may cite |
| Cohesive q79 realization and twist cancellation | This paper as synthesis; executable theorem packet as evidence | Source and bundle papers may cite |
| Repair descent and compatible functional calculus | This paper | Projection papers may import conclusion |
| Repair jet to formal graph tensors | This paper | Modal diagrammatics retains graph theorem ownership |
| Finite graded Wick and graph-projection theorem | Modal diagrammatics | Imported here without proof duplication |
| Fixed-point existence and convergence | Fixed Points I and successors | Imported here |
| Conditional wave–particle operator encoding | Wave–particle paper | Receives a structural source candidate here |
| Physical q79 endpoint and action | No completed owner yet | Research frontier, not a theorem in this paper |

</div>

The new result should therefore be added to the related papers by a concise cross-reference and status update, not by copying the proofs. This keeps the corpus readable and makes later corrections local.

<a id="sec:atlas-reference"></a>

# A common reference language without losing the source

The mathematical-language atlas records an extended search for a common preprojection description \[[50](#ref-MTTLanguageAtlas)\]. Its useful proposal is not that every physical object is the same matrix. It is that arithmetic, differential geometry, chain complexes, spectral operators and observables should be *compatible readouts of one specified source*. Different readouts deliberately forget different information. A finite character cannot recover an integral lift; cohomology forgets an acyclic determinant; a normal square forgets the signed first-order operator.

This section imports the atlas’s organizing contribution, not a new proof of each result collected there. The concrete repair, descent, transfer and q79 statements have their contextual homes in the preceding sections and the companion papers. The atlas is an evolving research notebook: its early inventories and successive *next* targets are dated checkpoints, not simultaneous assertions of the present frontier.

<a id="sec:atlas-linear"></a>

## Compatibility has an exact finite meaning

For a finite directed diagram, give each vertex a finite-dimensional Hilbert space $`H_v`$, and each edge $`e:u\to v`$ a specified linear map $`T_e:H_u\to H_v`$. Put
``` math
H_V=\bigoplus_v H_v,\qquad H_E=\bigoplus_{e:u\to v}H_v,\qquad
 (\delta x)_e=T_ex_u-x_v .
```
A compatible tuple is exactly an element of $`\ker\delta`$. With a positive-definite edge metric $`W`$, the compatibility operator is <a id="eq:atlas-compatibility"></a>
``` math
\begin{equation}
 L_D=\delta^\dagger W\delta,\qquad
 \ker L_D=\ker\delta,\qquad
 \Pi_D=I-\delta^\dagger(\delta\delta^\dagger)^+\delta .
 \tag{R1}
\end{equation}
```
The last expression is the orthogonal projector for the declared vertex inner product; $`+`$ denotes the Moore–Penrose inverse. Positivity gives the kernel identity, and a singular-value decomposition gives the projector formula. A merely semidefinite $`W`$ could hide discrepancies, so strict positivity matters.

For example, three scalar charts with identity transport around a cycle have $`L_D=3I-\mathbf1\mathbf1^T`$, $`\Pi_D=\mathbf1\mathbf1^T/3`$ and spectrum $`0,3,3`$. There is one common value, not three independent local values. This is the finite linear counterpart of the earlier Cech discussion, not a tensor-product multiplication of dimensions. Adding a specified holonomy can reduce that compatible subspace further.

If the smallest positive eigenvalue is $`\lambda_+>0`$, then <a id="eq:atlas-gap"></a>
``` math
\begin{equation}
 \|(I-\Pi_D)x\|
 \leq \lambda_+^{-1/2}\|W^{1/2}\delta x\| .
 \tag{R2}
\end{equation}
```
This is a conditioning estimate in these norms, not a physical mass gap or a selected Hull–Strominger contraction constant. Rescaling the edge metric rescales $`\lambda_+`$. To use an infinite-dimensional analogue one needs closed operators, common domains and closed-range or suitable coercivity hypotheses; the finite pseudoinverse cannot be used unboundedly without them.

<a id="sec:atlas-tangent"></a>

## A tangent direction is not automatically a parameter

The atlas informally associates the compatibility kernel modulo gauge with unresolved source directions. The precise local object is
``` math
H^1_{\rm def}=\ker(D\Phi_{s_*})/
                  \operatorname{im}(d_{\rm gauge}),
 \qquad D\Phi_{s_*}\,d_{\rm gauge}=0 .
```
This is a deformation tangent space. Its dimension counts actual nearby moduli only under additional regularity, integrability and quotient hypotheses. The scalar equation $`\Phi(x)=x^2=0`$ is a simple warning: $`D\Phi_0=0`$ has a one-dimensional kernel, although its real zero set is the single point $`0`$. Higher obstructions can remove tangent directions. Conversely discrete branches need not appear as tangent parameters at all. A gauge stabilizer also makes a naive subtraction of dimensions unreliable.

Nor does every modulus become an independent measured coupling. Source selection, boundary conditions, normalization and the observable map still matter. A rank-zero large-gauge kernel, a 33-dimensional interpolation family and a three-source dependency contract therefore answer different questions. They are not competing parameter counts. This keeps the adopted shared-primitive/profile result intact without asserting a zero-input prediction.

A nonzero residual at a trial point is likewise not a no-go theorem. For a linear affine system $`\delta x=b`$, an exact component of $`b`$ orthogonal to $`\operatorname{ran}\delta`$ certifies inconsistency. For a nonlinear problem one instead needs an exclusion bound over the declared domain. Failure of a search, one nonzero $`\beta_C`$, or a singular Jacobian cannot exclude every source in the corpus.

<a id="sec:atlas-arrows"></a>

## One source can have several inequivalent shadows

The useful common object is a diagram with explicitly typed maps and compatibility certificates. In a derived or stack-valued setting one may propose its homotopy limit. That notation alone constructs neither a physical point nor a positive Hilbert metric, action or measure. Ordinary equalizers suffice only when higher overlap data can legitimately be omitted. Gerbe-twisted descent, gauge stabilizers and higher products are reasons not to omit them here.

Three recurring examples explain what the arrows must retain. First, a pointed differential determinant or norm fiber includes the trivialization, not just the vanishing Chern class. The faithful $`S(U(3)\times U(2))`$ carrier packages the charge rule without requiring a universally available charge-one sixth-root line. Its representation theorem belongs to the SM encoding; it does not select the internal HYM background.

Second, one contraction can emit higher tree interactions and a complement determinant. Keeping only its projected state space loses the latter. The Hodge/BV and graph papers consequently need the same differential, pairing and eliminated block, not merely matching dimensions. Classical or finite BV identities do not supply a renormalized continuum measure.

Third, the flat shared differential line and a Cox grading are distinct actions. On the truncated label algebra
``` math
\mathbb C[u,v,s]/(u,v,s)^3
```
the degrees have dimensions $`1,3,6`$, and the quadratic labels split as $`s^2`$, $`\{us,vs\}`$, $`\{u^2,uv,v^2\}`$. These give the familiar $`1+2+3`$ filtration at this operator-label tier. The grading acts with weights $`0,1,2`$; a common scalar flat line acts uniformly. Tensoring the two preserves both, but does not identify them. In particular, the grading halfturn has signs $`+,-,+`$, whereas a scalar sign line acts by the same sign on all degrees. Neither construction makes ten ordinary spacetime dimensions or identifies compact phase with time.

<a id="sec:atlas-chronology"></a>

## Why the chronology must remain visible

Several apparent contradictions in the notebook are successive answers to different questions. A rank-one Hartshorne–Serre witness first showed a $`3\to7`$ harmonic jump; the later arbitrary-block calculation gives $`9-2k`$, $`k=\operatorname{rank}A`$, and does not select $`k=1`$ physically. The older 19-block augmented-Hodge pattern is retained as a skeleton; the complete residual permits 25 blocks, with the $`30+8\cdot9`$ character reduction only under its explicit neutral-external hypothesis. Later projective hidden-bundle and existential HYM results supersede historical hidden-HYM-open sentences without supplying the entire common physical endpoint.

The primitive eta9 graph route similarly progresses from curve arithmetic to marked maps, interpolation, an explicit equation, good-fiber reductions and characteristic-zero structural promotion. A number-field coefficient lift is not automatically a lift of all its marked graphs. An associated-graded Higgs field is not the full flat Gauss–Manin connection. The notebook’s partial transform-column counts are superseded by the later accepted finite calculations, not reopened as current work. Neither finite return coefficients nor a local chart certificate alone give integral monodromy, global path control or an analytic Deligne zero.

#### A marked obstruction has narrower scope.

The signed integral test in *Auditing Heterotic Flux Compactifications*, working version 10, excludes the unit and requires a factor of four in any annihilating multiple, conditional on the marked algebraic member, divisor comparison and period orbit hypotheses. This can rule out the proposed single line when that member and boundary are the ones required. It does not determine the order, provide a new trivialization or decide another endpoint. In particular the global endomorphism algebra of a supplied twisted complex does not furnish the rank-one object whose existence this test probes.

#### The finite algebra and a module on it.

On the framed cover write $`\mathcal A=\pi_*\mathcal O_C`$ and $`W=\ker\operatorname{Tr}`$. The centered evaluation into $`W^\vee`$ uses only the algebra: the map $`\operatorname{Sym}W\to\mathcal A`$ is onto because the unit and $`W`$ already span its underlying module. This remains true on the nonreduced fibres. It constructs a closed immersion of the cover, not a module realizing a prescribed twist on it. In particular the choice of shared plane selected by the embedding test in *Full Q79* supplies no descent isomorphisms for the prescribed spectral line. Replacing the latter by the former would discard the obstruction rather than evaluate it.

For the analytic question, this paper retains its earlier qualifications on quotient versus vanishing lattices and on Neron-model applicability. A characteristic-zero rank, rational edge class or auxiliary pencil cannot silently change the relevant integral lattice or physical spectral class. The detailed source-by-source review accompanying this version records these chronological distinctions; current authority is not inferred from the earliest status word in a frozen artifact.

## What would make the language successful?

The reference language earns its place when one specified object generates several previously independent readouts, or when a typed comparison rejects a false identification. The common shared-line construction, determinant-fiber charges, support-forced transgression, and common-source tree/loop calculation are examples at their stated tiers. They reduce duplicate work without declaring different geometries, operators or empirical inputs interchangeable.

The remaining physical task is consequently not to draw more arrows. It is to supply the selected geometry/action, analytic spectral comparison and compatible four-dimensional quantum construction specified in the frontier section. The language tells us which outputs then follow and which choices it still does not contain.

# Falsifiers and acceptance tests

The structural theorem is falsified in an application if any required map or domain fails. The physical interpretation fails if a stronger claim is made without its bridge. A candidate promotion should pass the following tests.

1.  **Defect source:** specify every residual row, bundle, connection, domain, and source hash.

2.  **Background:** prove whether the selected state has zero defect. If it does not, compute the residual Hessian correction.

3.  **Metric:** derive or explicitly declare the field and residual metrics; do not infer them from a categorical equivalence.

4.  **Descent:** verify the literal overlap maps, cocycles, and isometric/unitary compatibility.

5.  **Hodge domain:** prove self-adjointness, ellipticity or the appropriate hyperbolic replacement, and boundary conditions.

6.  **Projection:** verify reduction of the operator and preservation of the nonlinear residual jet, not only matching dimensions.

7.  **Action:** provide a Helmholtz/cyclic anchor or a fully typed multiplier/BV lift. Do not call the positive square the physical action.

8.  **Causality:** derive retarded, advanced, or Feynman prescriptions from the signed gauge-fixed operator and state.

9.  **Strata:** test Green and contraction bounds near every cohomology-rank jump.

10. **Numerics:** evaluate endpoint coefficients only after the same source has passed the structural tests.

These tests turn the paper into a research instrument. A failure identifies which arrow is missing; it does not send the program back to the beginning.

<a id="sec:frontier"></a>

# Frontier theorem

The later endpoint-factorization record organizes seven acceptance rows into three structured sources:

1.  **GAS**, geometry and action: the physical endpoint and signed upper action;

2.  **SYN**, spectral synthesis: the analytic intertwiner and compatible chain/product contraction data;

3.  **BV4**, a BV-compatible four-dimensional compactification.

Shared-line functional calculus and the Galerkin/Feshbach execution are then consequences of compatible GAS and SYN data, rather than two more independent source objects. Three structured sources are not three scalar parameters. None of the three complete physical packages is accepted in the cited record. This dependency reduction preserves the exact finite constructions while preventing another round of inventing independent kernels for already derived arrows.

The decisive next theorem is not another abstract Hessian statement. That part is now complete. It is a selected-source theorem of the following form.

<div class="conjecture">

**Conjecture 21** (Selected physical cohesive-source theorem). There exists a selected q79 Hull–Strominger endpoint $`s_*`$, represented either by a stable pure-bundle source or by a physically admitted cohesive source, together with:

1.  the full defect section $`\Phi_{\mathrm{phys}}`$ and a common Hermitian metric;

2.  the shared differential line and equivariant connections;

3.  a cyclic or BV variational structure whose Euler–Lagrange rows agree with the selected physical residual on a declared gauge slice;

4.  Lorentzian externalization, real structure, and causal domains; and

5.  a continuum-to-finite chain, product, Hodge, and normalization intertwiner with an error certificate.

At an exact endpoint, the positive repair operator is $`A_*=D\Phi_{\mathrm{phys}}^{\dagger}D\Phi_{\mathrm{phys}}`$, while the signed physical operator is obtained from the certified variational structure rather than inferred from $`A_*`$.

</div>

Proving this conjecture would connect the upper bundle geometry, cohesive deformation theory, shared phase, fixed points, wave kernels, finite q79 operators, and the signed physical theory without conflating them. It is a sharp target because every required object has a declared type and every invalid shortcut has already been removed.

# Discussion

## What has genuinely been gained

The main gain is upstream organization. The heat kernel is no longer merely an attractive analogy for coherence. Under the theorem’s hypotheses it is the exact tangent propagator of nonlinear defect repair. The harmonic sector is the kernel of the same Hessian. The spectral projector and local kernel come from its functional calculus. The formal repair vertices are higher derivatives of the same cost. Compatible projection preserves the whole package.

This makes several previously separate papers part of one coherent story:
``` math
\begin{gathered}
\text{closure defect and metric}
\longrightarrow
\text{repair flow},\\
\text{repair flow}
\longrightarrow
\text{Hodge Hessian},\\
\text{Hodge Hessian}
\longrightarrow
\text{heat, Green, and spectral kernels},\\
\text{higher repair jet}
\longrightarrow
\text{formal graph grammar},\\
\text{compatible projection}
\longrightarrow
\text{retained shadows}.
\end{gathered}
```

## What has not been gained

The same clarity exposes the missing physics. A positive normal square cannot tell us which first-order sign or phase nature uses. It cannot choose a Lorentzian causal prescription. It cannot distinguish a physical saddle from a repair minimum. It cannot supply a quantum state, a Born rule, or a renormalization scheme. These are not small numerical corrections; they are different typed structures.

The result is therefore neither “only mathematics” nor a completed theory of everything. It is a rigorous mathematical bridge that narrows the physical frontier. It tells us which downstream constructions are already forced once a selected source exists, and which ones still require genuinely new input.

## Why the cohesive route matters

The cohesive route is especially useful because it remains regular where an open-stratum bundle contraction fails. It allows the full derived object to carry a global differential, deformation algebra, and Hodge calculus without first pretending that the cohomology rank is constant. This may be the right preprojection language for MTT. It may also turn out to be only an auxiliary resolution of a physical pure-bundle endpoint. The present theorem permits both outcomes and gives a concrete test between them.

# Varying the interaction that transports the particle

There is an extra check on the source of the action. If matter is carried in a moving basis, the force is not obtained by differentiating a table of instantaneous eigenvalues. Compare two calculations. First vary the full action and eliminate the unobserved variables. Then carry the variables along the chosen embedding, include its derivative and vary the resulting action. A physical reduction must explain the agreement, including boundary data and any induced terms. Equality of two quadratic forms at one configuration cannot do this.

A useful example from \[[87](#ref-QMotion)\] takes the electric velocity $`E=w+dA`$, where $`d`$ is the infinitesimal orbit map and $`A`$ is the time connection. Let matter couple to $`A+{\cal T}E`$ with current $`\Xi`$, and use a positive electric coefficient $`\mu`$. An equivariant linear rule $`{\cal T}`$ changes the mechanical momentum to $`\pi=\mu E-{\cal T}^*\Xi`$. The Gauss equation still reads $`d^*\pi=\Xi`$. Charge conservation in canonical variables is therefore a poor test of whether matter follows the geometric frame.

The stronger test uses the same variation twice. A first particle acts through the derivative of the signed interaction. A later one tests the displacement after the first has left. With continuous release velocity and a positive kinetic tensor, a force paired with its own inverse-kinetic image has a fixed sign. This is the reason that silence in all the specified experiments contradicts a nonzero source in the short-product class of \[[87](#ref-QMotion)\]. A different smooth comparison can decouple them locally. To identify a physical action one must therefore give the moving interaction, not merely its symmetry, its equilibrium kernel or a conserved charge.

# How to test a common material derivative

Preserving the geometry at one instant and transporting it with one connection are different demands. The following comparison uses a short time segment, not a variation of the numerical profile. It complements the inverse result for many visits in \[[87](#ref-QMotion)\].

#### The term lost at a restart.

Let $`V_a`$ be a differentiable kinetic isometry, $`P_a=V_aV_a^*`$, and $`A_{b,a}=V_b^*\mathcal U(b,a)V_a`$ for the signed unitary evolution. Insert $`1-P_a`$ between two consecutive flights. Expanding the two adjacent factors gives
``` math
A_{a+h,a-h}-A_{a+h,a}A_{a,a-h}
       =-h^2 N_a^*N_a+o(h^2),\qquad
 N_a=(1-P_a)(H_aV_a-i\dot V_a).
```
In fact their leading normal factors are $`-ihN_a^*`$ and $`-ihN_a`$. The derivative belongs to the moving isometry, not just to the eigenvalues. An effective state can return the missing contribution. It must not be added a second time if the complementary dynamics was already eliminated exactly \[[86](#ref-QKernel)\].

#### An independent test using the fourth order.

Take one colour and two particles, launched on the right with uniform families and ordinary sheet $`I/\sqrt3`$ on both. Use the same phase letter $`C=R`$ on the two slots $`u,e`$, or the shift $`C=S`$ on $`d,n`$, with the ordered Jordan flips of \[[87](#ref-QMotion)\]. This is the constrained shape arc, not arbitrary mobile motion. Assume the Hilbert–Schmidt norm of each letter is constant on it, and only the prescribed left-left exchange in addition to the flips and material rates. Put
``` math
A_i=Y_i^*Y_i,\quad a_i=\operatorname{tr}A_i,\quad
 L=a_1+a_2,\quad Q=\sum_i\operatorname{tr}(A_i^2),
```
``` math
N=\|C\|^2/3,\quad J_C=\|(CC^*+C^*C)/2\|^2 .
```
Use Hilbert–Schmidt norms. Write the probability of return to the launch subspace as $`1-NLh^2/3+\Gamma_C h^4/24+o(h^4)`$. Then
``` math
\begin{align*}
 Z_C&=\frac{(9/2)\Gamma_C-(9N^2+J_C)Q-12N^2 a_1a_2}{L}\\
    &=\sum_i(a_i/L)\|\dot C+i[k_i,C]+i d_i C\|^2 ,
\end{align*}
```
where $`k_i`$ acts by commutator on the sheet and $`d_i`$ is an optional relative scalar rate, zero in the calibrated case. The comparison uses smooth evolution and the same time units throughout.

For a derivation, let $`E`$ insert the nine ordinary columns, $`P=EE^*`$, $`D=(1-P)HE`$, and $`H_0,H_1`$ be the two diagonal blocks relative to $`P`$. The freely pulled-back launch projector has constant squared norm and constant squared speed $`6NL`$. Differentiating these identities gives the zero cubic term and pairs its fourth derivative with the initial projector as the squared norm of the second derivative. The latter is
``` math
8\operatorname{tr}((D^*D)^2)+
                  2\|i\dot D-H_1D+DH_0\|^2 .
```
Here $`D^*D=N(A_1\otimes I+I\otimes A_2)`$. The second square splits into orthogonal differentiated single flips, traceless single-leg returns and a double flip. Their squared norms are $`L Z_C`$, $`3Q(J_C/3-N^2)`$ and $`4N^2a_1a_2`$. Divide by nine to obtain the displayed coefficient. The left-left current cannot yet contribute on these right inputs.

#### A sharp compatibility bound.

At the ordered mark fix the first link frame. In this example $`R=\left(\begin{smallmatrix}0&0&1\\1&1&0\\0&0&1\end{smallmatrix}\right)`$, $`S=\operatorname{diag}(0,-\bar\omega,-\omega)`$, $`\dot S=0`$ and
``` math
\dot R=iv T,\qquad
 T=\begin{pmatrix}1&0&0\\0&0&1\\1&0&-2\end{pmatrix}.
```
Suppose a single traceless Hermitian rate is used on both routes and both particles. Then
``` math
Z_R+Z_S\ge
 \begin{cases}
 (673/240)v^2&\text{with calibrated scalar rates},\\
 (437/210)v^2&\text{allowing independent scalar offsets}.
 \end{cases}
```
To reproduce the bound set $`v=1`$. The imaginary skew part of the Hermitian rate contributes independent nonnegative squares. The shift is normal, so its optimal scalar offset is zero. Write the real part as $`H=\left(\begin{smallmatrix}a&u&b\\u&c&f\\b&f&-a-c\end{smallmatrix}\right)`$. Minimize
``` math
\|T+[H,R]+d R\|^2 + 2u^2+2b^2+6f^2 .
```
With $`d=0`$ or free, respectively, the positive definite normal equations give the two numbers \[[88](#ref-RecordedChecks)\]. For independent offsets on identical legs the same minimum applies because the positive averaging weights sum to one. The bounds are tests of a proposed common rate at a specified speed, not a proposal to minimize this diagnostic as a new action. Passing a lower bound cannot establish that the rates coincide. In particular a common geometric input need not produce identical changes in the two letters.

# Conclusion

Closure is not represented here first as a static operator. It is represented by a nonlinear defect and the process that reduces its cost. The operator appears as the derivative of that process at an admissible state. Hodge theory, heat flow, Green response, spectral projection, local kernels, and formal repair graphs then follow as exact shadows of one source.

The result is strongest precisely because its boundary is explicit. At a nonzero-defect critical point the Hessian contains a residual correction. A derived equivalence is not automatically isometric. A global cohesive operator does not guarantee a uniform fiberwise Green family. A positive repair functional is not a signed action. A kernel is not automatically a quantum propagator. A descended basin map is not automatically unique actualization.

For q79, the cohesive Hartshorne–Serre benchmark now realizes the structural chain exactly after a Hermitian choice. The next leap is no longer to guess another operator. It is to select the physical endpoint, metric, cyclic or BV action, Lorentzian domains, and continuum-to-finite intertwiner from one source. If that is achieved, much of the downstream operator language will already be waiting as theorem rather than assumption.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Computational Evidence and Reproducibility

The universal proofs in this paper are analytic or finite algebraic. Their MTT-specific instantiations are pinned in the curated [MTT Results Reproduction repository](https://github.com/PeterNero/mtt-results-repro). The principal result records are:

- the q79 cohesive-superconnection record;

- the q79 Maurer–Cartan repair record;

- the local Cech–Hilbert and nonlinear repair-descent records;

- the covariant residual-Hessian record and nonzero-defect witness;

- the reversible–dissipative repair record;

- the repair-jet graph-functor record;

- the variational-anchor and multiplier-lift record;

- the cyclic Maurer–Cartan action-descent record; and

- the q79 string cyclic-cotangent boundary record.

Version 3 additionally imports:

- the explicit six-row/25-block compiler: `q79_v3w9_full_residual`;

- its conditional character reduction: `q79_rank102_qutrit_reduction`;

- the bounded transported-metric record: `preprojection_bht_transported_metric`;

- the endpoint factorization record, listed under
  `causal_base_q79_seven_row_endpoint_factorization_packet`.

Version 4 reviews `q79_continuum_finite_intertwiner_cutset`. Its exact intertwining conditions and rational witnesses are retained; its unqualified whole-projector gap estimate is corrected explicitly in the projection section. The frozen artifact remains unchanged for audit. The local Cech equalizer, nonlinear descent, nonzero-defect example and phase-loss and damping witnesses are explicitly compared in the current contextual integration ledger. These imports use the frozen result manifest at [`f141a20ea23c`](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results); the integration companion gives each artifact hash and manuscript location. Each record declares its theorem tier, source artifacts, verifier, zero-fit status, and nonpromotion guards. The exact witnesses use rational or symbolic arithmetic where stated. They do not select the physical q79 endpoint or supply measured values. The source TeX, generated Markdown, compiled PDF, metadata hashes, and version-provenance audit accompany this paper in the public MTT papers repository. The evidence snapshot used for Version 1 is commit `ba0874012246bb930677ebfa6f0a6eb33a57a8f0`.
<!-- END MTT MANAGED COMPUTATIONAL EVIDENCE -->

# References

<a id="ref-BerlineGetzlerVergne2004"></a>

\[1\] Nicole Berline, Ezra Getzler, and Michèle Vergne. *Heat Kernels and Dirac Operators*. Springer, Berlin, 2 edition, 2004.

<a id="ref-BismutShenWei2021"></a>

\[2\] Jean-Michel Bismut, Shu Shen, and Zhaoting Wei. Coherent sheaves, superconnections, and rrg, 2021.

<a id="ref-Block2005"></a>

\[3\] Jonathan Block. Duality and equivalence of module categories in noncommutative geometry i, 2005.

<a id="ref-BorneLaaroussi2021"></a>

\[4\] Niels Borne and Amine Laaroussi. Parabolic connections and stack of roots. <https://arxiv.org/abs/2201.00064>, 2021.

<a id="ref-BresslerEtAl2007"></a>

\[5\] Paul Bressler, Alexander Gorokhovsky, Ryszard Nest, and Boris Tsygan. Chern character for twisted complexes, 2007.

<a id="ref-BrinzanescuHalanayTrautmann2010"></a>

\[6\] Vasile Brinzanescu, Andrei D. Halanay, and Günther Trautmann. Vector bundles on non-kähler elliptic principal bundles, 2010.

<a id="ref-BrosnanPearlstein2009"></a>

\[7\] Patrick Brosnan and Gregory Pearlstein. Zero loci of admissible normal functions with torsion singularities. *Duke Mathematical Journal*, 150(1):77–100, 2009. <https://arxiv.org/abs/0803.3365>.

<a id="ref-BurkeUnital2018"></a>

\[8\] Jesse Burke. Strictly unital a-infinity algebras. <https://arxiv.org/abs/1801.06943>, 2018.

<a id="ref-CaldararuTwisted2000"></a>

\[9\] Andrei Căldăraru. Derived categories of twisted sheaves on elliptic threefolds. <https://arxiv.org/abs/math/0012083>, 2000.

<a id="ref-CattaneoMnev2008"></a>

\[10\] Alberto S. Cattaneo and Pavel Mnev. Remarks on chern–simons invariants. <https://arxiv.org/abs/0811.2045>, 2008.

<a id="ref-Costello2004"></a>

\[11\] Kevin Costello. Topological conformal field theories and calabi–yau categories, 2004.

<a id="ref-DGMS1975"></a>

\[12\] Pierre Deligne, Phillip Griffiths, John Morgan, and Dennis Sullivan. Real homotopy theory of kähler manifolds. *Inventiones Mathematicae*, 29:245–274, 1975.

<a id="ref-DotsenkoShadrinVallette2022"></a>

\[13\] Vladimir Dotsenko, Sergey Shadrin, and Bruno Vallette. Maurer–cartan methods in deformation theory: The twisting procedure, 2022.

<a id="ref-FriedmanMorganWitten1997"></a>

\[14\] Robert Friedman, John Morgan, and Edward Witten. Vector bundles and f theory. <https://arxiv.org/abs/hep-th/9701162>, 1997.

<a id="ref-GarciaRubioTiplerString2018"></a>

\[15\] Mario Garcia-Fernandez, Roberto Rubio, and Carl Tipler. Holomorphic string algebroids. <https://arxiv.org/abs/1807.10329>, 2018.

<a id="ref-GarciaRubioTiplerGauge2020"></a>

\[16\] Mario Garcia-Fernandez, Roberto Rubio, and Carl Tipler. Gauge theory for string algebroids. *Journal of Differential Geometry*, 128(1):77–152, 2024.

<a id="ref-GorokhovskySullivanXie2017"></a>

\[17\] Alexander Gorokhovsky, Dennis Sullivan, and Zhizhang Xie. Generalized euler classes, differential forms and commutative dgas. <https://arxiv.org/abs/1704.04308>, 2017.

<a id="ref-HuybrechtsTranscendental"></a>

\[18\] Daniel Huybrechts. Complex and real multiplication for k3 surfaces. <https://www.math.uni-bonn.de/people/huybrech/Transcent.pdf>. Simplicity of the transcendental Hodge structure; accessed September 2026.

<a id="ref-KellerAInfinity2001"></a>

\[19\] Bernhard Keller. Introduction to a-infinity algebras and modules. <https://arxiv.org/abs/math/9910179>, 2001.

<a id="ref-LuntsOrlov2009"></a>

\[20\] Valery A. Lunts and Dmitri O. Orlov. Uniqueness of enhancements for triangulated categories, 2009.

<a id="ref-MacaulayInverseSystems"></a>

\[21\] Macaulay2. Inversesystems: Macaulay’s inverse systems.

<https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/InverseSystems/html/index.html>. Divided-power conventions; accessed September 2026.

<a id="ref-MarklTransfer2004"></a>

\[22\] Martin Markl. Transferring A-infinity (strongly homotopy associative) structures, 2004.

<a id="ref-McKeanSinger1967"></a>

\[23\] H. P. McKean and I. M. Singer. Curvature and the eigenvalues of the laplacian. *Journal of Differential Geometry*, 1(1–2):43–69, 1967.

<a id="ref-Merkulov1998"></a>

\[24\] S. A. Merkulov. Strongly homotopy algebras of a kähler manifold. *International Mathematics Research Notices*, pages 153–164, 1999. Issue 3.

<a id="ref-PreprojectionAdmissibleTangent2026"></a>

\[25\] Peter Nero. Admissible tangent and radial no-go.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_admissible_tangent_radial_nogo), 2026. Finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-CBFAllArity2026"></a>

\[26\] Peter Nero. All-arity contraction-morphism source promotion.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_all_arity_source_promotion_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-UnifiedApolarOrbit2026"></a>

\[27\] Peter Nero. Apolar order-orbit superconnection.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/unified_source_g3gmu_apolar_superconnection/artifact.md), 2026. UST.G3GMU; finite algebraic source record; frozen snapshot f141a20ea23c.

<a id="ref-UnifiedQuotientDescent2026"></a>

\[28\] Peter Nero. Apolar quotient-bundle descent.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/unified_source_g3gmx_apolar_quotient_descent/artifact.md), 2026. UST.G3GMX; finite algebraic source record; frozen snapshot f141a20ea23c.

<a id="ref-UnifiedSocleDuality2026"></a>

\[29\] Peter Nero. Apolar quotient-socle-terminal duality.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/unified_source_g3gmy_socle_terminal_duality/artifact.md), 2026. UST.G3GMY; finite algebraic source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionCentralCurvature2026"></a>

\[30\] Peter Nero. Central curvature compression and identifiability.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_central_curvature_compression), 2026. Finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-UnifiedCoefficientFitting2026"></a>

\[31\] Peter Nero. Coefficient-presentation/pbw-fitting orbit.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/unified_source_g3gmt_coefficient_fitting_orbit/artifact.md), 2026. UST.G3GMT; finite algebraic source record; frozen snapshot f141a20ea23c.

<a id="ref-CBFTransferComparison2026"></a>

\[32\] Peter Nero. Cohesive repair compression and transfer comparison.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_cohesive_repair_compression_transfer_comparison_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionJordanLie2026"></a>

\[33\] Peter Nero. Common curvature jordan–lie splitting.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_common_curvature_jordan_lie), 2026. Finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-CBFCompression2026"></a>

\[34\] Peter Nero. Compression leakage and projected commutators.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_constraint_compression_leakage_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-MTTWaveParticle2026"></a>

\[35\] Peter Nero. A conditional operator encoding of wave–particle duality in mtt, 2026.

<a id="ref-PreprojectionCotangentReduction2026"></a>

\[36\] Peter Nero. Cotangent reduction and q79 bv compactification gate.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_cotangent_reduction_q79_bv_gate), 2026. Structural BV reduction source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionCurvedCharge2026"></a>

\[37\] Peter Nero. Curved charge and phase curvature.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_curved_charge_phase_curvature), 2026. Finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionMatterCompiler2026"></a>

\[38\] Peter Nero. Derived matter zero-mode compiler and one-higgs exotic-lifting gate.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_derived_matter_zero_mode_compiler), 2026. Scoped index/matter source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionIndexFirst2026"></a>

\[39\] Peter Nero. Equivariant index-first kernel compiler and positive-hessian chirality no-go.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_equivariant_index_first_kernel_compiler), 2026. Scoped index/matter source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionExplicitPencil2026"></a>

\[40\] Peter Nero. Explicit integer lefschetz pencil by good reduction.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_explicit_lefschetz_pencil/artifact.json), 2026. PREP.H4-T27; auxiliary-family scope except the class comparison; frozen snapshot f141a20ea23c.

<a id="ref-UnifiedNaturalRetraction2026"></a>

\[41\] Peter Nero. Factorial-apolar natural repair retraction.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/unified_source_g3gmw_natural_apolar_retraction/artifact.md), 2026. UST.G3GMW; finite algebraic source record; frozen snapshot f141a20ea23c.

<a id="ref-MTTFiniteModeCompanion"></a>

\[42\] Peter Nero. Finite-mode closure dynamics: Recurrence and certified channel bounds, 2026. Current canonical companion; the numbered Fixed Points foundations remain independent.

<a id="ref-MTTFixedPointsI2026"></a>

\[43\] Peter Nero. Fixed points i: Fixed points over multi-bundle manifolds, 2026.

<a id="ref-PreprojectionDeligneCutset2026"></a>

\[44\] Peter Nero. Global deligne-torsor and boundary-index cutset.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_global_deligne_torsor_cutset/artifact.json), 2026. PREP.H4-T22; auxiliary-family scope except the class comparison; frozen snapshot f141a20ea23c.

<a id="ref-Q79FittingDescent2026"></a>

\[45\] Peter Nero. Global fitting descent and spectral divisor match.

[Curated reproducibility record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_global_fitting_descent/artifact.json), 2026. Frozen source certificate; historical status text is not current authority.

<a id="ref-PreprojectionNilTransfer2026"></a>

\[46\] Peter Nero. Heisenberg–nil transfer and shared-line weights.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_heisenberg_nil_transfer), 2026. Local or finite source record; frozen snapshot f141a20ea23c.

<a id="ref-CBFHigherTransfer2026"></a>

\[47\] Peter Nero. Higher transfer jet filtration and all-arity nonvanishing.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_higher_transfer_jet_filtration_and_m5_feasibility_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-UnifiedPBWIntertwiner2026"></a>

\[48\] Peter Nero. Lane-syzygy/pbw-anomaly intertwiner.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/unified_source_g3gms_pbw_intertwiner/artifact.md), 2026. UST.G3GMS; finite algebraic source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionPencilLattice2026"></a>

\[49\] Peter Nero. Lefschetz-pencil lattice and local components.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_lefschetz_pencil_lattice/artifact.json), 2026. PREP.H4-T26; auxiliary-family scope except the class comparison; frozen snapshot f141a20ea23c.

<a id="ref-MTTLanguageAtlas"></a>

\[50\] Peter Nero. Mtt mathematical language atlas: Frozen research record.

<https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/mathematical_language_atlas/artifact.md>, 2026. Mixed-scope evolving notebook. Reviewed with chronological qualifications in the current paper.

<a id="ref-PreprojectionNestedWitten2026"></a>

\[51\] Peter Nero. Nested superconnection–witten repair.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_nested_witten_repair), 2026. Local or finite source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionNoncentralTransfer2026"></a>

\[52\] Peter Nero. Noncentral curved transfer and termination.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_noncentral_curved_transfer), 2026. Local or finite source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionBHTLocalization2026"></a>

\[53\] Peter Nero. Normalized bht derived matter localization and index orientation.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_normalized_bht_derived_matter_localization), 2026. Scoped index/matter source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionOrientationBV2026"></a>

\[54\] Peter Nero. Normalized-orientation bv product reduction and neutral-topology no-go.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_normalized_orientation_bv_reduction), 2026. Structural BV reduction source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionPositiveNested2026"></a>

\[55\] Peter Nero. Positive noncentral nested transfer.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_positive_noncentral_nested_transfer), 2026. Local or finite source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionLerayDD2026"></a>

\[56\] Peter Nero. Primitive leray characteristic and trivialization torsor.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_primitive_leray_dd/artifact.json), 2026. PREP.H4-T25; auxiliary-family scope except the class comparison; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionBCLift2026"></a>

\[57\] Peter Nero. q79 bott-chern maurer-cartan lift and cohesive comparison boundary.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_bott_chern_mc_lift), 2026. Conditional constructor and role-reduction record; frozen snapshot f141a20ea23c.

<a id="ref-q79two"></a>

\[58\] Peter Nero. The Q79 construction in modal triplet theory. Manuscript 7, Sec. 15, pp. 28–31, private review draft, 24 December, 2026.

<a id="ref-Q79PathwiseRepair2026"></a>

\[59\] Peter Nero. q79 hessian spectral trajectory and deterministic repair cutset.

[Curated reproducibility record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_pathwise_repair_trajectory/artifact.json), 2026. Frozen source certificate; historical status text is not current authority.

<a id="ref-PreprojectionQ79Hirsch2026"></a>

\[60\] Peter Nero. q79 hirsch-extension transfer and interaction location.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_q79_hirsch_transfer), 2026. Structural or rational-topology source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionMatterTheta2026"></a>

\[61\] Peter Nero. q79 matter-curve theta gate and graph-prym mirror no-go.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_matter_curve_theta_gate), 2026. Scoped index/matter source record; frozen snapshot f141a20ea23c.

<a id="ref-Q79IntertwinerCutset2026"></a>

\[62\] Peter Nero. q79 same-source continuum-to-finite intertwiner cutset.

<https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_continuum_finite_intertwiner_cutset>, 2026. Frozen result q79_continuum_finite_intertwiner_cutset, snapshot f141a20ea23c. The whole-projector gap estimate requires the correction in the present paper.

<a id="ref-PreprojectionStringConstructor2026"></a>

\[63\] Peter Nero. q79 string-algebroid promotion functor.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_string_algebroid_promotion), 2026. Conditional constructor and role-reduction record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionTopologyLifting2026"></a>

\[64\] Peter Nero. q79 topology-mode lifting index obstruction and sharp cyclic witness.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_topology_mode_lifting_obstruction), 2026. Exact graded topology obstruction and finite witness; frozen snapshot f141a20ea23c.

<a id="ref-CBFWeylMonodromy2026"></a>

\[65\] Peter Nero. q79 weyl–koszul monodromy and quarter-turn cohomology intertwiner.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_weyl_koszul_monodromy_c4_cohomology_intertwiner_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionCentralQutrit2026"></a>

\[66\] Peter Nero. Qutrit central extension witness.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_qutrit_central_extension_witness), 2026. Finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-Q79BK3Kernel2026"></a>

\[67\] Peter Nero. Real-structure rank-zero large-gauge kernel on the selected q79 k3.

[Curated reproducibility record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/q79_bk3_rank_zero_kernel/artifact.json), 2026. Frozen source certificate; historical status text is not current authority.

<a id="ref-CBFGaugeDescent2026"></a>

\[68\] Peter Nero. Repair fixed-point gauge descent.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_repair_fixedpoint_gauge_descent_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionRestrictedNested2026"></a>

\[69\] Peter Nero. Restricted nested-repair transfer.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_restricted_nested_transfer), 2026. Local or finite source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionAffineGM2026"></a>

\[70\] Peter Nero. Root-stack affine gauss-manin compression.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_root_stack_gauss_manin_compression/artifact.json), 2026. PREP.H4-T28; auxiliary-family scope except the class comparison; frozen snapshot f141a20ea23c.

<a id="ref-UnifiedSelectedRetraction2026"></a>

\[71\] Peter Nero. Selected apolar quotient repair retraction.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/unified_source_g3gmv_apolar_repair_retraction/artifact.md), 2026. UST.G3GMV; finite algebraic source record; frozen snapshot f141a20ea23c.

<a id="ref-CBFWeylHodge2026"></a>

\[72\] Peter Nero. Selected finite weyl–koszul hodge and interaction cutset.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_selected_finite_weyl_koszul_hodge_and_interaction_cutset_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-CBFSignedJet2026"></a>

\[73\] Peter Nero. Signed-edge first-jet selection and harmonic-ideal quotient.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_signed_edge_first_jet_harmonic_ideal_quotient_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionSingleCharge2026"></a>

\[74\] Peter Nero. Single-charge factorization.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_single_charge_factorization), 2026. Finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionSmoothDD2026"></a>

\[75\] Peter Nero. Smooth-family dd survival and support-gysin splitting.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_smooth_family_dd_survival/artifact.json), 2026. PREP.H4-T24; auxiliary-family scope except the class comparison; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionSpectralRanks2026"></a>

\[76\] Peter Nero. Spectral-class hodge ranks and eta9 compiler reuse.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_spectral_class_rank_separation/artifact.json), 2026. PREP.H4-T29; auxiliary-family scope except the class comparison; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionUnitalCurvature2026"></a>

\[77\] Peter Nero. Strict-unital curvature as coefficient.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_strict_unital_curvature_extension), 2026. Local or finite source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionCalabiRoles2026"></a>

\[78\] Peter Nero. String-algebroid calabi moment-map reduction.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_string_algebroid_moment_map_reduction), 2026. Conditional constructor and role-reduction record; frozen snapshot f141a20ea23c.

<a id="ref-CBFResponseMthree2026"></a>

\[79\] Peter Nero. Symmetric response retraction and transferred ternary product.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_symmetric_response_retraction_transferred_m3_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-CBFResponseMfour2026"></a>

\[80\] Peter Nero. Symmetric response transferred quartic product.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_symmetric_response_transferred_m4_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-CBFSymmetricWeyl2026"></a>

\[81\] Peter Nero. Symmetric weyl calculus and isometric retraction.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/causal_base_q79_symmetric_weyl_calculus_isometric_retraction_packet), 2026. Exact finite or structural source record; frozen snapshot f141a20ea23c.

<a id="ref-UnifiedTerminalChain2026"></a>

\[82\] Peter Nero. Terminal-koszul-socle chain map.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/unified_source_g3gmz_terminal_socle_chain_map/artifact.md), 2026. UST.G3GMZ; finite algebraic source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionMoritaDescent2026"></a>

\[83\] Peter Nero. Twisted-morita overlap descent and rank-102 compiler.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_twisted_morita_overlap_descent), 2026. Structural or rational-topology source record; frozen snapshot f141a20ea23c.

<a id="ref-PreprojectionIncidenceDD2026"></a>

\[84\] Peter Nero. Universal-incidence dd persistence.

[Frozen curated source record](https://github.com/PeterNero/mtt-results-repro/blob/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7/release/results/preprojection_h4_q79_universal_incidence_dd_persistence/artifact.json), 2026. PREP.H4-T23; auxiliary-family scope except the class comparison; frozen snapshot f141a20ea23c.

<a id="ref-MTTDiagrammatics2026"></a>

\[85\] Peter Nero. Universal perturbative graph structure: A typed modal diagrammatics and its quantum boundary, 2026.

<a id="ref-QKernel"></a>

\[86\] P. Nero, *Coherent-Sector Reduction in Modal Triplet Theory: Feshbach Control, Projector Stability, and Local Universality*, Zenodo, version 6 (2026). <https://doi.org/10.5281/zenodo.18261353>.

<a id="ref-QMotion"></a>

\[87\] P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468>.

<a id="ref-RecordedChecks"></a>

\[88\] P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>.

<a id="ref-PTVV2011"></a>

\[89\] Tony Pantev, Bertrand Toën, Michel Vaquié, and Gabriele Vezzosi. Shifted symplectic structures, 2011.

<a id="ref-PlenioKnight1998"></a>

\[90\] Martin B. Plenio and Peter L. Knight. The quantum-jump approach to dissipative dynamics in quantum optics. *Reviews of Modern Physics*, 70:101–144, 1998. <https://arxiv.org/abs/quant-ph/9702007>.

<a id="ref-Quillen1985"></a>

\[91\] Daniel Quillen. Superconnections and the chern character. *Topology*, 24(1):89–95, 1985.

<a id="ref-SchnellTube2009"></a>

\[92\] Christian Schnell. Primitive cohomology and the tube mapping. <https://arxiv.org/abs/0711.3927>, 2009. Rational primitive injection; integral lattice qualification.

<a id="ref-SchnellNeron2010"></a>

\[93\] Christian Schnell. Complex-analytic neron models for arbitrary families of intermediate jacobians. <https://arxiv.org/abs/0910.0662>, 2010. Polarized variations of weight minus one; not an automatic degree-two gerbe model.

<a id="ref-SchwarzBV1992"></a>

\[94\] Albert Schwarz. Geometry of batalin–vilkovisky quantization. <https://arxiv.org/abs/hep-th/9205088>, 1992.

<a id="ref-StacksFitting"></a>

\[95\] The Stacks Project Authors. Fitting ideals. <https://stacks.math.columbia.edu/tag/07Z6>. Tag 07Z6; presentation independence and base change; accessed September 2026.

<a id="ref-StacksResolutionComparison"></a>

\[96\] The Stacks Project Authors. Lemma 10.71.4: Lifting maps between resolutions. <https://stacks.math.columbia.edu/tag/00LS>. Tag 00LS; accessed September 2026.

<a id="ref-Voronov2003"></a>

\[97\] Theodore Voronov. An alternative form of the helmholtz criterion in the inverse problem of calculus of variations, 2003.

<a id="ref-Wei2015"></a>

\[98\] Zhaoting Wei. Twisted complexes on a ringed space as a dg-enhancement of the derived category of perfect complexes, 2015.

<a id="ref-Wei2018"></a>

\[99\] Zhaoting Wei. Descent of dg cohesive modules for open covers on complex manifolds, 2018.

<a id="ref-Wick1950"></a>

\[100\] G. C. Wick. The evaluation of the collision matrix. *Physical Review*, 80:268–272, 1950.

<a id="ref-WittenMorse1982"></a>

\[101\] Edward Witten. Supersymmetry and morse theory. *Journal of Differential Geometry*, 17(4):661–692, 1982.

<a id="ref-Witten1992"></a>

\[102\] Edward Witten. Chern–simons gauge theory as a string theory, 1992.
