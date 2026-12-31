---
abstract: |
  Does an incomplete repair change the conditions for the next repair? We distinguish this dynamical hypothesis in Modal Triplet Theory (MTT) from a consistency rule for regrouping a single calculation. Under explicit axioms the latter selects the log-determinant Jensen gap up to scale. It does not imply the former. In a nine-mode sector of Full Q79, two evolutions agree on all one-step observations of a specified kind but disagree after reuse. We give tests for each hypothesis and ask whether a common microscopic action can support both. A demanding consequence would be the Einstein–Hilbert term with independently fixed coupling. We calculate a conditional coefficient and show how the choice of gauge measure can alter or cancel it. Physical recursion and the origin of gravity remain open. Three orientations reveal a sixth harmonic in the comparison cost, while a two-visit test distinguishes a stored response from a rule requiring continual motion. On four relative link directions, finite gradient evolution attenuates a two-visit response at fixed inertia, but the same pullback applied to the inertia cancels that factor.
current_version: "0.12"
date: 31 December 2026
generated_from_main_tex_sha256: 5055891b0280961ddf77eb8cbdae36fdd5e58d8b8ea9b123d67ddab7adaf6cfc
paper_id: recursive-closure-consistency
release_state: edition
title: "Recursive Closure Consistency in Modal Triplet Theory: Testing Recursive Reuse and the Origin of the Einstein-Hilbert Term"
author:
- Peter Nero
---

# Revision note: Version 0.12

**Supersedes.** Version 0.11.

**Reason.** Exact minimization and observation after a finite amount of repair give different tests of reuse.

**Resolution.** Compute the linearized attenuation of a two-visit response and test its dependence on the kinetic metric.

**Retained content.** The characterization of the comparison cost and its conditional curvature calculation are preserved.

**Remaining boundary.** The specified curvature gradient is not derived from regrouping, and its parameter is not identified with a physical clock.

# What does recursion predict?

The motivating conjecture is that a failure of closure leaves a change in the structure on which the next operation acts. Writing an iteration does not establish this: even a complete reset can be written recursively. What matters is whether two histories that end in the same visible state can leave different conditions for a later response.

There is a second claim. Resolving a single comparison into intermediate calculations should not change its total cost. A system can obey this accounting rule while resetting after every physical operation. Section <a href="#sec:tests" data-reference-type="ref" data-reference="sec:tests">2.3</a> explains how to test the claims separately.

**Gravity as a consequence.** Full Q79 is the fixed construction being tested, not a set of parameters to be adjusted until gravity appears. Can its microscopic dynamics generate a metric kinetic term without assuming one?

Write $`\mathcal R(g)=\int_M R_g\,dV_g`$. In units $`\hbar=c=1`$ the Euclidean target is a term $`-\mathcal R(g)/(16\pi G)`$ in the low-energy effective action. The benchmark of Section <a href="#sec:gravity" data-reference-type="ref" data-reference="sec:gravity">7</a> gives
``` math
-c_0\frac{\mu^2\log 2}{8\pi^2}\mathcal R(g).
```
Here $`c_0`$ calibrates a comparison and $`\mu`$ sets the internal scale. Matching this expression to measured gravity fixes their product $`c_0\mu^2`$ by fitting. Predicting it requires a different calculation.

This is an induced-gravity question . We first test the recursive mechanism, then ask what the gauge-reduced measure would imply. No bare Einstein term is used in the benchmark.

# The domain of the proposed law

A common rate is not a cost. Directions with rates 4 and 1 have equal-weight mean $`5/2`$. Which cost for their disagreement is unchanged if the same calculation is done in stages? Recursive reuse in motivates the question but does not imply the law below. A new observation or an intervening operation is not a subdivision of the original comparison. At a zero of a differentiable defect $`\Phi`$, the positive energy $`\|\Phi\|^2/2`$ has Hessian $`J^*J`$, where $`J=D\Phi`$ at the zero. In pure gradient repair the tangent flow is $`v(s)=e^{-sJ^*J}v(0)`$ . We work on a fixed finite-dimensional complex Hilbert space where the forms being compared are positive definite. The parameter $`s`$ orders repair; it need not be physical time.

Let $`H_1,\ldots,H_n`$ be the response forms and let $`w_i>0`$ sum to one. The labels identify which responses act on the *same* input. The map $`Bv=(\sqrt{w_i}v)_i`$ is an isometry, and
``` math
\begin{equation}
 B^*\operatorname{diag}(H_1,\ldots,H_n)B=\sum_i w_iH_i=\overline H.
 \label{eq:compression}
\end{equation}
```
Equivalently, $`-\overline Hv`$ minimizes $`\sum_i w_i\|u+H_iv\|^2`$ over common velocities $`u`$. Applying <a href="#eq:compression" data-reference-type="eqref" data-reference="eq:compression">[eq:compression]</a> twice using conditional weights gives exactly the direct mean. This property alone says nothing about a charge for the discrepancy.

## Recursive closure consistency

Write $`\mathcal{C}(w;H)`$ for the cost per unit mass of the list. Partition its indices into nonempty groups $`G`$. Set $`W_G=\sum_{i\in G}w_i`$, $`w_{i|G}=w_i/W_G`$ and $`H_G=\sum_{i\in G}w_{i|G}H_i`$. Our proposed law is
``` math
\begin{equation}
 \boxed{\quad \mathcal{C}(w;H)=\mathcal{C}((W_G);(H_G))+
               \sum_G W_G\mathcal{C}((w_{i|G});(H_i)_{i\in G}).\quad}
 \label{eq:law}
\end{equation}
```
The group passes on only its weight and its mean for subsequent comparison. Its internal cost has not been erased. In particular, splitting an entry into copies of the same form with the same total weight does not change the answer if agreement costs zero. Distinct lists with the same final mean need not have equal costs.

## Local assumptions

The cost is finite, nonnegative, invariant under relabeling, continuous in positive weights and zero on identical entries. It is unchanged by a common positive rescaling and a common unitary change of frame. On simultaneous orthogonal direct sums it adds, using the same weights on both blocks. Write $`C(X,Y)`$ for the equal binary cost. On scalars require
``` math
\begin{equation}
 C(1+d,1-d)=c_0d^2/2+o(d^2),\qquad c_0>0 .
 \label{eq:local}
\end{equation}
```
For a unit scalar displacement take the velocity magnitudes $`(x,y)`$ with the *unweighted* product norm. Projecting to the diagonal gives $`(m,m)`$, $`m=(x+y)/2`$. The normalized loss is
``` math
\frac{(x-m)^2+(y-m)^2}{(x+y)^2}=\frac{d^2}{2},\qquad d=\frac{x-y}{x+y}.
```
This motivates $`c_0=1`$. Using the normalized embedding in <a href="#eq:compression" data-reference-type="eqref" data-reference="eq:compression">[eq:compression]</a> divides both entries by $`\sqrt2`$ and halves the squared loss for the same denominator. The free calibration absorbs this convention; neither choice fixes a physical coupling.

## Two tests of the recursion hypothesis

**Test A: Does the comparison really regroup?** Obtain an equal-weight cost $`C_{\rm mic}`$ independently from a proposed dynamics or measurement protocol. Do not define it by the logarithmic answer. For two scalar rates $`x,y`$ put $`m=(x+y)/2`$, $`u=(x+m)/2`$ and $`v=(m+y)/2`$. The combination
``` math
\Delta_{\rm tree}=C_{\rm mic}(x,y)-C_{\rm mic}(x,m)
                  -C_{\rm mic}(m,y)-2C_{\rm mic}(u,v)
```
must vanish if the regroupings in Section 3 are allowed and the assumptions of Section 2 hold. This is a fixed test with no adjustable normalization. For $`x=4,y=1`$, the local square of Section 3.1 gives a nonzero residual despite agreeing to quadratic order near equality. A single failure rejects the proposed combination of assumptions on that domain. A single success does not establish a law. If regrouping changes an actual intervention, the test is inapplicable.

**Test B: Does an unresolved difference return?** Fix an admissible evolution, a preparation set, a readout $`\pi`$ and a common subsequent probe $`V`$. Look for two reachable states $`s_1,s_2`$ with
``` math
\pi(s_1)=\pi(s_2),\qquad \pi(Vs_1)\ne\pi(Vs_2).
```
Reachable means obtained by allowed histories of the same model, not assigned independently to fit the outcome. A witness rules out a law for that probe based on the visible state alone. Conversely, if every admissible next operation is constant after readout on each reachable fibre of $`\pi`$, each has a well-defined reduced update there: choose any representative. For a reachable set closed under these operations, iteration then predicts every allowed finite sequence from the visible state.

Section <a href="#sec:echo" data-reference-type="ref" data-reference="sec:echo">6.5</a> supplies a witness in a finite model. To identify the stored difference with incomplete closure, rather than some other unobserved variable, one must exhibit the defect, transport it through the specified update and show how the next probe couples to it. An intervention that removes the defect while preserving the visible input provides a control when such an intervention is allowed.

**Three levels of evidence.** A construction satisfying the original constraints would establish possibility within MTT. Necessity requires excluding admissible alternatives that give a different response. Physical evidence additionally requires an observable, a competing prediction and data. A successful account of these finite operations would not establish a cosmological first event.

These two tests are independent. Resetting between trials leaves a logarithmic comparison of each fixed list intact. Conversely the unreset two-step experiment can be run with a local-square scoring rule that fails Test A. A common origin for both has to be derived.

# Characterization

<div id="thm:main" class="theorem">

**Theorem 1**. *On all finite positive definite Hermitian forms, the assumptions of Section 2 determine precisely
``` math
\begin{equation}
 \mathcal{C}(w;H)=c_0\mathcal{J}(w;H),\qquad
 \mathcal{J}(w;H)=\log\det\overline H-\sum_i w_i\log\det H_i .
 \label{eq:answer}
\end{equation}
```
The cost vanishes exactly at agreement. No commutation is required.*

</div>

For equally weighted positive scalars, <a href="#eq:answer" data-reference-type="eqref" data-reference="eq:answer">[eq:answer]</a> is the mean logarithmic deviation up to scale. Bourguignon characterized it using population-weighted decomposition, symmetry, degree-zero homogeneity and differentiability. Here the scalar argument uses subdivision and a local quadratic calibration instead of global differentiability. Orthogonal additivity and the complement argument then treat noncommuting Hermitian forms.

For equal binary weights the gap is the known S-divergence . More generally it is Bregman information for $`-\log\det`$ . Our question is which conditions on recursive comparison select this function.

<div class="proof">

*Proof.* Divide by $`c_0`$ and use $`Q(X,Y)`$ for the binary value of $`\mathcal{J}`$. Along a positive affine segment the negative second derivative of $`\log\det H`$ is $`\operatorname{Tr}[(H^{-1/2}H'H^{-1/2})^2]`$. This proves nonnegativity and strictness. The intermediate log determinants cancel in <a href="#eq:law" data-reference-type="eqref" data-reference="eq:law">[eq:law]</a>. The other hypotheses follow directly, including <a href="#eq:local" data-reference-type="eqref" data-reference="eq:local">[eq:local]</a> from $`-\tfrac12\log(1-d^2)`$.

*Step 1: a scalar subdivision.* Take four equal copies of each of $`x,y`$ and put
``` math
m=(x+y)/2,\qquad u=(x+m)/2,\qquad v=(m+y)/2.
```
Merging four $`xy`$ pairs costs $`C(x,y)`$ in total. Instead merge $`xx,xy,xy,yy`$, then the first two blocks and the last two, then the two resulting means. The successive charges are $`C(x,y)/2`$, $`[C(x,m)+C(m,y)]/2`$, and $`C(u,v)`$. Equating the totals gives
``` math
\begin{equation}
 C(x,y)=C(x,m)+C(m,y)+2C(u,v).
 \label{eq:rec}
\end{equation}
```
The same identity holds for $`Q`$. Iterate it on $`C-Q`$. After $`n`$ levels there are $`4^n`$ terms counting multiplicity. Each interval has width $`2^{-n}|x-y|`$ and center at least $`\min(x,y)>0`$. By common scaling and <a href="#eq:local" data-reference-type="eqref" data-reference="eq:local">[eq:local]</a> the errors are uniformly $`o(4^{-n})`$. Their sum tends to zero, proving equality.

*Step 2: commuting forms.* Simultaneously diagonalize both forms. Additivity over the common one-dimensional spaces reduces the cost to Step 1. Sorting the spectra independently would change the identification of inputs and is not an allowed operation.

*Step 3: complementary pairs.* For arbitrary $`X,Y`$ choose $`t`$ larger than both operator norms. Write $`X'=tI-X`$, $`Y'=tI-Y`$ and $`M=(X+Y)/2`$. In the list $`X,X',Y,Y'`$ first merge each form with its complement. The two means are identical. Alternatively group $`X,Y`$ and $`X',Y'`$.

The two evaluations of the four-entry list give
``` math
\begin{equation}
 C(X,X')+C(Y,Y')=C(X,Y)+C(X',Y')+2C(M,tI-M).
 \label{eq:comp}
\end{equation}
```
The left-hand pairs and the final pair on the right commute. Subtract the same equation for $`Q`$ and use nonnegativity:
``` math
C(X,Y)+C(X',Y')=Q(X,Y)+Q(X',Y'),\quad
 C(X,Y)\le Q(X,Y)+Q(X',Y').
```
By scaling both complementary arguments by $`1/t`$, the last term tends to $`Q(I,I)=0`$ as $`t\to\infty`$. Hence $`C\le Q`$ for every pair. For any fixed admissible $`t`$, equality of the sums forces equality term by term. Only continuity of the known reference $`Q`$ was used in this step.

*Step 4: weights.* A power of two equally weighted leaves reduces by successive bisection. Pad a general list of $`n`$ equal leaves with copies of its mean up to the next power $`N`$ of two. Group the original leaves first. All subsequent costs vanish, so the padded cost is $`n/N`$ times the original. This holds for both candidates. Repeating leaves gives rational weights and continuity gives all positive weights. ◻

</div>

## What the subdivision tests distinguish

The local square $`C_{\rm loc}(x,y)=(x-y)^2/[2(x+y)^2]`$ itself passes a tempting but weaker test. With two copies each of $`x,y`$, either pair $`xx`$ with $`yy`$ or pair $`xy`$ with $`xy`$. Both trees have cost $`C(x,y)`$ for *any* symmetric binary rule vanishing at equality. With four copies of each, the trees in Step 1 distinguish the rules:

<div class="center">

| Rates $`4,1`$               | Four mixed pairs |    Two mixed pairs     |
|:----------------------------|:----------------:|:----------------------:|
| Logarithmic rule            |  $`\log(5/4)`$   |     $`\log(5/4)`$      |
| Local square at every merge |     $`9/50`$     | $`9/50+23571/1656200`$ |

</div>

The discrepancy is algebraic; no choice of experimental precision is involved. The table tests two descriptions of a single comparison. It does not add eight physical directions.

There is a shorter test if the midpoint is an allowed input. Group $`x,y,m,m`$ as $`(x,y),(m,m)`$ or as $`(x,m),(y,m)`$. The final merges again give <a href="#eq:rec" data-reference-type="eqref" data-reference="eq:rec">[eq:rec]</a>. All child rates stay in the original positive interval. Thus the binary scalar proof for the Weyl example needs only local calibration uniform on that interval and these regroupings.

The complement argument also clarifies the theorem’s domain. It is legitimate to introduce $`tI-X`$ in a mathematical law on the whole positive cone. A physical model that permits only a single pair of matrices need not admit these auxiliary comparisons. Applying the theorem to that pair then requires a reason to extend the rule beyond it.

# Reconstruction from small quadratic repairs

We work throughout this section in units $`c_0=1`$. The preceding proof selects a global cost from a local condition. One can also compute it using only small comparisons. This yields a numerical procedure with an explicit error bound.

Let $`H(t)=(1-t)X+tY`$ for $`0\le t\le1`$ and put $`D=Y-X`$. At an interior grid point $`t_i=i/n`$, the two neighbors are $`H_i\pm D/n`$, where $`H_i=H(t_i)`$. Use the relative square in the parent metric and solve
``` math
\begin{equation}
 b_i=\frac{\operatorname{Tr}[(H_i^{-1}D)^2]}{2n^2},\qquad
 U_i=b_i+\frac{U_{i-1}+U_{i+1}}2,\qquad U_0=U_n=0 .
 \label{eq:grid}
\end{equation}
```
Here $`H_i^{-1}D`$ is similar to a Hermitian matrix, so the trace of its square is nonnegative. This is a deterministic calculation of the calibrated cost, not a proposed stochastic evolution.

<div class="proposition">

**Proposition 2**. *Write $`\nu_j`$ for the eigenvalues of $`X^{-1/2}YX^{-1/2}`$ and set $`G_i=\log\det H_i-(1-t_i)\log\det X-t_i\log\det Y`$. Then
``` math
0\le G_i-U_i\le
 \frac{1}{16n^2}\sum_j \max\{|\nu_j-1|,|1-1/\nu_j|\}^4 .
```
In particular $`U_{n/2}`$ tends to $`Q(X,Y)`$ on even grids.*

</div>

<div class="proof">

*Proof.* Put $`f(t)=\log\det H(t)`$. Then $`b_i=-f''(t_i)/(2n^2)`$. The exact right-hand side for $`G`$ is $`f(t_i)-(f(t_{i-1})+f(t_{i+1}))/2`$. It exceeds $`b_i`$ by at most $`\sup|f^{(4)}|/(24n^4)`$, since
``` math
f(t)=\log\det X+\sum_j\log(1+t(\nu_j-1))
```
has nonpositive fourth derivative. That derivative has magnitude bounded by six times the sum in the proposition. The inverse of the interior difference operator in <a href="#eq:grid" data-reference-type="eqref" data-reference="eq:grid">[eq:grid]</a> has entries $`2\min(i,j)(n-\max(i,j))/n`$, as is checked by taking second differences on either side of $`j`$. Its row sum is $`i(n-i)\le n^2/4`$. Positivity and multiplication of these bounds prove the result. ◻

</div>

## The first nontrivial grid

On the pair in Section 5 below, $`\det H(t)=4+\tfrac92 t(1-t)`$. With $`n=2`$ there is just one interior point and no linear solve is needed:
``` math
U_1=-f''(1/2)/8=9/41,\qquad G_1=\log(41/32).
```
The first calculation therefore underestimates the answer. Refinement corrects it without inserting a logarithm into any local charge.

This reconstruction does not infer a clock or a field distribution. The grid parameter interpolates between two response forms. Increasing $`n`$ changes the resolution of the calculation, not the physical duration of a repair.

# Three comparisons and a counterexample

## Heat histories

For scalar rates $`h,k>0`$, start both trajectories with unit amplitude and let $`m=(h+k)/2`$. The loss in squared norm upon orthogonal projection of the free pair onto the diagonal is
``` math
R_s=\tfrac12(e^{-hs}-e^{-ks})^2
     =\tfrac12(e^{-2sh}+e^{-2sk})-e^{-2sm}.
```
The right side compares mean survival with survival under continuous common repair. Splitting into differences and integrating first in the rate gives
``` math
\int_0^\infty R_s\,\frac{ds}{s}=\log\frac{h+k}{2\sqrt{hk}}=Q(h,k).
```
The identity extends to a commuting pair by summing joint modes. For general matrices the excess of *traces of survival* still integrates to $`Q`$ by applying the scalar integral to each spectrum. The distance between free histories need not do so.

Take the positive pair
``` math
X=\begin{pmatrix}4&0\\0&1\end{pmatrix},\qquad
 Y=\tfrac12\begin{pmatrix}5&3\\3&5\end{pmatrix}.
```
Both determinants equal 4 and the mean has determinant $`41/8`$. Thus $`Q=\log(41/32)`$. But the projectors onto eigenvalue 4 differ by a matrix of squared Hilbert–Schmidt norm one. Consequently
``` math
\frac12\int_0^\infty\|e^{-sX}-e^{-sY}\|_{\rm HS}^2\frac{ds}{s}
       =\log(5/4).
```
For $`t=5`$ in <a href="#eq:comp" data-reference-type="eqref" data-reference="eq:comp">[eq:comp]</a> the complementary pair has the same discrepancy. The two grouping trees therefore differ in free-history cost by $`\log(41/40)`$ per unit total weight. Matching the commuting experiment did not suffice to select a matrix extension.

## Allocation of initial loss

For scalar rates $`h_i`$, define $`p_i=w_i`$, $`\bar h=\sum_i w_i h_i`$ and $`r_i=w_i h_i/\bar h`$. Initial squared amplitudes $`w_i`$ lose norm at rates $`2w_i h_i`$, so $`r`$ allocates that initial loss. In calibrated units,
``` math
\mathcal{J}(w;h)=\sum_i p_i\log(p_i/r_i)=D_{\rm KL}(p\Vert r).
```
Factoring $`p_i/r_i`$ into group and conditional ratios gives precisely <a href="#eq:law" data-reference-type="eqref" data-reference="eq:law">[eq:law]</a>. Discarding within-group distinctions can only reduce the divergence. This statement concerns two specified allocations. It does not derive a probability law for arbitrary preparations or a direction of physical time.

## A common fluctuation response

A different interpretation starts with centered complex Gaussian trial variables of variances $`r_i>0`$ in a joint frame. The divergence from a trial variable to a reference of precision $`h`$ is $`\ell(h,r)=hr-1-\log(hr)`$, obtained by averaging the log density ratio. The direction of comparison matters. For $`m=(h+k)/2`$,
``` math
\tfrac12[\ell(h,r)+\ell(k,r)]=Q(h,k)+\ell(m,r).
```
The last term vanishes only at $`r=1/m`$. If a permutation exchanges the two entire profiles of rates, the two summed losses are equal at this trial. Their maximum is bounded below by their average, which is strictly greater at any other trial. The trial of precision $`m`$ in each coordinate is therefore the unique minimax solution in this diagonal product class, in accord with the information-theoretic comparison in .

This argument takes the maximum *after* summing. On the isolated pair $`4,1`$, the losses at $`r=2/5`$ differ by $`6/5-\log4`$. The scalar minimax precision is instead $`3/\log4`$, obtained by equating the two losses. Profile exchange is a substantive hypothesis. Neither a Gaussian ensemble nor worst-case optimization was needed in Theorem <a href="#thm:main" data-reference-type="ref" data-reference="thm:main">1</a>.

# The finite Weyl comparison in Q79

Use the coefficient sector of the finite Weyl calculus in . Let $`ZX=\omega XZ`$ for the order-three Weyl unitaries, with $`\omega`$ a primitive cube root of unity. Here $`X,Z`$ denote unitaries, not positive forms. Their conjugations $`\rho_x,\rho_z`$ commute. For a supplied scale $`\mu>0`$ set
``` math
L_j=\mu^2(\rho_j-I)^*(\rho_j-I),\qquad H_j=\lambda I+L_j,
 \qquad a=3\mu^2,\quad \lambda>0.
```
On $`X^pZ^q`$ the characters are $`\omega^{-q}`$ and $`\omega^p`$ for $`p,q=0,1,2`$. Every nontrivial character gives squared difference 3. Thus

<div class="center">

| Joint internal rates | $`(0,0)`$ | $`(a,0)`$ | $`(0,a)`$ | $`(a,a)`$ |
|:---------------------|----------:|----------:|----------:|----------:|
| Complex multiplicity |         1 |         2 |         2 |         4 |
| Contributing modes   |         0 |         2 |         2 |         0 |

</div>

Each spectrum taken separately is the same. The disagreement lives on four common coefficients. Matching sorted eigenvalues independently would remove it by changing the relative frame. The calibrated answer is
``` math
\begin{equation}
 D(\lambda)=4\log(\lambda+a/2)-2\log\lambda-2\log(\lambda+a).
 \label{eq:weyl}
\end{equation}
```

## Which changes preserve the comparison?

A common congruence $`H_i\mapsto T^*H_iT`$ for invertible $`T`$ adds $`2\log|\det T|`$ to every log determinant and cancels in <a href="#eq:answer" data-reference-type="eqref" data-reference="eq:answer">[eq:answer]</a>. Even the marked binary spectrum is more robust than it first appears. If $`L_x=aP,L_z=aQ`$ for orthogonal projections $`P,Q`$ not necessarily commuting with each other, the subtracted average log determinant in dimension $`d`$ is
``` math
d\log\lambda+\tfrac12\operatorname{Tr}(P+Q)\log(1+a/\lambda).
```
Thus the spectrum of $`P+Q`$ suffices within this binary model.

By contrast, rotate the scalar residual column $`(2,1)^{\mathsf T}`$ to $`(\sqrt{5/2},\sqrt{5/2})^{\mathsf T}`$. The Gram form remains 5, while comparing the two squared row norms now gives zero in place of $`\log(5/4)`$. If arbitrary output rotations are gauge redundancies and no directional structure is retained, the proposed cost is not an observable of the Gram form alone. This is a direct test of the need for physical labels.

## Restriction to an observed subspace

For an injective rectangular map $`B`$, replacing all forms by $`B^*H_i B`$ cannot increase the gap. The equal-weight binary result is Sra’s compression theorem . For general weights, reduce a binary pair to $`I,Z`$ by congruence and orthonormalize the transformed columns of $`B`$. Each eigenvalue contributes $`g_t(z)=\log(1-t+tz)-t\log z`$ at weight $`0<t<1`$. This function decreases up to 1 and increases thereafter. By the min-max principle the $`i`$th compressed eigenvalue in increasing order lies between the original eigenvalues at positions $`i`$ and $`i+r`$, with $`r`$ the codimension. Bound contributions below 1 using the lower endpoints and those above 1 using the upper endpoints. No position is used twice. This proves the binary claim; merging along a binary tree proves the general one.

## Null directions and the clock

For semidefinite forms replace each by $`H_i+\epsilon I`$. Write $`k_i=\dim\ker H_i`$ and $`k_*=\dim\bigcap_i\ker H_i`$. Positivity makes the latter the nullity of the mean. Factoring off zero eigenvalues gives
``` math
\mathcal{J}(w;H+\epsilon I)=(\textstyle\sum_i w_i k_i-k_*)\log(1/\epsilon)+O(1).
```
The limit is finite exactly when the kernels agree. Then one may restrict to their common orthogonal complement. Here the internal nullities are 3 and 3, with intersection of dimension 1. The coefficient is 2. Integrability of a continuous spectral moment at zero does not authorize including a discrete zero eigenvalue without a prescription.

For equal scalar weights, $`K=\exp(-Q(h,k))=2\sqrt{hk}/(h+k)`$ is the inner product of the normalized loss amplitudes $`\sqrt{2h}e^{-hs}`$ and $`\sqrt{2k}e^{-ks}`$ in $`L^2(0,\infty)`$. In the particular unread recorder with multiplier $`448^{-u}`$ of , this equals the multiplier at $`u=-\log K/\log448`$. Multiplication of independent overlaps corresponds to adding these durations. A match of multipliers does not construct the instrument or identify repair time with physical time.

## How much of the nine-mode cost must survive?

Keep $`a>0`$ and $`\lambda>0`$ fixed. Let $`B:\mathbb C^d\to\mathbb C^9`$ have full column rank, and let $`D_B`$ be the equal-weight gap of $`B^*H_xB,B^*H_zB`$ in calibrated units. A change of column basis preserves the gap, so we may assume that $`B`$ is an isometry. Write $`q=Q(\lambda+a,\lambda)>0`$, using $`Q`$ here for the scalar gap. The full value in <a href="#eq:weyl" data-reference-type="eqref" data-reference="eq:weyl">[eq:weyl]</a> is $`4q`$.

**Sharp projection bound.** Over all such maps of a fixed rank,
``` math
\min_B D_B=2\max(0,d-7)\,q,\qquad
 \max_B D_B=\min(d,4)\,q .
```
In particular, losing one complex dimension can remove at most half the cost. Losing two can remove it all.

<div class="proof">

*Proof.* Split the space into the two singly active sectors $`E_+,E_-`$ of dimension two each and the five-dimensional agreement space $`E_0`$. The difference $`H_x-H_z`$ is $`aI,-aI,0`$ on these three spaces. For $`S=\mathrm{im}\,B`$, each intersection $`S\cap E_\pm`$ has dimension at least $`\max(0,d-7)`$. These intersections reduce both compressed forms, and each retained dimension there contributes $`q`$. The remaining gap is nonnegative.

Choose orthonormal bases $`e_i^\pm`$ of the two singly active sectors and let $`f_i=(e_i^++e_i^-)/\sqrt2`$. On $`E_0\oplus\mathrm{span}(f_1,f_2)`$ the difference vanishes as a compressed form, including all cross terms. Any subspace of this seven-space attains zero. Adjoining $`(e_1^+-e_1^-)/\sqrt2`$ recovers one full opposite pair and costs exactly $`2q`$. For dimension nine there is no loss.

For the upper bound, each compressed form lies between $`\lambda I`$ and $`(\lambda+a)I`$. Their generalized eigenvalues therefore lie between $`\lambda/(\lambda+a)`$ and its reciprocal. The function $`g_{1/2}`$ of Section 6.2 takes its maximum $`q`$ at either endpoint. Hence $`D_B\le dq`$ and compression also gives $`D_B\le4q`$. Keeping the singly active directions first attains the smaller bound. ◻

</div>

A seven-dimensional retention can thus preserve either none or all of the cost. If the subspace must reduce both original forms, cancellation by mixing is unavailable: the largest invisible reducing space then has dimension five. These bounds test a common subspace of the nine coefficients, not a physical field count or a projection on the full graded complex.

## Can a second operation recover what the first concealed?

Take a single coefficient sector, with fixed $`\lambda,a>0`$. Prepare an input by an isometry $`B:\mathbb C^7\to\mathbb C^9`$ and read it by $`B^*`$. Call the readout *blind* if $`D_B=0`$. Such readouts exist by Section 6.4. Write $`S=\mathrm{im}\,B`$, $`P=BB^*`$, and
``` math
J=(H_x-H_z)/a,\quad E=E_+\oplus E_-,\quad
 T_j=e^{-sH_j},\qquad \delta=e^{-s(\lambda+a)}-e^{-s\lambda},\qquad s>0.
```
Thus $`J^2`$ is the orthogonal projector onto $`E`$. Each generator has only two rates, so $`T_x-T_z=\delta J`$. The same duration is used on both legs. We assume access to the linear input-output maps, not just a scalar intensity.

**One pair by hand.** In one singly active pair write $`f=(e^++e^-)/\sqrt2`$ and $`g=(e^+-e^-)/\sqrt2`$. Keep $`f`$ and hide $`g`$. Put $`h=e^{-s(\lambda+a)}`$, $`l=e^{-s\lambda}`$ and $`m=(h+l)/2`$. The first operation sends $`f`$ to $`mf\pm(h-l)g/2`$. Only the sign of the hidden amplitude records the label. Starting at $`f`$, the final observed amplitude is

<div class="center">

| Intervention         | Repeat the label | Switch the label |
|:---------------------|:----------------:|:----------------:|
| No reset             | $`(h^2+l^2)/2`$  |      $`hl`$      |
| Reset to the readout |     $`m^2`$      |     $`m^2`$      |

</div>

The two unreset amplitudes differ by $`(h-l)^2/2`$. No noncommutativity is needed. The test compares repeating with switching, not the order of the two unlike labels.

<div id="prop:echo" class="proposition">

**Proposition 3** (Two-step return). *For every blind readout of dimension seven, $`B^*T_xB=B^*T_zB`$ for all $`s`$. For histories $`Y_{ij}=B^*T_iT_jB`$ (rightmost operation first), form the *unnormalized* contrast
``` math
\mathcal E_s=Y_{xx}+Y_{zz}-Y_{xz}-Y_{zx}.
```
Then $`\mathcal E_s/\delta^2`$ is an orthogonal projector of rank two and
``` math
\begin{equation}
\label{eq:return}
 \int_0^\infty \operatorname{Tr}\mathcal E_s\,\frac{ds}{s}=4q=D(\lambda).
\end{equation}
```
For any one fixed $`s>0`$, reproducing the empty, one-step and two-step maps requires exactly nine complex state coordinates in a linear model with fixed preparation, readout and one update per label. Inserting $`P`$ between the operations instead gives zero contrast and admits a seven-coordinate realization.*

</div>

<div class="proof">

*Proof.* Strictness of the gap gives $`B^*JB=0`$. Therefore $`JS\subset S^\perp`$, which has dimension two. Since $`\ker J=E_0`$ has dimension five, rank-nullity forces $`JS=S^\perp`$ and $`E_0\subset S`$. In particular $`S=E_0\oplus(S\cap E)`$ with $`\dim(S\cap E)=2`$. Set $`U=JB`$. It maps the two active input directions isometrically onto $`S^\perp`$ and kills the other five. Hence
``` math
\mathcal E_s=B^*(T_x-T_z)^2 B=\delta^2 U^*U.
```
The scalar integral in Section 5.1 gives $`\int_0^\infty\delta^2\,ds/s=2q`$. Taking the trace proves <a href="#eq:return" data-reference-type="eqref" data-reference="eq:return">[eq:return]</a>. This equality uses the specified four-term contrast, not an average of the four histories.

For the dimension claim let a realization have preparation $`R`$, readout $`L`$ and fixed updates $`A_x,A_z`$ in dimension $`n`$. Thus $`LR=I_7`$, $`LA_iR=B^*T_iB`$ and $`LA_iA_jR=Y_{ij}`$. Put $`A=A_x-A_z`$. Then
``` math
\begin{equation}
\label{eq:finitehankel}
 \begin{pmatrix}L\\LA\end{pmatrix}
 \begin{pmatrix}R&AR\end{pmatrix}
 =\begin{pmatrix}I_7&0\\0&\mathcal E_s\end{pmatrix}.
\end{equation}
```
The left side has rank at most $`n`$, the right side rank nine. The original model attains nine. With the intervening reset $`P`$, the maps factor as $`(B^*T_iB)(B^*T_jB)`$ and seven suffice; the empty map requires seven. This is a finite rank witness of the kind used in realization theory . It excludes neither a history-dependent external controller nor a nonlinear encoding outside this class. ◻

</div>

**A finite precision check.** The ninth singular value of the right side of <a href="#eq:finitehankel" data-reference-type="eqref" data-reference="eq:finitehankel">[eq:finitehankel]</a> is $`\delta^2`$. A perturbation of that assembled matrix with operator norm strictly below $`\delta^2`$ cannot reduce its rank below nine. At $`\lambda=1`$, $`a=3`$, $`s=\log 2`$, the two surviving eigenvalues are $`49/256`$. This bound concerns error in the whole block matrix, not a separate tolerance for each entry.

**What must be transported?** Allow the same linear map $`K`$ between operations in each history. Then
``` math
\begin{equation}
\label{eq:transport}
 \mathcal E_s(K)=B^*(T_x-T_z)K(T_x-T_z)B=\delta^2 U^*KU.
\end{equation}
```
In bases adapted to $`U`$ its only possibly nonzero block is $`\delta^2`$ times the compression of $`K`$ to $`S^\perp`$. A common transport that preserves $`S^\perp`$ unitarily gives rank two, even if its trace vanishes. A reset gives rank zero. For $`K=P+r(I-P)`$ with $`0\le r\le1`$ the result scales by $`r`$. Neither the static gap nor the one-step maps determine $`r`$. A trace alone would miss opposite phases on the two hidden directions.

**Access matters.** Suppose only the inputs in the range of $`F`$ can be prepared and a further linear readout $`M`$ is applied to the output. The measured contrast is
``` math
\delta^2 M U^* K U F .
```
Even for $`K=I`$ this can be zero. For a matched readout $`M=F^*`$ and $`K=I`$ the measured rank is exactly $`\mathrm{rank}(UF)`$, by the Gram identity. One nonzero measurable return thus requires access to at least one of the two active input directions, not necessarily to both. The nine-coordinate lower bound uses the full seven-input, seven-output experiment.

**A question for the action.** Derive the admissible preparations, operations, interposed transport and observable from one constrained evolution, including the gauge quotient. Can the four histories be performed with the same intervening law? If so, compute <a href="#eq:transport" data-reference-type="eqref" data-reference="eq:transport">[eq:transport]</a> on the allowed inputs and outputs. If the state is reset, show what enforces that reset. If the law is underdetermined, exhibit two admissible evolutions with the same one-step data and inequivalent returns. The alternatives $`I`$ and $`P`$ demonstrate ambiguity of those data alone, not that both solve the MTT field equations. The seven-dimensional readout is a sharp test case, not an assumed physical particle count.

# From Full Q79 to a curvature coefficient

## The unsigned Dirac benchmark

We keep Full Q79 fixed and test the nine Weyl coefficients isolated in Section 6. They are one sector of the construction. They do not by themselves specify the physical field content, the spacetime geometry or the sign of a functional determinant. Write $`C_4=\mu^2\log 2/(8\pi^2)`$. The theorem does not require spacetime. To ask what the comparison would contribute to a metric action, supply a closed Riemannian spin four-manifold $`(M,g)`$, its untwisted four-component complex Dirac square $`D_g^2`$, and one unsigned copy of the preceding coefficient sector. Apply <a href="#eq:weyl" data-reference-type="eqref" data-reference="eq:weyl">[eq:weyl]</a> to its positive eigenvalues. By the same difference-of-exponentials integral,
``` math
D(\lambda)=\int_0^\infty e^{-t\lambda}w(t)\frac{dt}{t},
 \qquad w(t)=2(1-e^{-at/2})^2.
```
Integration by parts gives $`\int_0^\infty w(t)\,dt/t^2=2a\log2`$. The volume term has a logarithmic ultraviolet divergence since $`w(t)\sim a^2t^2/2`$. Define a relative functional by subtracting the full flat-volume density:
``` math
\begin{equation}
 W(g)=c_0\int_0^\infty w(t)
 \left[\operatorname{Tr}' e^{-tD_g^2}-\frac{4\,\mathrm{Vol}(g)}{(4\pi t)^2}\right]\frac{dt}{t}.
 \label{eq:metric}
\end{equation}
```
The prime omits the kernel. With $`D_g^2=\nabla^*\nabla+R_g/4`$, the first curvature coefficient of the heat trace is $`4(R_g/6-R_g/4)=-R_g/3`$ inside the usual local factor . Hence the bracket near zero is $`-\int_M R_g\,dV_g/(48\pi^2 t)+O_g(1)`$. At infinity the primed trace decays exponentially; the subtraction is integrable with this weight.

<div class="proposition">

**Proposition 4**. *Under the stated choices, for a fixed metric dilated by $`g_s=s^2g`$ as $`s\to\infty`$,
``` math
W(g_s)=-\frac{c_0\mu^2\log2}{8\pi^2}\int_M R_{g_s}\,dV_{g_s}
             + O_g(1+\log s).
```*

</div>

<div class="proof">

*Proof.* The heat trace at $`g_s`$ equals the original trace at $`t/s^2`$. Up to $`t=s^2`$ the remainder after subtracting both heat terms is bounded uniformly for the fixed metric. Its weighted integral is $`O_g(1+\log s)`$. Above $`s^2`$, substitute $`v=t/s^2`$. The primed trace decays exponentially in $`v`$, and both subtractions are integrable against $`dv/v`$. The first curvature term therefore has coefficient $`-c_0(2a\log2)/(48\pi^2)`$ as claimed. ◻

</div>

This is a fixed-background large-distance result. It does not by itself control variations, supply a Lorentzian theory or fix the remaining finite volume term.

**Why the external operator matters.** For a minimally coupled scalar Laplacian the first coefficient is $`+R/6`$, rather than $`-R/3`$ for the four-component Dirac square. The same unsigned comparison would then give $`+c_0 C_4/2`$ multiplying $`\mathcal R`$. A Dirac heat trace in this section is not a prescription to integrate a physical Grassmann field with positive weight.

## Which part of the coefficient survives projection?

Take an isometry $`B`$ as in Section 6.4, independent of the metric, the external eigenvalue and position. Write $`X=B^*L_xB`$, $`Z=B^*L_zB`$, $`N=(X+Z)/2`$. The relevant moment for this compression is
``` math
J_B=\int_0^\infty D_B(\lambda)\,d\lambda,\qquad
 f(x)=x\log(x/\Lambda^2),\quad f(0)=0
```
for any reference scale $`\Lambda>0`$. Here and below $`D_B`$ is in calibrated units, without $`c_0`$.

<div id="prop:moment" class="proposition">

**Proposition 5** (Projected curvature moment). *For the external operator and volume prescription of Section 7.1, the coefficient of $`\mathcal R`$ is $`-c_0 J_B/(48\pi^2)`$, where
``` math
\begin{equation}
 J_B=\operatorname{Tr}\!\left[\tfrac12 f(X)+\tfrac12 f(Z)-f(N)\right].
 \label{eq:moment}
\end{equation}
```
For $`d`$ retained dimensions and $`J_0=2a\log2`$ the sharp bounds are
``` math
\frac{\max(0,d-7)}{2}\le\frac{J_B}{J_0}
 \le\frac{\min(d,4)}{4}.
```*

</div>

<div class="proof">

*Proof.* Integrate each spectral logarithm to a common upper cutoff $`T`$ using the primitive $`(\lambda+x)(\log((\lambda+x)/\Lambda^2)-1)`$. The upper endpoint cancels in the limit because all dimensions match and $`2\operatorname{Tr}N=\operatorname{Tr}X+\operatorname{Tr}Z`$. The lower endpoint gives <a href="#eq:moment" data-reference-type="eqref" data-reference="eq:moment">[eq:moment]</a>, independent of $`\Lambda`$. No simultaneous diagonalization is needed.

Equivalently replace $`w`$ in <a href="#eq:metric" data-reference-type="eqref" data-reference="eq:metric">[eq:metric]</a> by
``` math
w_B(t)=\operatorname{Tr}\big[\tfrac12 e^{-tX}+\tfrac12 e^{-tZ}-e^{-tN}\big].
```
This is $`O(t^2)`$ at zero and bounded at infinity. Thus $`\int |w_B(t)|\,dt/t^2`$ is finite, and integrating the logarithm representation first in $`\lambda`$ gives $`J_B=\int w_B(t)\,dt/t^2`$. The previous dilation proof applies verbatim. Finally integrate the sharp pointwise bounds of Section 6.4. The extremizing spaces given there do not depend on $`\lambda`$, so the integrated bounds are also attained. ◻

</div>

Eight retained directions therefore guarantee at least half the unsigned benchmark under these hypotheses. Seven can erase it. In fact Section <a href="#sec:echo" data-reference-type="ref" data-reference="sec:echo">6.5</a> exhibits the distinction exactly: at a blind seven-space $`J_B=0`$ although the unreset history recovers the full gap. No right to add that history as a second determinant follows.

## The choice of measure changes the answer

Consider a separate, real gauge-field test, not an extra term to add to Section 7.1. Use the untwisted product of the de Rham complex on a closed Riemannian four-manifold with the finite Weyl calculus of , at a flat reference connection. Use nine real anti-Hermitian generators; complexifying for the Weyl basis does not double the count. Compare:

- $`k=4`$: each signed link on the two axes fluctuates independently;

- $`k=2`$: reverse links are constrained to be inverses, with the induced isometric tangent metric. Differentiating $`U^{-1}`$ gives $`-U^{-1}(\delta U)U^{-1}`$. A flat background alone does not impose this relation on fluctuations.

In each internal mode take the differential to be exterior multiplication by a vector $`v`$ with squared norm $`L`$. Use the restricted tangent space containing $`v`$ for the inverse case. The identity $`\|v\wedge b\|^2+\|\iota_{\bar v} b\|^2=L\|b\|^2`$ and cancellation of the graded product cross terms give the gauge-fixed product operators
``` math
\Delta_1+L,\qquad k\text{ real copies of }\Delta_0+L,\qquad
 \Delta_0+L\text{ for the scalar ghost}.
```
Here $`\Delta_p`$ is the external Hodge Laplacian. This specifies a linearized product comparison, not the entire MTT functional integral.

For the two arms take squared axis multipliers $`\mu^2(1-u,u)`$ and $`\mu^2(u,1-u)`$, $`0<u<1/2`$. Multiply each by the corresponding character cost $`0`$ or $`3`$ and sum to obtain $`L`$. Average the *squared* multipliers for the midpoint. Identify the quotient spaces isometrically within each marked mode. Remove the same external kernels in all arms. The four exclusive modes give the integrated moment
``` math
4\left[\tfrac12 f(au)+\tfrac12 f(a(1-u))-f(a/2)\right]\longrightarrow J_0
 \quad (u\downarrow0).
```
This limit of coefficients does not require a nonsingular link metric at $`u=0`$.

**What normalization removes.** An exact one-form of scalar eigenvalue $`\lambda>0`$ and the $`k`$ internal components have gauge vector $`(\sqrt{\lambda},v)`$ of norm $`\sqrt H`$ with $`H=\lambda+L`$. The physical complement in this block has dimension $`k`$. The Gaussian on it has precision $`H I_k`$. Dividing out a fixed gauge-parameter volume leaves an orbit Jacobian $`\sqrt H`$ multiplying the quotient partition function. Normalizing the density on the quotient cancels this factor. Thus identical normalized densities can give different comparisons of $`-\log Z`$.

## A sign test before matching Newton’s constant

Let $`K_p(t)=\operatorname{Tr}' e^{-t\Delta_p}`$. For a real Gaussian the log-determinant weight is $`1/2`$. Exact one-forms have the positive scalar spectrum. The effective external traces in the two comparisons are consequently
``` math
K_{\rm norm}=\tfrac12(K_1-K_0)+\tfrac{k}{2}K_0,\qquad
 K_{\rm gauge}=\tfrac12(K_1+kK_0)-K_0 .
```
The difference $`-K_0/2`$ is the orbit factor just derived. The second expression already includes the complex scalar ghost. Counting the ghost again would change the result.

The scalar and one-form local curvature weights before $`(4\pi)^{-2}`$ are $`1/6`$ and $`4/6-1=-1/3`$: the one-form potential is Ricci . Hence the normalized and gauge weights are $`(k-3)/12`$ and $`(k-4)/12`$. For this table and the stiffness test below, take the coefficient limit $`u\downarrow0`$ of Section 7.3. Multiply by $`J_0/(16\pi^2)=3C_4`$. In unit comparison normalization the coefficient of $`\mathcal R`$ is

<div class="center">

| Tangent choice         | Normalized overlap | Gauge partition comparison |
|:-----------------------|:------------------:|:--------------------------:|
| Four independent links |     $`+C_4/4`$     |           $`0`$            |
| Two inverse links      |     $`-C_4/4`$     |         $`-C_4/2`$         |

</div>

At fixed $`0<u<1/2`$, multiply each unshifted entry by $`\eta(u)=1+[u\log u+(1-u)\log(1-u)]/\log 2`$. Since $`0<\eta(u)<1`$, the signs and the zero are unchanged.

These are alternative calculations. Negative has the Euclidean Einstein sign in our convention. Neither the favorable entry nor a nonzero trace alone selects the physical prescription.

**A continuous control.** Keep four links but shift the two excess normal precisions by a common $`b\ge0`$ of mass dimension two, leaving the gauge gradient unchanged. Define
``` math
J_b=4[\tfrac12 f(b)+\tfrac12 f(b+a)-f(b+a/2)],\qquad \rho=J_b/J_0.
```
Only the two real normal scalars change. Their combined shift is $`(J_b-J_0)/(96\pi^2)`$. The normalized coefficient becomes $`(2\rho-1)C_4/4`$ and the gauge coefficient $`(\rho-1)C_4/2`$. For $`b>0`$,
``` math
J_b'=2\log\frac{b(b+a)}{(b+a/2)^2}<0,\qquad J_b\longrightarrow0\quad(b\to\infty)
```
by $`f''(x)=1/x`$. Thus even a small positive stiffness changes the zero gauge result, whereas the normalized comparison changes sign only at $`\rho=1/2`$. Selecting $`b`$ by demanding a favorable sign would assume what the test is meant to decide.

## From a curvature term to a metric variation

The appearance of $`\mathcal R`$ in a dilation limit does not justify differentiating the remainder. Here is a sufficient test for the unsigned functional. It separates the analytic estimate from the question of what metric is allowed to vary.

<div id="prop:var" class="proposition">

**Proposition 6** (First variation under a heat bound). *Take a smooth path $`g(u)`$ of closed spin metrics with constant Dirac nullity, $`g(0)=g`$ and $`\dot g(0)=h`$ a covariant tensor. Let $`F(u,v)`$ be the bracket in <a href="#eq:metric" data-reference-type="eqref" data-reference="eq:metric">[eq:metric]</a> at $`g(u)`$ and time $`v`$. Assume $`F`$ is differentiable in $`u`$ and, locally uniformly along this path,
``` math
\left|\partial_u\left(F(u,v)+\frac{\mathcal R(g(u))}{48\pi^2 v}\right)\right|
 \le C
 \begin{cases}
 1,&0<v\le1,\\
 1/v,&v\ge1 .
 \end{cases}
```
For a fixed $`B`$ as in Section 7.2, let $`W_B`$ denote <a href="#eq:metric" data-reference-type="eqref" data-reference="eq:metric">[eq:metric]</a> with $`w_B`$ in place of $`w`$. Then
``` math
\lim_{s\to\infty}s^{-2}\left.\frac{d}{du}W_B(s^2g(u))\right|_{u=0}
 =\frac{c_0J_B}{48\pi^2}\int_M
 \langle\mathrm{Ric}_g-\tfrac12 R_g g,h\rangle_g\,dV_g .
```*

</div>

<div class="proof">

*Proof.* Dilation replaces $`v`$ by $`t/s^2`$. The assumed derivative bound permits differentiation under the integral for each fixed $`s`$. Up to $`s^2`$ the differentiated remainder contributes at most $`C c_0\int_0^{s^2}|w_B(t)|\,dt/t=O(1+\log s)`$. The tail is bounded by $`C c_0s^2\int_{s^2}^\infty |w_B(t)|\,dt/t^2=O(1)`$. The explicit term contributes $`-s^2 c_0J_B\,\dot{\mathcal R}/(48\pi^2)`$. For a covariant variation the derivative of the volume density contributes $`\tfrac12 R_g\operatorname{Tr}_g h`$; the scalar-curvature derivative contributes $`-\langle\mathrm{Ric}_g,h\rangle_g`$ up to a divergence. The divergence integrates to zero on a closed manifold. ◻

</div>

This is a directional first variation for the stated path and bound. It is not a proof of that bound for an unknown physical spectrum. If the projection, internal scale or gauge measure varies with the metric, its derivative must also be included. Varying a background source computes a response; a metric field equation requires a dynamical variable.

**Independent spectral check.** On the unit round four-sphere $`\mathcal R=32\pi^2`$. For $`g(u)=e^{2u}g`$, the Dirac spectrum gives
``` math
F(u,v)=\frac43\sum_{j=2}^\infty(j^3-j)e^{-vj^2e^{-2u}}
             -\frac{2e^{4u}}{3v^2}.
```
The predicted limits of $`vF(0,v)`$ and $`v\,\partial_u F(0,v)`$ as $`v\downarrow0`$ are $`-2/3`$ and $`-4/3`$. Summing the spectrum and its derivative at $`v=10^{-4}`$ through $`j=\lceil\sqrt{160/v}\rceil`$ gives $`-0.66665444`$ and $`-1.33333333`$, respectively. This checks both the sign and the count of spin components, not their physical selection.

## What would fix the coupling?

Suppose an independently derived, gauge-reduced effective action admits a local expansion at low external momenta, with the physical metric normalized by the matter sector:
``` math
\Gamma_E[g]=\Lambda_{\rm vol}\,\mathrm{Vol}(g)-C_{\rm net}\,\mathcal R(g)
                  +\Gamma_{\rm rest}[g].
```
The remainder must have no further contribution at order two in metric derivatives in the regime being matched. In particular a nonlocal response cannot simply be assigned to higher order by its name.

**The numerical target.** For $`C_{\rm net}>0`$ the Euclidean matching convention is
``` math
G_{\rm ind}^{-1}=16\pi C_{\rm net},\qquad
 \overline M_{\rm Pl}^{\,2}=2C_{\rm net}.
```
Only if the single unsigned nine-mode benchmark were the complete answer would this give
``` math
G_{\rm ind}^{-1}=\frac{2 c_0\mu^2\log 2}{\pi},\qquad
 G_{\rm ind}\mu^2=\frac{\pi}{2c_0\log 2}.
```
The second equation exposes the dimensionless prediction one would have to earn. Choosing $`c_0=1`$ by a convention for a loss does not normalize a quantum action. A prediction in physical units also needs an independent determination of $`\mu`$ or its ratio to a nongravitational reference mass.

**An obstruction from normalization.** Even at fixed geometry and fixed microscopic fluctuations, consider a positive conditional density $`p(\phi|g)=e^{-S(\phi,g)}/Z(g)`$. Multiplying its unnormalized weight by $`\exp[b_R\mathcal R(g)]`$ leaves $`p`$ and all its conditional comparisons unchanged but shifts $`-\log Z`$ by $`-b_R\mathcal R(g)`$. Thus normalized data at each $`g`$ alone cannot identify $`C_{\rm net}`$. This example diagnoses the missing information; adding this factor is forbidden in the proposed derivation. A common shift also cancels from a midpoint difference of actions. That difference and the absolute metric action are distinct objects.

**A decisive calculation.** Starting without a bare curvature term, identify the microscopic variables that generate the external metric and its matter normalization. Derive which fluctuations are integrated, the orbit and ghost factors, any graded signs, and why the comparison enters the effective action at all. Compute the net coefficient once, fixing any allowed finite curvature subtraction without using $`G`$. Then control the metric variation and the continuation to a physical kinetic term. A failure at any of these steps is informative. A proof of nonuniqueness must give alternatives allowed by the same microscopic premises, not merely two different benchmark measures.

# Does a whole cycle change the phase test?

A comparison with yesterday’s response treats yesterday as fixed. On a cycle the same response also enters tomorrow’s cost. The two derivatives could in principle cancel. We test this on a supplied three-mark record. The result concerns three successive comparisons. It does not replace a regrouping of one fixed list by a different list.

**The marked pair.** Use the conditional profiles of . In the ordered frame of that calculation let $`Y(z)`$ and $`H(w)`$ have unit diagonals and oriented entries $`(12,20,01)`$ given respectively by $`(0,z,-z)/2`$ and $`(-w,0,0)/2`$, with the opposite entries conjugated. Here $`|z|,|w|\leq1`$. Their eigenvalues are $`1,1\pm |z|/\sqrt2`$ and $`1,1\pm |w|/2`$, respectively. Both act on the same three coordinates. The six-state identification and the operation that produces $`H`$ are hypotheses of this application.

For binary weight $`0<a<1`$, expansion along the first row gives
``` math
\det(aY+(1-a)H)=1-\frac{2a^2|z|^2+(1-a)^2|w|^2}{4}
        +\frac{a^2(1-a)}4\operatorname{Re}(wz^2).
```
The two subtracted terms in <a href="#eq:answer" data-reference-type="eqref" data-reference="eq:answer">[eq:answer]</a> are independent of phase. Consequently the gap is strictly increasing in $`\operatorname{Re}(wz^2)`$ at fixed radii. The kinetic comparison in uses squared Hilbert–Schmidt distances between positive square roots. With $`w`$ replaced by $`dw`$, $`0<d\leq1`$, its only phase-dependent term is $`\tfrac12 v(|z|^2/2)u(d^2|w|^2/4)d\,\operatorname{Re}(wz^2)`$ in the notation of that paper. The coefficient is positive, so both tests order the real parts alike. We do not add them as two energies.

Ordinary quantum trace distance would give a different test. Conjugation by $`\operatorname{diag}(-1,1,1)`$ sends $`Y(z)-H(w)`$ to $`-(Y(z)-H(-w))`$. The trace norms agree even when the real parts have opposite signs.

<div id="prop:cycle" class="proposition">

**Proposition 7** (Three moving marks). *Let $`s_0,s_1,s_2`$ have magnitudes at most one, with indices modulo three. Compare $`Y(s_{j+1})`$ with $`H(d_j s_j)`$ at each edge, using $`0<d_j\leq1`$. Use either the binary gap at fixed positive weights or the supplied kinetic comparison. Stationarity of the sum under independent angular variations holds exactly when every $`s_j s_{j+1}^2`$ is real.*

</div>

<div class="proof">

*Proof.* Write $`b_j`$ for the derivative of the $`j`$th cost when its earlier phase increases. Both costs are strictly increasing functions of the real part with strictly positive derivative. Thus $`b_j`$ vanishes precisely when $`\operatorname{Im}(s_j s_{j+1}^2)=0`$. The derivative in the later phase is $`2b_j`$. At a stationary point $`b_j+2b_{j-1}=0`$ at each vertex. Going around gives $`b_0=-8b_0`$, so all three vanish. The converse follows by addition. ◻

</div>

## Nine equal minima and a fixed drive

Take the periodic solution of $`s_{j+1}=\rho s_j+\omega^{j+1}`$, with $`0<\rho<1`$ and $`\omega=\exp(2\pi i/3)`$. It is $`s_j=\omega^j/(1-\rho\bar\omega)`$. Every edge has the same triangle product
``` math
s_j s_{j+1}^2=
 \frac{\rho^3-1-3\rho+\omega(\rho^3+3\rho^2-1)}
 {(1+\rho+\rho^2)^3}.
```
Thus Proposition <a href="#prop:cycle" data-reference-type="ref" data-reference="prop:cycle">7</a> gives precisely $`\rho^3+3\rho^2=1`$. The root lies between $`0.5320888`$ and $`0.5320889`$. At this root every triangle product is negative real. All three terms attain their minima simultaneously at fixed magnitudes, even with different fixed positive binary weights on different edges.

**How many phase choices remain?** Let $`u,v,w`$ be unit complex multipliers of the three entries in order. Since each term already attains its minimum, equality of total costs requires equality on every edge. The three equations are
``` math
uv^2=vw^2=wu^2=1 .
```
They give $`w=u^{-2}`$, $`v=u^4`$ and $`u^9=1`$. Conversely $`(u,u^4,u^7)`$ works for every ninth root $`u`$. This gives exactly nine phase triples. For example $`u=\exp(2\pi i/9)`$ leaves the cost unchanged while changing the successive phase ratios. Requiring the same advance $`s_{j+1}/s_j=\omega`$ leaves only the three common multipliers with $`u^3=1`$. Requiring the original drive as well leaves only $`u=1`$.

**Which variable can move?** The stationarity test varies the three angles in the space of profiles and then evaluates the derivatives on the driven orbit. If the recurrence is imposed throughout the variation, the difference of two periodic solutions obeys $`x_3=\rho^3x_0=x_0`$. It must vanish. In that constrained problem no angle can be varied to determine $`\rho`$.

The opposite freedom matters too. Rotate the source relative to the marked comparison by a single phase $`u`$. The whole solution rotates by $`u`$, and its common triangle product $`T`$ becomes $`u^3T`$. Since $`T\ne0`$, one can set $`u^3=-|T|/T`$ for every $`\rho`$. The same minimum in the angular variables is then attained at each retention, with its own radii. An actual prediction therefore needs a fixed relative reference and a reason to require stationarity in the larger space.

These calculations compare marked histories. They do not determine which state the physical action keeps. In particular, regrouping a list cannot create a missing record, and a count of the nine phase choices gives no count of particles or turns of an integral cycle.

# Which transport minimizes a recursive comparison?

Preserving a reading does not specify how a later detector moves. We can now distinguish two proposals on one phase pair of Full Q79: move the frame as little as possible, or change the repair form as little as possible. They have different experimental consequences even when the two proposals carry precisely the same projection.

## Fix the moving subspace first

Here are the finite inputs from , included to specify the comparison. On two copies of $`M_3(\mathbb C)`$ put
``` math
R=I_3-E_{00}+E_{10}+E_{02},\quad A X=(RX+XR)/2,\quad
 D=\begin{pmatrix}0&A^*\\ A&0\end{pmatrix},\quad H=D^2 .
```
Let $`K`$ project onto $`\ker D`$ and $`m`$ multiply by $`E_{00}`$ on the same side of both copies. Put $`Z=2m-I`$, $`K'=ZKZ`$, $`C=I-K-K'`$, $`F=CDC`$ and $`V=e^{-itD}`$. Here $`t`$ is a reversible angle. We use $`KK'=0`$, $`K'DK'=0`$ and $`K'HK'=K'/2`$. The coherent capture calculation gives the admissible paths for this test:
``` math
U(0)=I,\qquad UKU^*=K,\qquad UK'U^*=K'_t:=VK'V^* .
```
In particular $`U=V`$ is admissible. These conditions are inputs from the proposed harmonic reading, not consequences of the regrouping law.

**Minimum speed.** For $`G=i\dot U U^*`$, differentiation gives $`[G,K]=[G-D,K'_t]=0`$. In the orthogonal splitting by $`K,K'_t`$ and the remaining subspace, only the off-diagonal blocks are prescribed. Minimizing the Hilbert–Schmidt norm sets the three diagonal blocks to zero. Integration gives the unique horizontal lift
``` math
G_{\rm hor}=i[\dot K'_t,K'_t]=V(D-F)V^*,\qquad
 \Gamma=V e^{itF}.
```
It has squared speed $`2`$. This answers a question about an already specified path of projections.

**Minimum change of the repair form.** On $`K^\perp`$ compare $`H`$ and $`U^*HU`$ on the same input with equal weights. They are positive definite there and have equal determinant. Theorem <a href="#thm:main" data-reference-type="ref" data-reference="thm:main">1</a>, divided by its calibration $`c_0>0`$, gives
``` math
j(U)=\log\det((H+U^*HU)/2)-\log\det H .
```
Every determinant here is restricted to $`K^\perp`$. Strict concavity makes the minimum zero, attained exactly when $`[U,H]=0`$, since $`V`$ already attains it. The horizontal lift is not such a minimizer. For $`H^+`$ the inverse on $`K^\perp`$ extended by zero, expansion gives
``` math
j(\Gamma)=\frac{t^2}{8}
 \operatorname{tr}\!\left[(H^+ i[D-F,H])^2\right]+O(t^4)
 =\frac{1245}{2048}t^2+O(t^4).
```
Indeed the linear terms cancel between the midpoint and the two endpoints, and conjugation sends $`t`$ to $`-t`$ in these real matrix frames. The last trace is a rational matrix calculation . There is no regulator on the harmonic nullspace.

## A detector that follows the frame

Write $`S=U^*V`$. For every minimum of $`j`$, $`S`$ commutes with $`H,K,K'`$. In the mirror basis of , $`H`$ on $`K^\perp`$ has eight distinct eigenvalues, each twice. In this basis $`K'`$ has blocks $`b_i\bar b_j I_2`$, all $`b_i\ne0`$, by cyclicity of the reflected line. Commutation forces the eight two-dimensional unitary blocks of $`S`$ to coincide. Since the mark is identical in both mirror copies, $`S`$ commutes with the compression of $`m`$ to $`K^\perp`$. Consequently any Hermitian difference $`d=CdC`$ with $`md=0`$ satisfies
``` math
\operatorname{tr}(dV^*UmU^*V)=\operatorname{tr}(dS^*mS)=0 .
```
This conclusion is independent of which minimum is selected.

For a reproducible contrast let $`P`$ denote the one-grade mark, $`Q=I-P`$, and define $`B`$ and a symmetric real $`J`$ by
``` math
B(x,y,l,b,m_0,n)^{\mathsf T}=
 \begin{pmatrix}x&l&b\\b&y&m_0\\l&n&y\end{pmatrix},\qquad
 J=\begin{pmatrix}
 0&0&0&0&1&0\\0&0&-1&0&1&-1\\0&-1&0&0&0&0\\
 0&0&0&0&1&0\\1&1&0&1&0&0\\0&-1&0&0&0&0
 \end{pmatrix}.
```
Here $`B`$ is a map to vectorized matrices. Take the difference $`d=\operatorname{diag}(0,QBJB^*Q)`$, with its overall preparation factor suppressed. It has trace zero, $`d=CdC`$ and $`md=0`$; its positive and negative parts can be normalized by a common factor. For either side, substitution in the trace gives the following contrasts in this normalization:
``` math
\begin{array}{ll}
 \text{fixed detector }m & -5t^4/48+O(t^6),\\
 \text{detector }\Gamma m\Gamma^* & t^2/4+O(t^4),\\
 \text{detector }UmU^*,\ j(U)=0 & 0 .
\end{array}
```
To reproduce the first two rows, use respectively $`G_0=D,F`$ in $`\operatorname{tr}(d e^{itG_0}m e^{-itG_0})`$. The quadratic coefficient is $`\operatorname{tr}(dG_0mG_0)`$, respectively $`0,1/4`$. For $`D`$ the fourth coefficient is $`\operatorname{tr}(dD^2mD^2)/4-
\operatorname{Re}\operatorname{tr}(dDmD^3)/3`$. Odd coefficients vanish by reality. A passive change of coordinates does not change the first row: the operator must then also be expressed in the new coordinates. The other rows change the physical readout.

Thus if the chosen cost compares these two repair forms and a detector physically follows its minimizing frame, this test loses its contrast. Regrouping alone selects neither the forms to compare nor the motion of an apparatus. The coefficient above is a dimensionless internal comparison, not the Einstein–Hilbert coefficient of Section 7.

# Can a running comparison move matter?

## Two ratios that must not be interchanged

The subdivision identity prices a specified history. To ask what happens next, consider an additional rule: keep previous entries, include both directions at equal weight and choose the next common positive rate to minimize the instantaneous increase of the full list charge. On the marked nine modes, let $`a`$ be this rate, $`B`$ its running mean and $`U`$ the running mean of the recorded means. For log total weight $`\tau`$ put
``` math
B'=a-B,\qquad U'=B-U,\qquad c=U/B,\qquad r=a/B .
```
The two rank-six directional projections have mean trace per mode $`k=2/3`$. With the stated internal floor $`kB`$, the mean response has log determinant
``` math
\log(kU)+4\log(kU+B/2)+4\log(kU+B).
```
In the increment, the derivative with respect to $`\log a`$ comes from $`B'`$ and the two current leaves. The derivative of the displayed determinant with respect to $`B`$ is $`P(c)/B`$. Each leaf has six active directions, giving together
``` math
I_{\log a}=r\left[P(c)-\frac{6}{r+k}\right],
 \qquad P(c)=\frac{2}{kc+1/2}+\frac{4}{kc+1}.
```
For $`c\geq1`$ the bracket changes sign exactly once on the positive axis. Thus $`r=6/P(c)-k`$. Substituting in $`c'=1-cr`$ gives
``` math
c'=\frac{2c+3}{3(c+1)}(1+c/4-c^2),\qquad c(0)=1.
```
The prefactor is positive. The ratio $`U/B`$ increases to $`(1+\sqrt{65})/8`$, whereas $`a/B`$ tends to $`(\sqrt{65}-1)/8`$. Since the latter is less than one, $`B'/B`$ is eventually bounded above by a negative constant. A persistent relative difference does not imply a finite amount of energy stored at late times. Minimizing over the whole past, or resetting the reference, would be different rules.

## An independent calculation on the shift pair

For the shift slot write $`h=E_{00}`$, $`b=(I-h)/\sqrt2`$ and use ordinary Hilbert–Schmidt units. With the shift link $`T(X)=(SX+XS)/2`$, $`S=\operatorname{diag}(0,-\bar\omega,-\omega)`$, $`\omega=e^{2\pi i/3}`$, put $`H=(h,0)`$, $`B_1=(b,0)`$ and $`R_1=(0,T^\dagger b)`$. The two-grade flip interchanges $`B_1,R_1`$ and kills $`H`$. Restrict to $`V_\pm=(H,(B_1\pm R_1)/\sqrt2)`$. The two centre amplitudes of these columns form the matrix
``` math
M_\pm=\frac1{\sqrt3}\begin{pmatrix}1&1\\0&\pm1/2\end{pmatrix}.
```
On diagonal coefficients the Weyl Laplacian is three times the complement of the centre on each grade. Its compression is
``` math
3(I-M_\pm^\dagger M_\pm)
 =\begin{pmatrix}2&-1\\-1&7/4\end{pmatrix}.
```
Under negative linear repair the second amplitude divided by the first obeys $`\dot c=1+c/4-c^2`$. The centre on the first grade starts the ratio at one. Thus both signs reproduce the previous oriented path up to a change of time, including the initial value. This is not a fitted frequency. Neither sign is selected. The compression need not be invariant under the original evolution.

The normalized occupation $`c^2/(1+c^2)`$ can be paired with a relative phase by the ordinary complex kinetic form. But $`U/B`$ is invariant under common rescaling of both stored means. On this identification its occupation supplies no dependence on that scale. Neither the ratio match nor the kinetic pairing gives the momentum conjugate to an evolving metric.

## A separate test after the drive stops

Do not identify the archive variable $`c`$ with a drive. Instead use the common positive weak profile $`v=\operatorname{diag}(\cos\xi,\sin\xi/\sqrt2,\sin\xi/\sqrt2)`$. For the cyclic permutation of diagonal entries the flat direction is at $`\tan\xi_0=\sqrt2`$. Half the squared difference from the permuted vector is $`(3/2)\sin^2(\xi-\xi_0)`$. There is a test of what averaging loses. Put $`Y=TT^\dagger`$ for the shift link above and let $`\mathcal L`$ denote the Weyl Laplacian. In the basis $`h,b`$, the restriction of $`Y`$ is $`\operatorname{diag}(0,1)`$ and that of $`\mathcal L`$ has rows $`(2,-\sqrt2)`$ and $`(-\sqrt2,1)`$. Their commutator vanishes on the orthogonal complement: the remaining diagonal difference is a common eigenvector and $`Y`$ is scalar on off-diagonals. Thus $`-[\mathcal L,Y]^2/2`$ projects onto this same plane. For $`r=(3/2)\sin^2\xi`$ its tangent $`dv/dr`$ at $`r=1`$ is $`[\mathcal L,Y](I/\sqrt3)/2`$. Averaging over the cyclic permutation before recording the tangent annihilates it.

In the induced unit metric the negative gradient after switch-off at $`s_0`$ gives
``` math
\tan(\xi(s)-\xi_0)=
 e^{-3(s-s_0)}\tan(\xi(s_0)-\xi_0).
```
This curve has no velocity at the minimum before a disturbance. The response can recover while its past remains distinguishable. For example a prescribed homogeneous rest energy $`m(3/2)\sin^2\xi`$ changes the phase relative to an undisturbed path by the time integral of the energy difference. One needs a physical clock and a reference path even to pose that comparison. In the one-doublet export this change is also a variation of the total scalar amplitude. It is not evidence for a new propagating field, a source of gravitational stress or an Einstein term.

The calculations in this section are detailed in the working notes *Carried Reference*, *Ordered Momentum* and *Full Q79: can matter follow a geometry that recovers?* (24 December 2026). The respective checks are `carried_reference_check.py`, `ordered_momentum_check.py` and `gauge_profile_check.py`.

# Can a minimum select the order of reuse?

A recorder may retain every previous loss. Does the cost then decide which orientation a new repair should use? The following construction gives different answers to two related questions. A minimum need not select the winding. An experiment with calibrated input and output can nevertheless identify the intervening transfer.

## The same prefix and the same incremental cost

Consider the shift square of Full Q79 in the sheet frame. In $`M_3(\mathbb C)`$ let $`J=I_3`$ and let $`P_k`$ be the orthogonal projectors onto the three Fourier columns, indexed from zero. As a Hilbert–Schmidt operator, $`H`$ has rates $`0,1,1`$ on $`P_0,P_1,P_2`$, respectively, and $`1/4`$ on their six-dimensional orthogonal complement. Indeed in Fourier coordinates it is $`T_ST_S^*`$ with $`T_S X=(SX+XS)/2`$, $`S=\operatorname{diag}(0,-\omega^2,-\omega)`$, $`\omega=\exp(2\pi i/3)`$. For a marked triple of unit phases define
``` math
G=\operatorname{diag}(z_0,z_1,z_2),\quad K=\operatorname{Ad}_G H\operatorname{Ad}_{G}^{-1},
 \qquad A=e^{-sH},\quad B=e^{-sK}.
```
Put $`P=P_0,\ Q=GPG^*`$. Thus $`HJ=J-P,\ KJ=J-Q`$. The antiunitary $`\Theta X=G\overline X G^*`$ is an involution: conjugation exchanges $`P_1,P_2`$ and preserves their rates. It fixes $`J`$ and exchanges $`H,K`$.

Here we supply the relative conjugation. A left multiplication, a change of basis applied to all fields together, and a physical propagator need not have this form. On the marked ordered surface of , $`z_i`$ is the character of one primitive elliptic handle on the $`i`$-th root. On an edge choose $`w=z_i/z_j,\ i\ne j`$, with primitive nonzero integral winding $`[w]`$. This is possible since the two independent root coordinates supply an integral basis in degree one there. Equivalently, to test the argument on a circle alone use a loop on which $`w`$ winds once. The conclusion is about the indicated edge before any projection to an unordered base.

Write the letters in chronological order, so the first two visits $`AB`$ leave state $`BAJ`$. For any positive semidefinite rate $`L`$,
``` math
X\longmapsto
 \left(e^{-sL}X,\ \left[u\longmapsto\sqrt{2L}e^{-uL}X\right]_{0\le u\le s}\right)
```
is an isometry into the state plus a square-integrable record. This follows by integrating the derivative of the squared norm. Extend each visit by the identity on every earlier record. Nothing has to be reset.

Compare the third choices $`ABA`$ and $`ABB`$. For each prefix use the entire list of equal-weight forms, with the same positive floor added to $`H`$ and $`K`$ only in the log-determinant cost. The first two prefixes agree. At the third prefix the spectra of the two means agree by $`\Theta`$, and so do the sums of the leaf log determinants. Hence the incremental costs agree, including when the cost is multiplied by the number of visits. Nonetheless
``` math
\frac3s(ABAJ)_{ij}=2+w+e_1,\qquad
 \frac3s(B^2AJ)_{ij}=1+2w+e_2,\qquad
 |e_\nu|\le 27\sqrt3\,s/2 .
```
Each heat and its first two derivatives has norm at most one. The second derivative of the product on $`J`$ is therefore bounded by $`9\sqrt3`$. Taylor’s theorem proves the uniform estimates. For $`0<s\le1/32`$ both errors are strictly below one. The first edge deforms to a positive constant without a zero, the second to $`2w`$. The respective winding classes are $`0,[w]`$. Pricing the two candidate forms by their whole-list cost gives a tie. Comparing the actual transported states instead would be a different law.

## Even the unique optimal next form does not fix a history

Allow an arbitrary positive next form of fixed mass. By grouping, the only variable charge is the binary gap between the old mean and the added form. Strict concavity of log determinant gives a unique minimum at equality. Removing the common comparison floor, the new rate is $`T=(H+K)/2`$. The same rate remains optimal on every further step. Compare opposite orders of the old visits, then the very same mean for a duration $`rs`$, with $`r\ge0`$ fixed:
``` math
X=e^{-rsT}BAJ,\qquad X'=e^{-rsT}ABJ=\Theta X .
```
At corresponding times the norm curves of both states agree, including every earlier loss integral. They have the same unordered list and the same continuation. For sufficiently small positive $`s`$, however, their edge classes are $`0`$ and $`[w]`$.

To see why the order matters, expand $`3X_{ij}/s`$. The leading term is $`(1+r/2)(1+w)`$, whose real part only vanishes on $`w=-1`$. There the real part of the coefficient of $`s`$ is $`7/18`$. Indeed the continuation terms at second order are multiples of $`(H+K)^2J`$, which is fixed by $`\Theta`$ and has purely imaginary edge there. The uncoupled heat formula is
``` math
e^{-sH}Z=cZ+(1-c)P\operatorname{Tr}(PZ)
           +(b-c)\sum_{k=1,2}P_k\operatorname{Tr}(P_kZ),
 \quad b=e^{-s},\quad c=e^{-s/4}.
```
Apply first this formula to $`J`$ and then its $`G`$-conjugate. For $`w=-1`$, $`|\operatorname{Tr}G|^2=1`$; the real part of $`3(BAJ)_{ij}`$ is $`-(1-b)(1+5b-6c)/9=7s^2/18+O(s^3)`$. Continuity gives a positive first correction near the whole opposite-phase locus. Away from this neighborhood compactness gives a strictly positive lower bound for the leading real part. The remainder is uniform. Thus $`X_{ij}`$ lies in the right half-plane, whereas $`X'_{ij}=w\overline{X_{ij}}`$, as claimed.

A perfectly symmetric starting state driven only by the mean has yet another problem. Its edge $`f`$ obeys $`f=w\overline f`$. A nowhere-zero edge would require $`2[f]=[w]`$, impossible for a primitive class. Averaging the two opposite histories before reading the edge has the same obstruction.

## Would minimizing the total loss do better?

For the two final choices with prefix $`AB`$, minimizing loss is maximizing final norm. Take $`G=\operatorname{diag}(1,1,\omega)`$ up to a common phase. All nine overlaps $`\operatorname{Tr}(P_iGP_jG^*)`$ equal $`1/3`$. Put $`W=BAJ,\ c=e^{-s/4},\ a=c^4,\ d=(1+2a)/3`$. The coordinates of $`W`$ against the two projector triples are
``` math
(q_0,q_1,q_1)=(d,ad,ad),\qquad
 (p_0,p_1,p_1)=(c+(d-c)d,ca+(d-c)d,ca+(d-c)d)
```
in the new and old frames respectively. By the heat formula,
``` math
\begin{split}
 \|BW\|^2-\|AW\|^2&=(1-c^2)(q_0^2-p_0^2)
                              +2(a^2-c^2)(q_1^2-p_1^2)\\
 &=(1-d)(d-c)\big[(1-c^2)(q_0+p_0)
                                  +(c^2-a^2)(q_1+p_1)\big].
 \end{split}
```
The bracket is positive. Divide by $`1-c^2`$; the second multiplier is $`c^2(1+c^2+c^4)<3`$. If $`q_1+p_1<0`$, use $`q_1+p_1>-c(d-a)`$ and $`q_0+p_0=d+d^2+2c(d-a)`$. Otherwise both terms suffice directly. Now $`3(d-c)=(c-1)(2c^3+2c^2+2c-1)`$ is negative for $`1/2\le c<1`$ and positive at $`c=1/4`$. Short steps strictly prefer the first schedule at this geometry, long ones can prefer the second. This is a pointwise test, not optimization of a space integral over the base.

## Measurement is a different question

Suppose calibrated early and late maps $`R_0,L_0`$ give the entire complex response $`\mathcal K=L_0 M R_0`$, with no other contribution. If $`R_0`$ is onto and $`L_0`$ injective, a right and left inverse recover $`M`$. The rank of $`M`$ cannot suffice: every finite heat word above is invertible. Test the specific two-visit hypothesis $`M=e^{-tK}e^{-sH}`$, $`s,t>0`$. Whenever $`0<\operatorname{Tr}(PQ)<1`$ the generators cannot commute. Their simple null lines would have to agree or be orthogonal. Consequently $`Me^{rH}`$ is Hermitian for real $`r`$ precisely at $`r=s`$: at any other value the two positive factors would commute, hence so would their Hermitian logarithms. In the eigenbasis of $`H`$ take a nonzero entry across unequal rates $`h_i,h_j`$. Then
``` math
M_{ij}/\overline{M_{ji}}=\exp(s(h_i-h_j)),\qquad
  t=-\tfrac27\log\det M-s .
```
The second formula uses the operator traces $`7/2`$ of each generator. Test every such ratio, the sign of the determinant and both durations. The eigenvalue-one line of $`Me^{sH}`$, reshaped and divided by its ordinary trace, gives $`Q`$. Verify its idempotence, Hermiticity and diagonal $`1/3`$, recover $`3Q_{ij}=z_i/z_j`$, and check the entire original product. At commuting points this duration test need not work.

All these data could be available on a calibrated charged line . The ordered measurement is stronger than one survivor reading on $`J`$. Neither reconstruction nor a nonzero sequential response proves that the dynamics actually inserts this relative conjugation. In particular the winding is an input to a separate integral cup product; it is not the vanishing of that product. Nor does the timing of two heat visits determine a gravitational coupling.

## What exactly must persist?

Consider two positive reciprocal numbers $`r`$ and $`1/r`$. Their equal-weight scalar gap at unit calibration is
``` math
\log\big((r+1/r)/2\big)=\log\cosh(\log r).
```
Setting $`r=y/y_*(x)`$ compares a current amplitude with a reference specified at the same load. For $`r=1`$ neither the value nor the first derivative reveals which rule was used to supply the reference. The second variation at equality is $`(\delta\log y-\delta\log y_*)^2`$. It vanishes identically if the reference is continually overwritten with the current value. It need not vanish for an independent record.

This is consequential in the rotating comparison of *Projection-First Dark-Sector Diagnostics*. Keeping one specific-charge reference can stabilize the small longitudinal oscillations in a regime where comparison with the instantaneous state cannot. Comparing the same quantities across fixed finite spatial windows instead subtracts a smoothed mean; the resulting restoring coefficient can vanish at long wavelengths. The examples use the same regrouping law. It does not choose the physical argument list, the reference, the spatial range or the conversion from a gap to energy. Nor does a stable local comparison imply a global minimum for a redistribution at fixed totals.

# Can an unfinished repair be remembered at rest?

Consider a cost $`C`$ restricted to its admissible manifold. At a constrained minimum its tangential derivative can vanish although $`C>0`$. Both a gradient motion and a skew motion driven by that derivative then permit rest. An intervention can nevertheless reveal a response. These observations distinguish three questions: what is being compared, how the history is retained and what supplies a force.

## Three comparisons on one rotating profile

Use the matrix action $`T_R X=(RX+XR)/2`$ in the coefficient space of , with the Hilbert–Schmidt metric. Set
``` math
R=\begin{pmatrix}0&0&1\\1&1&0\\0&0&1\end{pmatrix},\qquad
 A=T_RT_R^*,\qquad
 H(w)=\tfrac12\begin{pmatrix}0&-w&\bar w\\-\bar w&0&0\\w&0&0\end{pmatrix}.
```
Take $`V=H(1)`$, $`Y=H(i)`$, a real unit diagonal $`g`$ with equal last entries and $`v=\sqrt{1-y}\,g+\sqrt y(\cos\psi\,V+\sin\psi\,Y)`$. Use an admissible radius $`0<y<1`$. First apply a positive strictly convex spectral function $`h`$ to $`A`$ on the full nine-dimensional complex space, then take the reading on $`v`$.

Here are details of the small spectral calculation. Transpose and interchange the last two axes on both sides. The resulting linear involution commutes with $`A`$; $`g`$ is even and $`V,Y`$ are odd. On the odd space, in the basis obtained by applying the antisymmetric projection to matrix units, the characteristic polynomial is $`x^3-2x^2+3x/4-1/16`$. The three roots are distinct and positive. The expectation triples for $`I,A,A^2`$ on $`V,Y`$ are
``` math
(1,3/8,7/16),\qquad (1,3/8,3/16),
```
with zero real cross terms, by multiplying the displayed matrices. Interpolate $`h`$ on the three roots by $`c_0+c_1 x+c_2x^2`$. The second divided difference $`c_2`$ is positive. It follows that
``` math
b(\psi)=\langle v,h(A)v\rangle=\alpha+\beta\cos(2\psi),
 \qquad \beta=yc_2/8,\quad \alpha>\beta .
```
An affine reading of the rate does not distinguish the two axes. Restricting the rate to the matched angular plane and only then applying $`h`$ would also lose this difference.

Rotate the apparatus relative to the input and write $`b_j=b(\psi+2\pi j/3)`$ for $`j=0,1,2`$. Put $`r=\beta/\alpha`$. Ordinary addition cancels the angular term. Multiplication gives
``` math
\frac{b_0b_1b_2}{\alpha^3}
       =D=1-\tfrac34r^2+\tfrac14r^3\cos(6\psi).
```
Thus the equal-weight logarithmic gap on these three scalar forms is $`-\log D/3`$, before its overall scale. For a second interpretation take $`h(x)=q/(q+x)`$, $`q>0`$, and minimize $`\langle X,(qI+A_j)X\rangle`$ with $`\langle v,X\rangle=1`$ on each visit, using the corresponding rotated operator $`A_j`$. Completing the square gives the rates $`q/b_j`$. The gap for these rates is $`\log(1-r^2/4)-2\log D/3`$. Both costs favor $`\psi=k\pi/3`$ at fixed nonzero radius. Neither forces a nonzero radius if zero is allowed. At $`q=1`$ one has $`c_2=16/61`$; for $`y=1/4`$ the product’s peak minus trough is $`\beta^3/2=1/3631696`$.

A fixed linear history acting on one such input cannot turn this statistic into an unconditional sixth harmonic of a quadratic measurement. The vector has Fourier powers only $`-1,0,1`$; a quadratic reading has orders at most two. With $`n`$ copies the bound is $`2n`$. Three suffice for a product measurement of three effects with $`0<h(A_j)\le I`$. This bound does not apply to a nonlinear statistic of already recorded readings or a protocol whose controls depend on the angle. Three visits with one unreset input are not three independently prepared copies.

## A comparison with a fresh visitor

For the dynamical test, vary the duration and load of a first encounter. Remove that input, wait and compare the ordinary count of a newly prepared particle with the count after an empty first interval. The short-product result of establishes a difference for some such controls if the same interaction supplies the force and the reading, the relative motions are available, and the kinetic and release conditions hold. No extra record term is used. Conversely a local co-moving comparison can keep the marked charge and interaction values but give no difference. It is the derivative away from the reference that distinguishes the two realizations.

This narrows the physical recursion question. A finite response can be obtained without prescribing initial circulation. The calculation does not yet select the physical transport from the cost of regrouping. Nor does it turn a history-dependent count into the common covariant functional required for the Einstein–Hilbert calculation above. The decisive comparison would derive both the interaction and its metric variation from the same action.

# How much motion survives a finite repair?

The comparison law groups a list of positive forms. It does not say whether the particle sees an entry before repair, part way through, or only at a minimum. This distinction can be computed without postulating any relation between the repair parameter and a clock.

Use the determinant-one unitary chart with inverse reverse links of  in the order of . Set
``` math
X=\operatorname{diag}(1,\omega,\bar\omega),\quad
 Ze_i=e_{i+1},\quad \omega=e^{2\pi i/3},\qquad
 C(U,V)=\tfrac12\|UV-\omega VU\|_{\rm HS}^2 .
```
Indices are cyclic. We use the product trace metric and the unscaled negative gradient of this curvature cost. At $`(X,Z)`$ write the tangent as $`(iuX,ivZ)`$ and put $`A=1-\operatorname{Ad}_X,\ B=1-\operatorname{Ad}_Z`$. Removing the right factor $`iXZ`$ from the differentiated defect gives $`J(u,v)=Bu-Av`$. A common infinitesimal rotation is $`d h=(Ah,Bh)`$. Since the two adjoint actions commute,
``` math
Jd=0,\quad JJ^*=d^*d=L,\qquad
 J^*J+dd^*=\operatorname{diag}(L,L).
```
On $`X^aZ^b`$, $`L`$ has eigenvalue $`|1-\omega^a|^2+|1-\omega^b|^2`$. The identity mode is excluded. Fixed spectra require $`u`$ to lie in the range of $`A`$ and $`v`$ in the range of $`B`$. Where just one index is nonzero the allowed tangent is already a common rotation. With both nonzero the horizontal complement has eigenvalue six and real dimension four. No damping of a common rotation was used.

It follows that the derivative of the gradient flow on this relative tangent is $`D_s=e^{-6s}I`$. Take a column force $`b`$, a row reading $`a`$ and a positive inertia $`M`$ on it. If both visits use the evolved letter, the leading response at fixed inertia is
``` math
aD_s M^{-1}D_s^*b=e^{-12s}aM^{-1}b .
```
For $`b=a^*\ne0`$ this is positive at every finite age. But if the surviving kinetic form is pulled back by exactly the same evolution, then
``` math
aD_s(D_s^*M D_s)^{-1}D_s^*b=aM^{-1}b .
```
This identity uses invertibility at finite $`s`$. It cannot be applied to the rank loss of a literal projection onto the minimum.

These alternatives even agree at age zero. They distinguish evolution with a held inertia from a change of variables in the entire response. Neither an information loss calculated for a given list nor a nonzero curvature of that loss assigns the matter coupling, the inertia, or the time of observation. A comparison in which a vector current remains but the local shape force vanishes is given in . This is why the kinetic measure in the gravitational question cannot be supplied by the regrouping law alone.

# Scope and physical tests

These tests apply independently of the curvature example.

**Test the retained information.** If the next comparison can distinguish two resolved blocks of equal weight and equal mean, the proposed state is insufficient. Retain the missing variable or restrict the application. A physical interaction, an intervening record and a change of the identified input are not redundant refinements. In particular, <a href="#eq:law" data-reference-type="eqref" data-reference="eq:law">[eq:law]</a> does not impose associativity on a compressed product with nonzero higher operations.

**Separate a static comparison from motion.** On the four doubly active Weyl coefficients, both directional responses are $`(\lambda+a)I`$. The gap there is zero. This does not forbid energy exchange within that space. For example, a source can shift the equilibrium and change the off-diagonal entries of the Hessian. The companion transfer calculation compares neighboring configurations, not the two frozen operators. Even when the same logarithmic rule is used, these are different pairs of arguments.

**Test a candidate intervening law.** If the intervening evolution on the same nine coordinates is $`K=\exp(-\tau G)`$ for a fixed Hermitian $`G\ge0`$ and finite $`\tau\ge0`$, then
``` math
e^{-\tau\|G\|}\mathcal E_s\ \le\ \mathcal E_s(K)\ \le\ \mathcal E_s
```
in the order of Hermitian forms, by <a href="#eq:transport" data-reference-type="eqref" data-reference="eq:transport">[eq:transport]</a>. Both directions survive at finite repair time even when $`G`$ mixes observed and unobserved coordinates. By contrast, invertibility alone is insufficient: a unitary that swaps $`S^\perp`$ with a two-plane in $`S`$ gives zero contrast. This tests a single intervention. It does not show that the information is lost at all later times.

**Test the action.** A positive normal square loses the output sign and cannot distinguish inverse chiral determinants. The marked unit obstruction in uses an additional period comparison. Neither anomaly cancellation nor analytic descent is determined by choosing an order of visits.

**Test the measure.** An application of <a href="#eq:metric" data-reference-type="eqref" data-reference="eq:metric">[eq:metric]</a> must identify the marked pair in the physical field space, account for discarded modes and their statistics, and establish the coefficient with which the comparison enters the action. The cutoff and propagation issues in remain. The calculation does not justify adding a second Einstein term to a theory already containing one, select Newton’s constant or give a Lorentzian continuation.

The first unresolved question is whether incomplete closure changes the next admissible physical response, and whether the same dynamics justify the comparison law. The gravitational test asks more: does that same theory generate a dynamical metric and fix $`C_{\rm net}`$? A theory that imports an Einstein term may be tested for consistency, but cannot use that term to answer the derivation question.

<div class="thebibliography">

99 P. Nero, *The Book on Modal Triplet Theory: An Interpretive Guide*, v13, December 2026, chapter on the rank pattern. P. Nero, *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows*, v21, December 2026, sections on repair flow and finite Weyl completion. F. Bourguignon, [Decomposable income inequality measures](https://doi.org/10.2307/1914138), Econometrica **47** (1979), 901–920. S. Sra, *Positive definite matrices and the S-divergence*, [arXiv:1110.1773](https://arxiv.org/abs/1110.1773), Theorem 4.15. A. Banerjee, S. Merugu, I. S. Dhillon and J. Ghosh, [Clustering with Bregman divergences](https://www.jmlr.org/papers/v6/banerjee05b.html), J. Mach. Learn. Res. **6** (2005), 1705–1749. F. Nielsen, [Revisiting Chernoff information with likelihood ratio exponential families](https://doi.org/10.3390/e24101400), Entropy **24** (2022), 1400. P. Nero, *Born-Compatible Record Measures and the Classical Concentration Limit*, v4, December 2026, stopped instrument and Hessian-source discussion. D. V. Vassilevich, [Heat kernel expansion: user’s manual](https://arxiv.org/abs/hep-th/0306138), Phys. Rep. **388** (2003), 279–360. P. Nero, *The Spectral Action as a Conditional Shadow of Coherent Fixed-Point Geometry*, v4, December 2026, section on proper time and cutoff nonuniqueness. P. Nero, *Resonant Transfer in a Three-Sheet Closure Model*, companion manuscript 0.2 (2026), Sections 4–5. P. Nero, *The Proto-Spinor: Conditional Spinorial Closure and the q79 Interface*, v13, December 2026, moving profiles. M. Petreczky, L. Bako and J. H. van Schuppen, *Realization theory of discrete-time linear switched systems*, [arXiv:1103.1343](https://arxiv.org/abs/1103.1343), v2 (2012). M. Visser, [Sakharov’s induced gravity: a modern perspective](https://arxiv.org/abs/gr-qc/0204062), Mod. Phys. Lett. A **17** (2002), 977–992. N. Ginoux, [The Dirac Spectrum](https://nicolas-ginoux.perso.math.cnrs.fr/spectrumDirac6309.pdf), Lecture Notes in Mathematics **1976**, Springer (2009). P. Nero, *The Q79 Construction in Modal Triplet Theory*, manuscript 8, Section 16, and the accompanying exact transport and repair-order checks (24 December 2026). P. Nero, *The Q79 Construction in Modal Triplet Theory*, manuscript 10, and *Does full retention select the marked return?*, ordered shift calculations, 24 December 2026. The research archive contains the heat and orientation checks separately from the charged source and neutral response. P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468> P. Nero, *Modal Triplet Theory: Foundations*, Zenodo, version 16 (2026). <https://doi.org/10.5281/zenodo.16949762> P. Nero, *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows: From Nonlinear Defects to Tangent Semigroups, with the Physical-Action Boundary*, Zenodo, version 26 (2026). <https://doi.org/10.5281/zenodo.25507211>

</div>
