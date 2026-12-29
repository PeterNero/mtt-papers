---
abstract: |
  A stationary source on a three-level Weyl system has zero linear overlap with a particular fast mode. We ask how much energy that mode receives when the system starts at the unforced equilibrium. The kinetic metric and a symmetric comparison defining the restoring potential need not agree. We prove a uniform weak-forcing formula on inverse-coupling time intervals. Two scalar first derivatives of metrics determine the leading energy fraction. When they agree and are nonzero, its first peak is $`1/36`$ of the initial energy above the displaced equilibrium, independently of higher derivatives. With the same linearized data, explicit positive comparisons give every leading peak from zero to $`1/9`$. The proof uses the change of the fast Hessian at the displaced equilibrium and the absence of quadratic frequency resonances. Two different repair metrics can give the same peak but different transfer times. The finite source and its triangular structure come from the Q79 model. The choice of a conservative dynamics is an assumption; the result does not identify a cosmological energy fraction. A comparison with a source produced by a particle distinguishes transfer from a stationary drive and detection of a residual displacement.
current_version: "0.5"
date: 29 December 2026
generated_from_main_tex_sha256: f694dcdcee893a0050b9ee5c61895e191533b5df088c2c4095605c7f511122c3
paper_id: resonant-transfer
release_state: edition
title: "Resonant Transfer in a Three-Sheet Closure Model: How two local metrics control an initially invisible response"
author:
- Peter Nero
---

# Revision note: Version 0.5

**Supersedes.** Version 0.4.

**Reason.** A detectable response to an earlier geometric disturbance need not realize the stationary drive in the transfer law.

**Resolution.** Specify how the source, intervening evolution and final energy measurement would have to be matched.

**Retained content.** The weak-drive error estimate, peak law and timing counterexamples are unchanged.

**Remaining boundary.** The particle source has not been identified with the normalized stationary forcing of this comparison.

# The question

Imagine placing a stationary particle in a medium at rest. The particle shifts the preferred geometry. Even if the particle stays in its energy eigenstate, the initial geometry need not be the new equilibrium. Can that mismatch feed a direction orthogonal to the particle’s linear force?

In the finite system considered here, the directly excited fast direction and a direction invisible to first order have the same frequency. A weak perturbation of their joint Hessian can therefore have a large effect on the *partition* of a small excess energy. The question is which perturbation to use. A kinetic term written in a positive amplitude and one written in its square can agree in the linear theory without defining the same dynamics.

We give an explicit answer for the phase block of the Q79 construction in Modal Triplet Theory (MTT). The argument uses only the matrices below. Two choices enter: how to measure a velocity and how to compare a configuration with its two Weyl translates. Identical local calibrations imply a common leading peak, but not a common time to reach it. We also give counterexamples to any inference of that peak from the free spectrum alone.

**Relation to earlier work.** Metrics induced by divergences and the special role of symmetric divergences are standard in information geometry . The commuting Fisher metric, its quantum extensions and the square-root embedding are discussed in . The equal-weight log-determinant cost is the S-divergence . We do not claim new characterizations of these metrics or a new general principle of beating. The calculation here is the dependence of the transfer law for this specified source on two independent comparison geometries. We prove the necessary local expansions and long-time estimate directly.

# A finite source and its blind direction

Use indices $`0,1,2`$ modulo three, $`\omega=\exp(2\pi i/3)`$, $`Xe_j=e_{j+1}`$ and $`Ze_j=\omega^j e_j`$. Write $`\tau=\operatorname{Tr}/3`$, $`\langle A,B\rangle=\operatorname{Re}\tau(A^\dagger B)`$ and $`\mathcal QB=B-\tau(B)I`$. For $`\rho_J=\operatorname{Ad}_J`$ set
``` math
\begin{equation}
\label{L}
 L=\sum_{J=X,Z}(I-\rho_J)^*(I-\rho_J).
\end{equation}
```
Here the adjoint is for the trace inner product. On $`Z^jX^k`$ the eigenvalue is $`3({\bf1}_{j\ne0}+{\bf1}_{k\ne0})`$, by the order-three character identity $`|1-\omega|^2=3`$.

The stationary source will use the phase coefficient of the Q79 finite particle operator :
``` math
R=(2I+2Z-X-X^2-\omega^2ZX-\omega ZX^2)/3.
```
To see how a scalar source can arise, take a Hermitian profile $`B`$ with $`\tau B^2=1`$. The isometry $`\psi\mapsto B\otimes\psi`$ compresses the Jordan action $`Y\mapsto(RY+YR)/2`$ on the coefficient factor to $`z=\tau(RB^2)`$. In the paired block $`\left(\begin{smallmatrix}0&\bar z\\z&0\end{smallmatrix}\right)`$ the positive eigenvalue is $`z`$ whenever $`z`$ is real and positive. We will work precisely on such a real patch. The varying isometry is a model choice, not a consequence of the fixed harmonic embedding.

Let $`p=(1,1,1)^t/\sqrt3`$. From now on matrices are expressed in the frame $`p,Zp,Z^2p`$. In it $`X=\operatorname{diag}(1,\omega^2,\omega)`$, $`Z`$ cycles forward, and with $`E_{ij}`$ the matrix units,
``` math
\begin{equation}
\label{chain}
 N=\operatorname{diag}(0,1,1),\quad U=E_{10},\quad V=E_{21},\quad
 R=N+E,\qquad E=U+V .
\end{equation}
```
In particular $`E^3=0`$, $`E^2=[V,U]=E_{20}`$. With $`\{A,B\}=AB+BA`$, one obtains
``` math
2\{N,E\}-3E=V-U.
```
The plane projector counts one endpoint of the first link and two of the second. The difference between the links is therefore available to a second application even though the source itself contains their sum.

Set $`\mathcal H`$ equal to the real symmetric traceless matrices in this frame and put
``` math
G=(R+R^t)/2-2I/3,\qquad
 H=\tfrac{\sqrt3}{2}(V-U+V^t-U^t).
```
On $`\mathcal H`$, $`L`$ acts by 3 on traceless diagonals and the common off-diagonal mean, and by 6 on the two-dimensional space of off-diagonal differences. In fact $`Z`$ cycles the entries while the $`X`$ term contributes 3 on each off-diagonal. Write $`G=G_3+G_6`$ for this spectral decomposition. Direct multiplication gives
``` math
\begin{equation}
\label{basis}
 \|G_3\|^2=4/9,\quad \|G_6\|^2=1/9,\quad
 A=3G_6=\begin{pmatrix}0&1/2&-1\\1/2&0&1/2\\-1&1/2&0\end{pmatrix}.
\end{equation}
```
Then $`(A,H)`$ is an orthonormal basis of the fast space and $`\langle G,H\rangle=0`$. We call $`H`$ blind only in this linear sense. It is the real direction of the complex difference $`\omega^2ZX-\omega ZX^2=i\sqrt3(V-U)`$. The imaginary companion is not excited in the real system below.

# Two local comparisons

The affine density coordinate is $`a`$ with $`h=I+2a>0`$, $`a`$ traceless Hermitian. Thus $`\tau h=1`$ and $`B=\sqrt h`$ is one possible profile. A comparison $`\mathcal D(a,b)`$ will mean a smooth, nonnegative function near $`(0,0)`$, symmetric under interchange, zero on the diagonal, invariant under simultaneous unitary conjugation and complex conjugation, with
``` math
\mathcal D(a,a+v)=\tfrac12 g_a(v,v)+O(\|v\|^3),
 \qquad g_0(v,v)=\|v\|^2 .
```
We require $`g`$ positive definite locally. The kinetic metric $`g^c`$ can be any smooth metric with these invariances and normalization; the repair comparison $`\mathcal D_d`$ induces a possibly different metric $`g^d`$. Their scalar labels are defined by the following lemma.

<div id="jet" class="lemma">

**Lemma 1** (First derivatives). *For each such metric there is a real number $`c`$ with
``` math
\begin{equation}
\label{metric}
 g^c_a(v,v)=\|v\|^2-2c\,\tau(av^2)+O(\|a\|^2\|v\|^2).
\end{equation}
```
For a comparison inducing $`g^d`$,
``` math
\begin{equation}
\label{contrast}
 \mathcal D_d(a,b)=\tfrac12\|a-b\|^2
 -\tfrac d2\tau((a+b)(a-b)^2)+O((\|a\|+\|b\|)^4).
\end{equation}
```*

</div>

<div class="proof">

*Proof.* Diagonalize $`v`$. Diagonal unitary invariance removes off-diagonal entries of $`a`$ from the term linear in $`a`$. The remaining polynomial is permutation invariant, of bidegree $`(1,2)`$. Grouping indices according to coincidences and using both trace constraints reduces it to a multiple of $`\sum a_i v_i^2`$. This polynomial is nonzero for suitable traceless diagonal matrices. For the second assertion use midpoint and difference coordinates. The comparison is even in the difference and vanishes at zero difference. Its quadratic term there is half the induced metric at the midpoint, giving <a href="#contrast" data-reference-type="eqref" data-reference="contrast">[contrast]</a>. ◻

</div>

Define the potential and Lagrangian on the real slice $`\mathcal H`$ by
``` math
\begin{align}
 V_d(a)&=\sum_{J=X,Z}\mathcal D_d(a,\rho_J a),\qquad
 F(a)=2\langle G,a\rangle, \label{defV}\\
 \mathcal L_\varepsilon&=\tfrac12 g^c_a(\dot a,\dot a)-V_d(a)-\varepsilon F(a).
 \label{action}
\end{align}
```
The comparison is evaluated on Hermitian matrices even if an edge leaves the real slice. Complex conjugation sends $`\rho_X`$ to $`\rho_X^{-1}`$ and fixes $`\rho_Z`$; invariance and symmetry make the edge sum real-slice invariant. The source is real-slice invariant as well. The slice is therefore dynamically consistent. On it $`z=2/3+F(a)`$ is real and positive near zero, so a stationary positive state suffices. We discard the constant $`2\varepsilon/3`$. Here $`\varepsilon>0`$ is dimensionless, and time is in units fixed by <a href="#L" data-reference-type="eqref" data-reference="L">[L]</a>. The source is held constant and the initial values are $`a(0)=\dot a(0)=0`$.

# Transfer law

Write $`\Omega=\sqrt6`$ and let $`E_{\rm exc}`$ be the conserved energy above the local minimum of $`V_d+\varepsilon F`$ near zero. For the blind direction use the leading harmonic reading
``` math
q=\langle H,a\rangle,\qquad E_H=(\dot q^2+6q^2)/2.
```
At higher order this is not a separately conserved energy. Changing to other smooth coordinates tangent to the identity, or measuring relative to the nearby equilibrium, changes the energy ratio below by $`O(\varepsilon)`$ only.

Define the three combinations
``` math
u=8c-11d,\qquad v=\sqrt3(5d-4c),\qquad
 \Delta=\tfrac13\sqrt{u^2+v^2}.
```
The first two measure detuning and mixing, respectively. Their length sets the splitting of the perturbed squared frequencies.

<div id="main" class="theorem">

**Theorem 2** (Two-parameter transfer law). *Fix the kinetic metric and repair comparison in <a href="#action" data-reference-type="eqref" data-reference="action">[action]</a>. For sufficiently small $`\varepsilon>0`$ the rest solution stays near zero and $`E_{\rm exc}=\varepsilon^2/3+O(\varepsilon^3)`$. For each fixed $`S>0`$, uniformly for $`0\le t\le S/\varepsilon`$, if $`\Delta>0`$ then
``` math
\begin{equation}
\label{result}
 \boxed{\quad\frac{E_H(t)}{E_{\rm exc}}=
 \frac{1}{9}\,\frac{v^2}{u^2+v^2}
 \sin^2\!\left(\frac{\varepsilon\Delta t}{4\Omega}\right)
 +O_S(\varepsilon).\quad}
\end{equation}
```
For $`c=d=0`$ the ratio is $`O_S(\varepsilon^2)`$. The same improved bound holds when $`v=0`$ and $`u\ne0`$.*

</div>

<div id="matched" class="corollary">

**Corollary 3** (Matched comparisons). *If $`c=d\ne0`$, the leading peak is $`1/36`$, first reached by the leading envelope at $`t=\pi\sqrt3\,\Omega/(|c|\varepsilon)`$. In particular, on every window containing that time the supremum is $`1/36+O_S(\varepsilon)`$. Equality of the two comparison functions away from the origin is unnecessary.*

</div>

The theorem concerns a weak-coupling window, not a supremum over all time. Its estimates are for fixed comparisons, not uniform in a family approaching $`\Delta=0`$ with $`\varepsilon`$.

## The equilibrium and its fast Hessian

Lemma <a href="#jet" data-reference-type="ref" data-reference="jet">1</a> gives
``` math
\begin{equation}
\label{cubic}
 V_d(a)=\tfrac12\langle a,La\rangle-\tfrac d2\tau((La)a^2)+O(\|a\|^4).
\end{equation}
```
For each edge put $`b=\rho_J a`$. Cyclicity of the trace gives $`\tau((a+b)(a-b)^2)=2\tau(a^3)-\tau(a^2 b)-\tau(a b^2)`$, which is $`\tau([(2I-\rho_J-\rho_J^{-1})a]a^2)`$. This derivation does not assume that $`a`$ and $`b`$ commute.

Write $`W=L^{-1}G=G_3/3+G_6/6`$ on $`\mathcal H`$. By the implicit function theorem the displaced minimum is $`a_*=-2\varepsilon W+O(\varepsilon^2)`$. Initial energy is zero in <a href="#action" data-reference-type="eqref" data-reference="action">[action]</a>, while the minimum is $`-2\varepsilon^2\langle G,W\rangle+O(\varepsilon^3)`$. This proves the claimed excess by <a href="#basis" data-reference-type="eqref" data-reference="basis">[basis]</a>. On a fixed small ball, $`V_d`$ is bounded below by a positive multiple of $`\|a\|^2`$ and the kinetic metric is uniformly positive. Energy conservation precludes exit and gives $`\|a\|+\|\dot a\|=O(\varepsilon)`$ for all time. This also justifies the positive branch of the particle coefficient.

The squared-frequency operator at the new minimum is the metric inverse times the Hessian of the full potential. Since its gradient vanishes, the Hessian here needs no connection correction. Equivalently use the symmetric matrix obtained by placing a metric inverse square root on both sides. On the fast space the first-order correction is the change of the Hessian *minus six times* the change of the metric, in both cases per unit $`\varepsilon`$.

For a real matrix $`B`$ let $`T_B`$ denote the compression of $`\{B,\cdot\}`$ to $`(A,H)`$. Differentiating <a href="#cubic" data-reference-type="eqref" data-reference="cubic">[cubic]</a> at $`a_*`$ on two fast vectors gives the correction $`d(T_G+12T_W)`$. Indeed one derivative can strike $`La`$, and $`L`$ acts by 6 on each fast argument. By <a href="#metric" data-reference-type="eqref" data-reference="metric">[metric]</a> the metric correction is $`2cT_W`$. Thus the required matrix is
``` math
\begin{equation}
\label{M}
 M=dT_G+12(d-c)T_W,\qquad
 T_G=\frac16\begin{pmatrix}-5&\sqrt3\\ \sqrt3&1\end{pmatrix},
 \qquad
 T_W=\frac1{18}\begin{pmatrix}-4&\sqrt3\\ \sqrt3&0\end{pmatrix}.
\end{equation}
```
For example $`(T_W)_{12}=\tau(W\{A,H\})`$. The diagonal difference of $`M`$ is $`u/3`$, twice its off-diagonal entry is $`v/3`$, and the eigenvalue gap is $`\Delta`$.

Using the unshifted Hessian would miss the transfer. Using the shifted potential Hessian alone would make the answer coordinate dependent. In particular the linearity of $`F`$ in $`a`$ does not imply a vanishing perturbation of the frequencies.

## Accuracy over the first transfer cycle

<div id="nonres" class="lemma">

**Lemma 4** (Quadratic terms). *Let $`r`$ be the displacement from $`a_*`$ in constant linear coordinates orthonormal for $`g^c_{a_*}`$, chosen by its positive square root. Let $`K_\varepsilon`$ be the symmetric squared-frequency matrix above. On $`0\le t\le S/\varepsilon`$, the solution and its first derivative differ by $`O_S(\varepsilon^2)`$ from those of $`\ddot r+K_\varepsilon r=0`$ with the same initial conditions.*

</div>

<div class="proof">

*Proof.* Put $`Y=(r,\dot r)`$, and let $`B_\varepsilon`$ be the first-order linear oscillator matrix. Smoothness gives $`\dot Y=B_\varepsilon Y+P_2(Y,Y)+O(\varepsilon^3)`$ along this orbit, where $`P_2`$ is the quadratic Taylor term at $`\varepsilon=0`$. Replacing the actual quadratic coefficients by these costs only $`O(\varepsilon^3)`$ by the energy bound. This includes the velocity terms from the metric.

The eigenvalues of $`B_0`$ are $`i`$ times members of $`\{\pm\sqrt3,\pm\sqrt6\}`$. No sum of two members is a third. In a complex eigenbasis set $`Y=Z_0+B(Z_0,Z_0)`$, choosing the coefficient of $`B`$ for inputs $`j,k`$ and output $`h`$ to be the corresponding coefficient of $`P_2`$ divided by $`\lambda_j+\lambda_k-\lambda_h`$, where the $`\lambda`$’s are the eigenvalues of $`B_0`$. Conjugate coefficients give a real local change. Substitution cancels the quadratic terms at zero coupling. Since $`B_\varepsilon-B_0=O(\varepsilon)`$, the remaining error in the transformed equation is $`O(\varepsilon^3)`$. The propagator of $`B_\varepsilon`$ is uniformly bounded because $`K_\varepsilon`$ is symmetric uniformly positive. Variation of constants for time $`S/\varepsilon`$, followed by undoing the change at both ends, proves the claim. ◻

</div>

## Energy readout

<div class="proof">

*Proof of Theorem <a href="#main" data-reference-type="ref" data-reference="main">2</a> and Corollary <a href="#matched" data-reference-type="ref" data-reference="matched">3</a>.* It remains to evaluate Lemma <a href="#nonres" data-reference-type="ref" data-reference="nonres">4</a>. The fast and slow spectral projectors of $`K_\varepsilon`$ differ from those of $`L`$ by $`O(\varepsilon)`$, by the resolvent identity on circles around 6 and 3. Project the old orthonormal bases and orthonormalize to obtain an orthogonal change $`I+O(\varepsilon)`$. Its commutator with $`L`$ has zero diagonal blocks at first order, so the fast block is $`6I_2+\varepsilon M+O(\varepsilon^2)`$. The initial fast displacement is $`2\varepsilon G_6/6+O(\varepsilon^2)=\varepsilon A/9+O(\varepsilon^2)`$ with zero velocity. The shift $`a_*`$ has no order-$`\varepsilon`$ component along H.

The square root of the fast block is $`\Omega I_2+\varepsilon M/(2\Omega)+O(\varepsilon^2)`$. Dropping the last term changes the fast position and velocity by $`O_S(\varepsilon^2)`$: the phase error is $`O_S(\varepsilon)`$ and the amplitude is $`O(\varepsilon)`$. This estimate follows also by Duhamel’s formula for the two unitary exponentials. The changes of basis contribute only $`O(\varepsilon^2)`$. Thus $`q`$ is the second coordinate of
``` math
\frac{\varepsilon}{9}\cos\!\left[t\left(\Omega I_2+
                       \frac{\varepsilon M}{2\Omega}\right)\right]
 \binom10
```
to the same accuracy, including one derivative. For $`\Delta>0`$ set $`J=(2M-\operatorname{Tr}(M) I_2)/\Delta`$. Then $`J^2=I_2`$ and $`J_{21}=v/\sqrt{u^2+v^2}`$ (one-based matrix indices). Consequently
``` math
q=-\frac{\varepsilon}{9}J_{21}
 \sin\!\left[\left(\Omega+\frac{\varepsilon\operatorname{Tr}M}{4\Omega}\right)t\right]
 \sin\!\left(\frac{\varepsilon\Delta t}{4\Omega}\right)+O_S(\varepsilon^2).
```
In the energy, differentiation of the slow sine contributes only at order $`\varepsilon^3`$ or smaller. Combining the fast sine and cosine squares gives the initial fast energy $`\varepsilon^2/27`$ times the squared mixing and slow sine factors. Division by $`E_{\rm exc}`$ proves <a href="#result" data-reference-type="eqref" data-reference="result">[result]</a>. If the off-diagonal entry is zero, including the scalar case, both $`q,\dot q`$ are $`O_S(\varepsilon^2)`$. Finally when $`c=d\ne0`$ one has $`\Delta=2|c|/\sqrt3`$ and $`J_{21}^2=1/4`$. ◻

</div>

# Selection and counterexamples

For $`h=I+2a`$, $`k=I+2b`$ consider the three comparisons
``` math
\begin{align*}
 \mathcal D_{\rm flat}(a,b)&=\tfrac12\|a-b\|^2,\\
 \mathcal D_{\rm root}(a,b)&=\tfrac12\|\sqrt h-\sqrt k\|^2,\\
 \mathcal D_{\rm log}(a,b)&=\tau\!\left[\log((h+k)/2)
                         -\tfrac12\log h-\tfrac12\log k\right].
\end{align*}
```
They are normalized as in Lemma <a href="#jet" data-reference-type="ref" data-reference="jet">1</a>. Their metrics on commuting increments are respectively $`\tau(v^2)`$, $`\tau(h^{-1}v^2)`$ and $`\tau(h^{-2}v^2)`$, so their labels are $`0,1,2`$. For the last expression one can differentiate the log determinant without assuming commutation; its metric is $`\tau(h^{-1}v h^{-1}v)`$. For the root comparison the free potential is exactly $`\langle \sqrt h,L\sqrt h\rangle/2`$. Thus the normalized amplitude model is one member of the matched class.

<div id="cal" class="corollary">

**Corollary 5** (Two sufficient calibrations). *Suppose both metrics restrict on commuting directions to the normalized Fisher metric $`\tau(h^{-1}v^2)`$. Then $`c=d=1`$. Alternatively, suppose each metric is induced by a comparison extending to positive matrices, additive on diagonal blocks with the same scalar rule and invariant under a common rescaling of its two arguments. Then $`c=d=2`$. In either case the leading peak is $`1/36`$.*

</div>

<div class="proof">

*Proof.* The first statement follows by differentiation. For the second, on diagonal inputs the unnormalized cost is a sum of scalar costs. A scalar increment $`2v`$ at $`h`$ has the same quadratic cost as $`2v/h`$ at 1 by scale invariance. Applying this independently to the scalar terms and using the stated normalization gives the metric $`\tau(h^{-2}v^2)`$ there. Lemma <a href="#jet" data-reference-type="ref" data-reference="jet">1</a> needs only those commuting derivatives. The trace normalization is taken after summing scalar terms, or equivalently with dimension weights. ◻

</div>

The second calibration is a limited consequence of the scale and block rules in the proposed recursive comparison principle . It does not need uniqueness of the global cost. It does need a new identification: comparison of neighboring configurations must supply the velocity norm, and comparison of Weyl neighbors must supply the potential. Comparing two fixed directional Hessians is not that identification. On the fast space both directional squares in <a href="#L" data-reference-type="eqref" data-reference="L">[L]</a> are $`3I`$, so their mutual log gap on this space vanishes.

<div class="center">

| Velocity comparison | Repair comparison | $`c`$ |  $`d`$   | Leading peak |
|:--------------------|:------------------|:-----:|:--------:|:------------:|
| Flat                | Flat              |   0   |    0     |      0       |
| Root                | Root              |   1   |    1     |   $`1/36`$   |
| Log                 | Log               |   2   |    2     |   $`1/36`$   |
| Root                | Log               |   1   |    2     |   $`3/76`$   |
| Root                | Mixture           |   1   | $`4/5`$  |      0       |
| Root                | Mixture           |   1   | $`8/11`$ |   $`1/9`$    |

</div>

Here a mixture is $`(1-d)\mathcal D_{\rm flat}+d\mathcal D_{\rm root}`$. In the flat pair $`H`$ remains exactly zero by the linear forced equations. At $`d=4/5`$ only the leading resonant transfer is known to vanish. At $`d=8/11`$ the two diagonal shifts agree and the leading transfer uses the entire fast share. For $`c=1`$ the gap never vanishes as $`d`$ varies between these values. Continuity therefore realizes every leading peak in $`[0,1/9]`$ with the *same kinetic metric*, free spectrum and particle functional. The two matched cases also differ: the log case reaches its first leading peak in half the time of the root case.

## Which measurement distinguishes the two repairs?

Fix the kinetic derivative $`c\ne0`$, the forcing strength and the clock of <a href="#L" data-reference-type="eqref" data-reference="L">[L]</a>. A peak of $`1/36`$ is often the most tempting signature of matched comparisons. It is not sufficient. In the leading envelope of <a href="#result" data-reference-type="eqref" data-reference="result">[result]</a> this peak is equivalent to $`u^2=3v^2`$. Substituting the two derivatives gives the factorization
``` math
(8c-11d)^2-9(5d-4c)^2=-104(d-c)(d-10c/13).
```
Thus $`d=c`$ and $`d=10c/13`$ exhaust the possibilities. Both occur with positive comparisons: for $`c=1`$ use the root kinetic metric and either the root repair or the mixture with weight $`10/13`$.

For the matched pair, $`(u,v)=c(-3,\sqrt3)`$; for the second pair it is $`c(-6,-2\sqrt3)/13`$. Their gaps therefore have ratio $`\Delta_{\rm second}/\Delta_{\rm matched}=2/13`$. The first maximum of the envelope occurs at $`2\pi\Omega/(\varepsilon\Delta)`$, so the second law takes $`13/2`$ times as long. At the matched peak time its leading fraction is only $`\sin^2(\pi/13)/36`$. This comparison uses a fixed scaled window containing the times under discussion and controls values to $`O_S(\varepsilon)`$, not the location of every local maximum of the exact trajectory. Rescaling the clock or leaving $`c`$ unknown removes this inference from timing alone.

# A control: return without a second oscillator

The first maximum above measures transfer between oscillatory modes. Can an interaction leave a record even when there is no such transfer? The following comparison uses a distinct first-order law. It leaves the equal-peak test unchanged.

On the common diagonal profile of the full Q79 weak links let $`r=(3/2)\sin^2\xi`$ and $`\tan\xi_0=\sqrt2`$. The unit coefficient is $`v=3^{-1/2}\operatorname{diag}(\sqrt{3-2r},\sqrt r,\sqrt r)`$. The squared length of its differential in the Hilbert–Schmidt metric is $`d\xi^2`$. The half sum of squared displacements by the diagonal clock and cyclic shift is
``` math
\frac{(\sqrt{3-2r}-\sqrt r)^2}{3}
 =\frac32\sin^2(\xi-\xi_0).
```
Start at $`\xi_0`$ and use negative gradient motion for this cost plus $`c(s)r`$, with a nonnegative continuous pulse supported in $`[0,S]`$. This is the restricted moving-profile test, not the conservative Hamiltonian of the transfer theorem. At $`r=1`$, $`dr/ds=-2c(s)`$. The vector field points into $`0<\xi\leq\xi_0`$ at the lower end and cannot cross the upper end. A pulse positive on an interval makes the displacement strictly negative. After switch-off,
``` math
\tan(\xi(s)-\xi_0)=e^{-3(s-S)}\tan(\xi(S)-\xi_0).
```
Indeed the derivative of the tangent is minus three times itself. There is no overshoot or second maximum.

To see a record, additionally assume a fixed clock $`s=\gamma t`$, $`\gamma>0`$, and a rest energy $`m r(\gamma t)`$ on one branch. Relative to an unperturbed path its final phase is $`m\int(1-r(\gamma t))\,dt`$. It is finite and strictly positive before reduction modulo $`2\pi`$ for a nonzero pulse and $`m>0`$. For $`c(\gamma t)=\varepsilon C(t)`$ the linear displacement $`r=1+\varepsilon R_1+O(\varepsilon^2)`$ obeys $`\dot R_1+3\gamma R_1=-2\gamma C(t)`$. Integrating gives a leading phase $`(2m\varepsilon/3)\int C(t)\,dt`$. The tails are integrable by the exact return law. This requires a reference path and a drive; it does not predict either. A residual phase alone would therefore not identify resonant transfer. See the calculation supplement *Full Q79: can matter follow a geometry that recovers?*, Section 5, for the nonzero-momentum test.

## A return test without a second clock

There is a way to test this control without measuring an absolute rest energy or fitting a mode population. Suppose the diagonal preparations at several times can be compared through the positive one-line measurement of . This is a new condition on the observations, not part of the transfer theorem. At each time determine the sum of the two resolved rates divided by the square root of their product, denoted $`R_*`$. With the same positive real preparation in both grades, the diagonal formula there gives
``` math
a=\cos^2\xi,\qquad
 R_*=(a+6+1/a)/4,\qquad
 a=2R_*-3-\sqrt{(2R_*-3)^2-1}.
```
It is independent of the overall gain and of the units used for the spectral parameter. On the driven side $`0<\xi<\xi_0`$ form
``` math
Z=\frac{\sqrt{2a}-\sqrt{1-a}}{\sqrt{a}+\sqrt{2(1-a)}}
    =\tan(\xi_0-\xi)>0.
```
At three equally spaced times after switch-off, the control requires
``` math
Z_2^2=Z_1Z_3,\qquad Z_1>Z_2>Z_3 .
```
Indeed $`Z`$ decays as a single exponential. The intermediate rate ratio is not itself an exponential. With interval $`\Delta t`$ one could also recover $`\gamma=\log(Z_1/Z_2)/(3\Delta t)`$, before applying the phase test. At equilibrium $`Z=0`$ this inference is undefined. A changing clock, varying metric during one spectral scan or a failure of preparation identity could invalidate it. Failure of the three-time test rejects that particular relaxation model under its assumptions. Success does not identify the microscopic action or exclude a second effect.

# Could another particle supply the drive?

Suppose an earlier particle has interacted with the same geometry. It is tempting to regard any nonzero response to that particle as the drive used here. There are two obstacles. A source may be present only during the encounter. After removal the geometric data are a displacement and a velocity, not necessarily a stationary force at a displaced equilibrium. And the survival count of a second particle is not the energy in a chosen normal mode.

The Q79 calculation in tests both sides of this distinction. In the short-product class a common interaction can exert a force and reveal its history to a later ordinary count. A different local comparison can preserve the same charge and frozen particle data while suppressing that response. Even in the responsive case one would have to project the actual force onto the coordinates of this paper, keep its time dependence and account for work done at entry and removal.

In particular, the first peak of $`1/36`$ for matching nonzero metric derivatives is not an efficiency for a pair of encounters. An application would require a controlled approximation by the stated drive on the transfer time interval, the same kinetic energy convention and an observation of the relevant mode. Measuring only the peak would still leave the timing ambiguity of the preceding comparison.

# Interpretation and limits

**The three geometries.** On a sheet triple the trace line, its orthogonal plane and the full triple are natural participants in the Circle, Lens and Nil description . Equation <a href="#chain" data-reference-type="eqref" data-reference="chain">[chain]</a> exhibits two ordered links generating a strictly triangular Heisenberg algebra. A common line factor cancels on endomorphisms. The split distinguishes the two links; it does not select their orientation. For example sheet reversal exchanges the last two Fourier basis vectors and changes $`E`$. Twirling the source over sheet permutations replaces $`R`$ by $`N`$ and removes the forcing of $`A`$. The theorem uses the unaveraged source and a compatible frame. It does not identify a global connection on a compact nilmanifold or an unbroken color gauge sector. That would require a compatible transport of states, operators and observables.

**Initial conditions and observability.** A mismatch, not a population of hidden oscillators, supplies the energy. Starting at $`a_*`$ gives a static solution instead. A slow preparation, damping, a preexisting frequency split or additional particle terms need not give the same answer. $`E_H`$ is a leading modal diagnostic in a specified frame, not a new stress tensor. It is not to be added to the total energy. Nothing here establishes irreversible storage, a universal fraction of particle mass, a cosmological abundance or a physical time unit.

**What would decide the physical application?** A reduction of the underlying action must determine the metric, restoring term and occupied particle functional in a common frame, including the effects of eliminating other modes. The most direct test is the perturbation of the fast generalized Hessian at the *displaced* stationary point. Match its two entries controlling the diagonal difference and off-diagonal mixing to <a href="#M" data-reference-type="eqref" data-reference="M">[M]</a>, and check that the preparation and coherence time allow the predicted transfer. A single observed or calculated peak does not by itself determine the comparison law.

**Reproducibility.** All input matrices are given above. The accompanying Python/SymPy file `verify.py` checks the Fourier transform, the nine Weyl eigenvectors, the cubic expression edge by edge, the generalized Hessian in affine coordinates, nonresonance, and the table. The uniform estimate is analytical, not a numerical fit. The separate control uses `gauge_profile_check.py` in the calculation supplement.

<div class="thebibliography">

9 F. Nielsen, An elementary introduction to information geometry, *Entropy* 22 (2020), 1100. [doi:10.3390/e22101100](https://doi.org/10.3390/e22101100). D. Petz and Cs. Sudár, Extending the Fisher metric to density matrices, in *Geometry in Present Days Science* (1999), 21–34. [arXiv:quant-ph/0102132](https://arxiv.org/abs/quant-ph/0102132). P. Gibilisco and T. Isola, Wigner–Yanase information on quantum state space: the geometric approach. [arXiv:math/0304170](https://arxiv.org/abs/math/0304170). S. Sra, Positive definite matrices and the S-divergence. [arXiv:1110.1773](https://arxiv.org/abs/1110.1773). P. Nero, Q79 superconnection 02C1–C5, finite research packet, [mtt-results-repro, revision db0f5b47](https://github.com/PeterNero/mtt-results-repro/blob/db0f5b478ba06556e3d315774a5aa18600bb40ea/release/results/q79_superconnection_02c1_c5/artifact.json). P. Nero, Recursive Closure Consistency in Modal Triplet Theory: A Characterization of the Log-Determinant Gap, companion manuscript 0.3 (2026). P. Nero, Modal Triplet Theory, Foundations, [rank decomposition, revision e0676242](https://github.com/PeterNero/mtt-papers/blob/e067624235fdc4519731237cc7221635df6e00ee/papers/modal-triplet-theory-foundations/main.tex#L299-L324). P. Nero, Closure Geometry and a Regime-Local Ten-Dimensional Action, [action ansatz, revision e0676242](https://github.com/PeterNero/mtt-papers/blob/e067624235fdc4519731237cc7221635df6e00ee/papers/closure-geometry-and-a-regime-local-ten-dimensional-act-97095538/main.tex#L119-L205). P. Nero, *The Q79 Construction in Modal Triplet Theory*, manuscript 10 (2026), reading motion within the matching condition. P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 11 (2026). <https://doi.org/10.5281/zenodo.25507468>

</div>
