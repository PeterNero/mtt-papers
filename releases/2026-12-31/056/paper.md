---
abstract: |
  If each passing particle leaves without being measured, what can the last visitor tell us about their shared geometry? We study the Full Q79 construction of Modal Triplet Theory from its spectral surface to finite particle interactions. We specify a family of visits with no spatial hopping and a single final test of departure from a uniform mode. The contact has zero spatial mean but nonzero variance. For generic small launches in this model the tables of probabilities across a cut have ranks 5832 for one quark colour and 4941 for a lepton doublet. The two active charge blocks suffice, and even a continuous nonlinear state needs one fewer real coordinate than the respective rank. In a class of ordered interactions with unknown constant family coefficients, preserving every such probability forces the two first links to carry the same history locally up to constant axes. A separate two-gap test gives limiting ratios $`-16/5`$ and $`-6/5`$. These conclusions require the indicated preparations, clocks and couplings. Charge conservation alone still admits alternatives. Identifying a coefficient is not predicting its value, and the finite experiment does not decide the global holomorphic question or establish a physical worldsheet or gravitational action.
current_version: "12"
date: 31 December 2026
generated_from_main_tex_sha256: de6287cbc07481375d8fe36e5931bb27708e38acb8b30252ae32acbd93377bfa
paper_id: full-q79
release_state: edition
title: "The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions"
author:
- Peter Nero
---

# Revision note: Manuscript 12

**Supersedes.** Manuscript 11.

**Reason.** A fresh reading can detect motion without specifying what an entire set of future readings determines.

**Resolution.** Use a single final spatial test, prove a rank and a local comparison theorem, and give two explicit short-visit ratios.

**Retained content.** The arithmetic member, signed multiplication, particle matrices and earlier physical alternatives are unchanged.

**Remaining boundary.** The selected experiment is a hypothesis, not a derivation of the physical apparatus, action or global analytic lift.

# What it means to use one construction

Consider two ways of computing a weak mixing angle. One can use the relative sizes of two geometric overlaps, or one can infer the ratio of two couplings from precision inputs. In the conventions of the present calculation the squared sines are $`0.2346643242`$ and $`0.2346644277`$, respectively. Their difference is about $`10^{-7}`$. This is an unusually close numerical comparison. It is not an identification of the two kinetic metrics. A common origin for the metrics would have to explain how they are measured on the same fields, and which of their normalizations are independent.

Throughout, *Full Q79* denotes the selected orientation F, $`q=79,\ m=1`$ member. No alternative support or refit enters the comparison. There are three levels of agreement:

1.  The same marked data can appear in several formulas. They must be carried between frames with their phases and orientations intact.

2.  A map between the spaces can preserve a specified operation, such as a trace or a group action. The operation must be named: preserving one need not preserve another.

3.  An evolving physical system must satisfy the equations in the discarded directions as well. If a smaller set of readings is to evolve autonomously, the upper dynamics must respect their equivalence classes.

The first two levels give useful exact calculations even where the third remains undecided. The following account draws on the companion papers for their proofs. The examples identify where a stronger conclusion would need new information.

# From the cyclic label to a spectral surface

## The arithmetic and its hypotheses

On the retained band $`K_{64}=\mathbb C[\mathbb Z/64]`$ take the primitive shift and operators polynomial in that shift. For the selected surviving kernel the primitive lag changes from 16 to 15. Exact commutation with the retained projector removes the off-diagonal blocks, so elimination of the complement adds no Schur correction in this calculation. The independently specified Mukai sector fixes the other congruence :
``` math
q=15\pmod{64},\qquad q=2\pmod7 .
```
Writing $`q=15+64k`$ gives $`k=1\bmod 7`$, hence $`q=79\bmod448`$. The arithmetic is exact on this branch. It does not derive the kernel, the second congruence or exact commutation from an arbitrary continuum operator.

## Two uses of the number three

Let $`S`$ be the marked K3 surface, $`H^2=2`$, and $`E^*`$ the dual elliptic curve. On $`J=S\times E^*`$ the spectral equation is a section of
``` math
{\cal O}_S(9H)\boxtimes{\cal O}_{E^*}(3[0]).
```
The two spaces of sections have dimensions 83 and 3, giving a 249-dimensional space and a projective parameter space of dimension 248. Denote the selected smooth zero surface by $`C`$. Its finite flat projection $`\pi:C\to S`$ has degree three. None of these dimensions comes from the auxiliary $`3H`$ linear system.

The theta values and their coefficients transform by $`U_g`$ and $`U_g^{-T}`$. Their contraction is unchanged, although the matrices on a single factor may have a nontrivial multiplier. This explains how the incidence equation descends. A different question concerns the analytic class of the relative Fourier–Mukai kernel restricted to $`C`$, denoted by $`\beta_C`$. The multiplier takes values in a finite group cohomology calculation; the latter obstruction lives in analytic sheaf cohomology. Cancelling the first does not construct local holomorphic lines with the required transition laws for the second .

## What the shared phase actually supplies

Off the branch curve, the three sheets carry the permutation representation. Removing the invariant line leaves a complex two-plane whose determinant is the sign. Its unitary action is a $`\mathrm{Spin}^c(3)`$ action under $`\mathrm{Spin}^c(3)\simeq U(2)`$; its adjoint is the oriented signed permutation action. In the shared $`\mathbb Z/64`$ convention the order-two element 32 has character $`-1`$ at either odd label 1 or 33, exactly the required determinant .

This statement concerns all loops of the branch complement. For comparison, a simple meridian is a transposition and its abelianized class is killed by 54. An abelian square root of the sign would send it to $`\pm i`$, whose 54th power is $`-1`$. In particular the strict lift would give just such a square root: its binary dihedral image abelianizes to a cyclic group of order four, with odd classes above transpositions. The order 54 here comes from the branch divisor on the K3 surface, not from the order 64 of the phase labels. The central phase in the combined lift is not a separate flat square root on that complement. The trace kernel of $`\pi_*{\cal O}_C`$ extends as a rank-two bundle because the normalized trace splits the unit even at a collision. A connection preserving the nontrivial meridian holonomy cannot extend flatly across a disk filling the meridian. These statements answer different extension questions.

On the sign real form of the rank-six carrier the two signed triples together do admit a strict lift to $`\mathrm{Spin}(6)`$: multiplying the two even Clifford lifts cancels their common sign ambiguity. This is not a lift of an individual triple. As detailed in *The Proto-Spinor*, averaging the permutation part preserves two mean directions, whereas averaging the signed action itself preserves none.

## The smallest common space that separates the sheets

A sheet is a point over the base, not an ordered index available to every observer. Can a single complex coordinate distinguish all three points continuously? Allow even a different affine coordinate frame in every chart, provided that on an overlap all three values undergo the *same* affine change.

<span style="color: ink">**Result for the framed member.**</span> One common complex affine coordinate cannot do this on the full unbranched base. Two coordinates suffice, and the existing shared plane has a canonical use for them. If a holomorphic reading into the trace plane tensored with an extension of the shared line embeds the whole finite scheme, including the collision fibers, it forces the positive extension $`\mathcal O(27H)`$. Centering then determines the reading up to one scalar. Requiring the prescribed multiplication as well as the unit fixes that scalar. These are three different requirements.

<span style="color: ink">**Why a line cannot suffice.**</span> Let $`D`$ be the integral branch curve of class $`54H`$, $`U=S-D`$, and let $`Y^\circ`$ be the cover ordering the three points over $`U`$. To see the global restriction we use the compact ordered surface
``` math
T=\{(a,b,c)\in(E^*)^3:a+b+c=0\},\qquad
 Y=S\times_{|3[0]|}T,\qquad s:Y\to S,\quad r:Y\to T .
```
Here $`T\simeq(E^*)^2`$, the map $`\nu:T\to |3[0]|`$ forgets order and $`S\to |3[0]|`$ is the base-point-free net of class $`9H`$. Thus $`s,r`$ have degrees six and 162.

We use the checked framed input : smooth incidence, the integral ramification curve, and an unramified net over each of the nine flex tangents, with 162 points in each fiber. At an ordinary double root fix the simple slot. Locally the remaining ordered quadratic is the original incidence near its double root. At a triple root use the unramified chart over $`T`$. Thus $`Y`$ is smooth before any curves are removed.

For clarity, the net pushforward of $`\mathcal O_S`$ splits as $`\mathcal O\oplus80\mathcal O(-1)\oplus
80\mathcal O(-2)\oplus\mathcal O(-3)`$. Indeed $`H^1(S,9jH)=0`$ for integral $`j`$, also by pushing the double plane to the plane. The splitting criterion for vector bundles on projective space applies, and the section counts $`1`$ at zero and $`81j^2+2`$ at $`j>0`$ give the multiplicities by multiplying the Hilbert series by $`(1-t)^3`$. Base change gives the corresponding splitting on $`T`$ with $`\nu^*\mathcal O(1)`$ ample. Its negative powers have no cohomology in degrees zero and one by duality and Kodaira vanishing. Hence $`Y`$ is connected and has irregularity two. Finite push-pull and Hodge decomposition give
``` math
H^1(Y,\mathbb Q)=r^*H^1(T,\mathbb Q)\simeq 2\,\mathrm{Std},
 \qquad
 \bigwedge\nolimits^2H^1(Y,\mathbb Q)\hookrightarrow H^2(Y,\mathbb Q)
```
by cup product. Here $`\mathrm{Std}`$ denotes the rational zero-sum plane for sheet permutations.

The pair diagonals on $`T`$ have equations $`a-b=0`$, $`2a+b=0`$, $`a+2b=0`$. They have square zero and pairwise intersection nine. Their pullbacks $`D_{ij}`$ are reduced and irreducible: the double point determines the remaining point, giving the ramification curve. Their intersection matrix has zero diagonal and off-diagonal entries $`162\cdot9`$; it is invertible. Remove the finitely many triple intersections first. Point supports on a smooth real four-manifold contribute nothing in degrees below four. The remaining curves have disjoint oriented normal disks. Thus the support sequence gives $`H^1(Y^\circ)=H^1(Y)`$ over the rationals, and the degree-two restriction kernel is the permutation module on the three pairs. It contains no sign character. Every nonzero permutation-stable subspace of $`H^1(Y^\circ)`$ contains a standard plane, whose exterior square is sign and whose cup therefore survives. No such subspace can have all its internal cup products zero.

Suppose now that three distinct affine values were available. On $`Y^\circ`$ subtract their mean and projectivize. The common affine changes disappear. This gives an equivariant map to a projective line missing the three pair equalities. Put these punctures at the cube roots of unity. The group is generated by rotation through $`2\pi/3`$ and inversion. Map the punctured sphere to the graph with three edges joining the same two vertices. For $`w=\exp(u+i\theta)`$ choose the edge by the open sector between consecutive puncture rays and use coordinate
``` math
u/(|u|+|\sin(3\theta/2)|).
```
On a ray this is an endpoint, so the construction glues. The origin and infinity give the two respective vertices. Rotation cycles the edges; inversion exchanges the vertices. There is no common fixed point.

To see the contradiction, take the connected covering graph corresponding to the *image* of the induced fundamental group map. The lifted map surjects on fundamental groups. Consequently the rational first cohomology of this graph injects into that of $`Y^\circ`$. Its image has zero cup products and is permutation-stable: these are precisely the characters annihilating the kernel, independent of base-point conjugation. The image is therefore zero. A connected graph with zero first cohomology is a tree, so the induced fundamental group map was trivial. Lift the map to the universal tree. Each permutation has a unique lift taking the image of one base point to the image of its translate. Uniqueness on the connected domain gives equivariance and the group law. A finite group acting on a tree fixes the center of the finite subtree spanned by an orbit, allowing an edge midpoint. This gives the impossible fixed point downstairs.

The argument still applies after removing finitely many more base points. It does not conflate an elliptic-valued point with a complex number. Logs of the elliptic points can change by different periods in different slots, not by a common affine rule.

## Which rank-two reading extends through collisions?

Let $`A=\pi_*\mathcal O_C`$, $`W=\ker(\operatorname{tr}:A\to\mathcal O_S)`$. Use trace divided by three to split the unit. Pushing the incidence ideal sequence to the K3 gives
``` math
0\longrightarrow W\longrightarrow\mathcal O(-9H)^3
 \xrightarrow{N}\mathcal O\longrightarrow0.
```
The three entries of $`N`$ are the independent net sections. In particular $`c_1(W)=-27H`$, $`c_2(W)=243H^2`$. A point of $`C`$ evaluates every trace-free function, giving
``` math
b:C\longrightarrow\operatorname{Tot}(W^\vee),\qquad
 b(x)(w)=w(x).
```
This is a closed immersion over $`S`$: the homomorphism $`\operatorname{Sym} W\to A`$ already surjects in degrees zero and one together. This is the familiar two-generator description of a finite flat triple cover . Unlike a list of reduced values it retains the infinitesimal information. In the sheet metric the Gram matrix at distinct points has entries $`\delta_{ij}-1/3`$. The rank-two wedge identification gives
``` math
W^\vee\simeq W\otimes(\det W)^{-1}=W(27H).
```
Over $`U`$ this is exactly the plane tensored with the shared sign line, not a new field.

A holomorphic reading into any rank-two vector bundle $`F`$ over $`S`$, after subtracting its trace divided by three, has the form $`L b`$ for a bundle map $`L:W^\vee\to F`$. This follows by pulling the linear functions of $`F`$ into $`A`$. If the reading separates all three points over $`U`$, $`L`$ must have rank two somewhere. Otherwise its rank would be one on $`U`$, and its image line would contradict the preceding argument. Thus $`\det L`$ is a nonzero section and
``` math
H\cdot c_1(F)\ge54.
```
Equality forces an isomorphism by ampleness. This is a lower bound, not an assumption that a physical action minimizes degree.

More is forced by a closed immersion $`h`$ over all of $`S`$. With $`p_i:Y\to C`$ the slot projections, the component ideal of $`hp_i-hp_j`$ is exactly $`\mathcal O_Y(-D_{ij})`$: pulling back the relative diagonal of the target gives the equalizer of $`p_i,p_j`$ as schemes. In the actual elliptic embedding this is the pair diagonal, even at a flex. Hence dividing by its local equation gives a nowhere-zero section of $`s^*F(-D_{ij})`$. Its top Chern class vanishes. Since $`s_*D_{ij}=D`$ and $`D_{ij}^2=0`$,
``` math
6\int_S c_2(F)=54H\cdot c_1(F),\qquad \int_S c_2(F)\ge486.
```

The line on $`U`$ is prescribed. Every extension to $`S`$ has class $`(27+54k)H`$ for integral $`k`$: the kernel in degree two is generated by the integral branch divisor and $`H^1(S,\mathcal O_S)=0`$. For the fixed trace plane with such a line, write $`F=W^\vee(nH)`$, $`n=54k`$. Then
``` math
0=12(243+27n+n^2)-108(27+2n)
   =12n(n+9)=5832k(6k+1).
```
Thus $`k=0`$. Mere separation on the complement would not suffice: multiplying $`b`$ by a positive power of the discriminant preserves separation there but destroys the branch information.

<span style="color: ink">**Why the scalar is the last freedom.**</span> Every endomorphism of $`W`$ extends to a constant matrix on $`\mathcal O(-9H)^3`$, by the sequence above and $`H^0(-9H)=H^1(-9H)=0`$. It induces a scalar on the quotient. Independence of the net sections then makes the matrix itself scalar. Dualizing shows that a centered embedding in the fixed plane is $`a b`$, $`a\ne0`$. If comparison on affine functions must also preserve the original unit and sheet multiplication, project the square of $`(1,-1,0)`$ to the zero-sum plane. The result is nonzero and forces $`a^2=a`$, hence $`a=1`$. Generating the algebra or preserving a norm alone does not impose this last requirement.

<span style="color: ink">**What the second moment loses.**</span> For a local cubic $`v^3+p v+q=0`$, use the trace-free frame $`v,v^2+2p/3`$, with $`q`$ here a local coefficient. The bilinear moment $`\sum_i b_i\otimes b_i`$, counting lengths, is the trace form
``` math
\begin{pmatrix}-2p&-3q\\-3q&2p^2/3\end{pmatrix}.
```
It has ranks two, one and zero at distinct, double and triple roots. At a triple root the algebra still knows $`v^2\ne0`$. The second moment is not a smooth positive metric across the branch. The result selects a way to retain the finite algebra under declared requirements. It does not construct an interacting detector or the twisted line on $`C`$ needed next.

# The integral question on the selected surface

The signed construction fixes a boundary and chooses a filling. Changing the filling by a closed integral correction changes its periods, not its boundary. After the ambient normalization, let $`z`$ be the vector of primitive periods of the reference filling and $`p:V\to\mathbb C^{248}`$ the period map on the unshifted integral corrections. Absorb the orientation sign into the definition of the correction. The marked description in asks for membership
``` math
z\in\bigcup_{\alpha\in{\cal A}}\bigl(t_\alpha+p(V)\bigr),
 \qquad |{\cal A}|\leq9,\qquad 3t_\alpha\in p(V).
```
Here the labels encode the allowed degree and ambient corrections; the capped push to $`S`$ must be algebraic for the *same* filling. Changing a representative of a translate by a period does not change the test.

This presentation explains both the opportunity and the difficulty. If $`3z\notin p(V)`$, all labels fail. If $`3z=p(v_0)`$, choose $`u_\alpha`$ with $`p(u_\alpha)=3t_\alpha`$. For each allowed label the remaining question is
``` math
v_0-u_\alpha\in 3V+\ker p .
```
Indeed applying $`p`$ and dividing in the complex vector space gives the stated translate, and conversely subtraction gives a kernel element. No division in the integral lattice is assumed. The finite congruence becomes useful only after obtaining an exact witness and an integral description of the kernel.

The local calculation attaches 392 of 392 source units and advances the connector $`0\le u\le 2^{-18}`$ for both inherited representatives. The component radii are at most $`4.95\,10^{-6}`$ for the 164-coordinate state increment and $`5.1\,10^{-8}`$ for the 248 local integrals. These control a specified interval, not a whole handle. Neither an exact finite return nor a small residual bounds the size of all integral corrections. The signed membrane and global existence formalizations in check implications given their realization hypotheses. They do not evaluate $`z`$.

There is additional information beyond the connector: the marked 164-coordinate topological return closes and the same filling admits a zero capped K3 period in the return calculation . A state and an accumulated reading have different return laws. For example, on a unit circle the state $`e^{it}`$ returns after $`2\pi`$, whereas $`\int_0^{2\pi}|e^{it}|^2dt=2\pi`$. Here the outstanding quantity is the primitive reading around the marked edges, modulo the integral corrections above.

## Uniqueness is different from numerical isolation

In the marked orthogonal presentation, the corrected middle calculation at 101 gives a geometric Picard number of six for the selected spectral surface . The three graph classes attain the remaining bound after the three ambient classes. On the rational orthogonal complement the primitive period map therefore has zero rational kernel: a nonzero rational class annihilating the holomorphic forms also annihilates their conjugates. It would be of type $`(1,1)`$, and a multiple would supply an additional integral divisor class by the Lefschetz theorem.

The marked index calculation gives two independent order-three labels after this projection. The nine translates remain distinct, so a successful match is unique in the marked quotient. In contrast the period subgroup has rank 1506 in real dimension 496. A discrete subgroup of a finite dimensional real vector space has rank at most the dimension. Thus there is no uniform positive distance between different candidate readings. This explains why adding precision to a bounded search cannot by itself turn uniqueness into a global existence decision. Nondiscreteness alone does not imply density.

## The unit and its multiples

The period criterion admits an arithmetic obstruction which does not require finding the nearest lattice point. The distinction between one line and a multiple is essential. Denote by $`\beta`$ the class of the primitive signed boundary in the full integral period quotient, with the ambient condition imposed. On the marked member, the result of the flux analysis is
``` math
k\ne0,\quad k\beta=0\quad\Longrightarrow\quad 4\mid k
  \qquad\text{under the marked comparison hypotheses.}
```
In particular these hypotheses exclude the requested *single* twisted line. A fourfold match would not supply one. Neither the existence of such a match nor the finiteness of the order follows.

Here is what enters the implication. Use the line-minus-conic boundary, not its double; use the identified ordered algebraic member with its saturated divisor marking, rank-six comparison and supported graph calculation. The regular marked-field calculation uses 2016 solutions. One also needs the period orbit bound of for the smooth open and its compatibility conditions. Under that input a rational zero reading persists on the connected dyadic orbit. Modulo divisor classes, the compact kernel has no rational vector with all holomorphic readings zero. Thus a putative match supplies an equivariant section over the boundary space, not merely a good approximation to a complex period. The graph parity and the discriminant-square tests exclude denominators with 2-part one or two. In the primitive-only test, restoring the ambient component costs a factor of three and hence does not remove this obstruction.

The two primes play distinct roles. This uses a good reduction at 101 and a Galois action with $`2`$-adic coefficients, not a transfer of a nonsplitting matrix from one coefficient prime to another. These arguments depend on the indicated preprint and geometric comparisons; the finite computations alone do not decide the analytic class. The separate odd-divisor calculation has rank 1032 on a coordinatewise double cover. Under the additional cover hypotheses it excludes three special degree-four constructions, leaving two complex-multiplication cases untested by that calculation. These five constructions do not exhaust the possible ways in which a multiple could vanish. In particular a local sheet lift, reconstruction of a winding, and a trivialization of the resulting analytic class remain different statements.

# A sign that the base cannot supply

Use $`X=P_\delta\times S^1`$ and $`Y=P_{3\delta}\times S^1`$ over $`S`$, with $`\delta\cdot H=0`$. To compare actual gauge data one needs a common carrier. Write $`p_Z:Z\to S`$ for either projection. Normalize $`u_Z`$ by $`(p_Z)_!u_Z=H`$ using the complex orientation. For a smooth test curve $`D\in|\ell H|`$, integration over $`A_Z=p_Z^{-1}(D)`$ distinguishes three readings:
``` math
\int_{A_Z}p_Z^*[\mathrm{pt}]=0,\qquad
 \int_{A_Z}u_Z=2\ell,\qquad
 \int_{A_X}f^*u_Y=6\ell
```
when $`f:X\to Y`$ is the positive fibre-degree-three circle map. The auxiliary degree $`\ell`$ is unrelated to the fixed model label $`m`$. A shared circle thus gives a comparison, but not an identity of normalized four-classes.

For a rank $`r`$ projective sector with honest holomorphic endomorphism bundle put $`I(W)=c_2(\operatorname{End} W)/(2r)`$. The visible target, with the full unshifted spectrum and trivial determinant, has reading $`18\ell`$. On a common carrier suppose the hidden endomorphisms admit a flat twist acyclic on a generic fibre of the compact test surface. As explained in , the second Chern number is then a torsion length, hence nonnegative. The tangent Pontryagin number on that surface is zero. Consequently a source-free identity with positive gauge weights $`a,b`$ would require
``` math
0=a\,18\ell + b\int_{A_Z} I(W),
```
which is impossible under these hypotheses. This is a test of a particular identification after transport, not a contradiction to existence of a separate projective Hermitian–Yang–Mills connection on $`Y`$.

In the graded description on $`X`$ the formal difference $`B_{18}-A_9`$ has virtual rank nine and mixed second Chern character $`9u_X`$. Reading it by $`-\operatorname{ch}_2`$ gives the opposite period. There is only one contribution: a relative representative of the same difference relocates it onto the defect support without creating another copy. This accounts for a formal zero. A physical use would have to exhibit the measure or chirality that couples to this difference, its transformation on overlaps, and the differential anomaly identity on the common space. Virtual rank cannot replace those data. The algebra of signs and the geometric hypotheses of the surface argument are separate in .

## Can two connections move together without changing the states?

A distinction between energy and transport becomes visible on $`X`$. Two connections can move along a family of zeros of a reduced energy while the space of degree-zero morphisms between the shifted blocks loses dimension. We test a specified split representative locally. It uses no observed mass or fitted coupling.

<span style="color: ink">**The comparison.**</span> Write $`L=p_X^*\mathcal O_S(\delta)`$, with $`\delta^2=-4`$ and $`\delta H=0`$. Suppress pullback on base bundles. Let $`R`$ be the three-dimensional clock representation of the finite Heisenberg extension $`\Gamma`$. Take the polystable representative
``` math
B=4R\oplus (R\otimes V),\qquad
 A=A_1\oplus A_2=(E\otimes L)\oplus (R\otimes L^{-2}),
 \qquad B\oplus A[1].
```
Here $`V=V_{13}`$ is the determinant-trivial rank-two Serre bundle on the K3 with second Chern number 13. The rank-six bundle $`E`$ has trivial determinant. The four copies of $`R`$ are the constant summand. We import the split construction and its reference cohomology . Its signed class agrees with the graded class above. That equality alone gives no isomorphism of their derived endomorphisms.

The differential between the two displayed blocks is zero. Degree zero of the derived endomorphisms contains the diagonal endomorphisms and a square-zero ideal $`N=\operatorname{Ext}^1_\Gamma(B,A)`$. The opposite block would require negative Ext. We count complex dimensions before determinant constraints. The diagonal contributes $`16+1+1+1=19`$ at the reference. The off-diagonal dimensions, with the column $`R`$ counted once, are
``` math
\begin{array}{c|rr|rr}
 &\multicolumn{2}{c|}{\text{equal shifts}}&
 \multicolumn{2}{c}{\text{unequal shifts}}\\
 & R&R\otimes V&R&R\otimes V\\ \hline
 A_1 & 3&31&3&3\\
 A_2 & 6&25&0&0
\end{array}
```
Each entry compares the shifts of its own source and target. The two left columns are the reference input. The right columns follow below. The number $`4(3+6)+31+25=92`$ counts extension directions. The rank 92 of the finite Yukawa profile in Section 5 has a different definition. No identification is assumed.

<span style="color: ink">**Which shifts are being tested?**</span> Use a small additive chart of topologically trivial holomorphic lines, with the equivariant structure continued from the identity. The restriction to a fibre gives a local complex coordinate. Indeed $`H^1(S,\mathcal O_S)=0`$, the translations act trivially on fibre cohomology, and the closed real form of the extra circle has a $`(0,1)`$ part nonzero in fibre cohomology. The edge map in the Leray sequence then identifies $`H^1(X,\mathcal O_X)`$ with that one complex direction. Shrink the chart so that all nonzero relative shifts used below are nontrivial on every fibre. The equalities in the table are local. A remote return by a period would need its own test.

<span style="color: ink">**Why three directions survive.**</span> Let $`D`$ denote the chosen nodal plane section and $`\nu:C_D\to D`$ its elliptic normalization. Put $`P=\pi_S^*\Omega_{\mathbb P^2}^1(1)`$, where $`\pi_S`$ is the K3 double-plane map. The two exact sequences used in the split comparison are
``` math
0\longrightarrow D_w\longrightarrow\mathcal O_{p_X^{-1}D}\otimes R
   \longrightarrow\mathcal T\longrightarrow0,\qquad
 0\longrightarrow P\otimes R\longrightarrow E
   \longrightarrow D_w\longrightarrow0 .
```
The orbit sheaf $`\mathcal T`$ has a copy of the structure sheaf on each of nine translates of a marked section over $`C_D`$. The construction uses $`\nu^*\mathcal O_S(\delta)\simeq\mathcal O_{C_D}`$. In this trivialization each section is a constant flex . Its extra-circle coordinate has a real lift, so the extra-circle form restricts to an exact form. Consequently all the small line shifts above restrict holomorphically trivially there. This fact is specific to the marked sections.

Tensor the two sequences with $`R^\vee\otimes F_0\otimes L`$ and the relative shift, where $`F_0=\mathcal O`$ or $`V^\vee`$, and take invariants. A nontrivial degree-zero line on an elliptic curve has zero cohomology in both degrees. Thus the shifted pullbacks have zero direct images in all degrees by cohomology and base change . For the term over $`D`$ the same follows by the divisor restriction sequence on $`X`$. The first cohomology of the shifted $`E`$ term is therefore the space of sections on the orbit. Taking invariants is exact for the finite group in characteristic zero. The nine components form one free translation orbit and the central weights cancel. Specifying one seed gives $`3h^0(C_D,\nu^*F_0)`$ coordinates. Both section numbers are one, the second using the particular fifteen-point Serre relation in . The $`A_2`$ term is a shifted pullback throughout, which proves the bottom row.

<span style="color: ink">**Counting the losses.**</span> First move all four constant slots by $`x`$ and the rank-six odd summand by $`y`$. With the two determinants fixed, the remaining shifts are $`-2x`$ on $`R\otimes V`$ and $`-2y`$ on $`A_2`$. The table gives
``` math
\dim N(x,y)=15+24\,{\bf1}_{x=-2y}
              +28\,{\bf1}_{y=-2x}+25\,{\bf1}_{x=y}.
```
Any two of the three equalities imply $`x=y=0`$. The reference gives 92, the three punctured lines give 39, 43 and 40 respectively, and the complement gives 15. Thus 44 independent transported directions in this ideal suffice to exclude a displacement. This threshold is sharp.

Allow now four separate shifts $`x_i`$, and write $`b,c,d`$ for the shifts on $`R\otimes V,A_1,A_2`$. The determinant equations are $`3\sum_i x_i+6b=0`$ and $`6c+3d=0`$. The count becomes
``` math
15+6\,\#\{i:x_i=d\}+28\,{\bf1}_{c=b}+25\,{\bf1}_{d=b}.
```
A count above 80 requires both indicators and at least three equal slots. Then $`b=c=d=0`$ and the even determinant fixes the last slot. The example $`(r,-r,0,0)`$, $`b=c=d=0`$, gives 80 for small nonzero $`r`$. The diagonal dimensions cannot increase locally by upper semicontinuity. In particular transporting the entire degree-zero space injectively forces all these shifts to vanish, even without labelling the images of the individual summands.

<span style="color: ink">**A smaller test with labels.**</span> If the block identifications are kept, one nonzero class in each bottom entry already requires $`x=-2y`$ and $`-2x=-2y`$. For a first-order version, write the four-slot deformation as a complex matrix $`X_0`$ times the generator of $`H^1(X,\mathcal O_X)`$. Use scalar coefficients $`b,c,d`$ on the other three blocks. For the bottom entries the degree-one classes come from the base. Their cup with the generator identifies these groups with degree two by the two rows of Leray. Here the base groups in degrees zero and two vanish as in the reference calculation. The equation for lifting a class $`v`$ to first order is $`\bar\partial v_1+\dot{\bar\partial}v=0`$. After projection to cohomology the two obstructions are
``` math
dM-MX_0,\qquad (d-b)w,\qquad
 M\in\operatorname{Mat}_{6\times4}(\mathbb C),\quad w\in\mathbb C^{25}.
```
Take $`M`$ of column rank four and $`w\ne0`$. Vanishing forces $`X_0=dI`$ and $`b=d`$, and the two determinant equations force $`X_0=b=c=d=0`$. This checks the displayed infinitesimal family. Arbitrary deformations require their own projected obstruction maps.

<span style="color: ink">**When is retention required?**</span> A transfer preserving a separating pairing with the dual classes must be injective on the tested subspace. This follows by testing any element of its kernel against every dual element. On the compact threefold the invariant volume form gives the Serre pairing with $`\operatorname{Ext}^2_\Gamma(A,B)`$ in complementary degree. The degree-zero matrix supertrace alone is blind to $`N`$, since a product with an off-diagonal entry still has zero diagonal there. A physical prescription retaining only this latter trace supplies no such injectivity condition.

<span style="color: ink">**Pairing the fields before taking cohomology.**</span> There is a stronger check than the degree-zero trace. Take $`\xi`$ to be the invariant $`(0,1)`$ generator from the extra circle and normalize the coordinate so a relative shift $`u`$ adds $`u\,\xi\wedge`$ to the Dolbeault differential. For each bottom entry choose closed representatives of the base degree-one classes. Their pullbacks and their products with $`\xi`$ form a two-term subcomplex. At $`u=0`$ it computes the full cohomology of this entry by the Leray argument above. At small $`u\ne0`$ both the subcomplex and the full entry have zero cohomology. Thus it computes the entry on every fibre of this family.

The two bottom entries together give the following differential in degrees zero and one after the shift by $`[1]`$.
``` math
D_{x,y}=\operatorname{diag}\bigl((-2y-x)I_{24},(2x-2y)I_{25}\bigr).
```
Choose dual representatives for the reverse entries using base Serre duality and normalize the fibre integral of $`\xi`$ against the relative volume form. This gives perfect pairings of terms in degrees adding to three. In dual bases the reverse differential in degrees two and three is $`-D_{x,y}^{\,t}`$, by integration by parts. The pairing identity holds for every shift. A comparison between two parameter values would also have to carry closed representatives to closed representatives to induce a map on cohomology. It must also carry boundaries to boundaries. The following calculation shows what can go wrong.

## A zero of the energy can lose 77 directions

Here is a conditional comparison on the same split bundles. Assume a smooth instanton and torsion match in the compact constant-profile reduction of , including its signed differential Bianchi identity. Write $`P_i`$ for the weighted pairing of $`I_i=-\mathrm{ch}_2(i)`$ with the Hermitian form in matched trace units. The corresponding positive curvature energy is $`E_i=P_i+\Delta_i`$, where the instanton loss $`\Delta_i`$ vanishes at the match. The bulk completion contains $`P_A-P_B`$ once. Adding ordinary block energies and allowing linear characteristic couplings gives
``` math
(P_A-P_B)+(E_A+E_B-m_A P_A-m_B P_B)
 =\Delta_A+\Delta_B+(2-m_A)P_A-m_B P_B .
```
This test excludes the two blocks from the other gauge terms. On the inverse fibre-area variation at fixed gravitational volume, $`P_A`$ has positive slope from the mixed class and $`P_B`$ is constant. The matched squares have zero first derivative, so stationarity forces $`m_A=2`$. Under variation of the common tree dilaton factor the Einstein potential scales inversely. Stationarity then requires zero energy, hence $`m_B=0`$ since $`P_B>0`$. This selects coefficients within the stated ansatz. The original action still has to supply such a coupling.

At fixed geometry let $`d\eta=F_\delta`$ be the primitive curvature of the circle connection. Use real unit-period conventions for central connection shifts along $`\eta`$. Multiply the odd twists $`(1,-2)`$ by $`z`$ and give the even summands coefficients $`(t,-2t)`$. The two half traces of squared coefficients are $`9z^2`$ and $`18t^2`$ by their ranks. The untwisted factors have traceless curvature. Thus the change of signed source is proportional to $`(z^2-1-2t^2)F_\delta^2`$, and the corresponding cylinder transgression has the same factor multiplying $`\eta\wedge F_\delta`$. Primitivity keeps both instanton losses zero. On
``` math
z=\sqrt{1+2t^2}
```
the reduced energy and flux therefore stay matched. These are unitary connection variations that allow the holomorphic structures to change.

The two shifts have coordinates $`x=t,\ y=z-1`$ along the same nonzero real direction of the local character chart. For small $`0<|t|<1/2`$, $`0<y\le t^2`$, hence $`2|y|<|t|`$. All three indicators vanish. The diagonal keeps dimension 19 because the matrix units and scalar projectors persist under uniform twists. The full degree-zero dimension falls from 111 to 34.

In fact all 49 lower directions have become exact pairs. In the real coordinate used here, put $`s=2t/(z+1)`$, so $`y=ts`$. Then
``` math
\det D_{t,z-1}=t^{49}(-1-2s)^{24}(2-2s)^{25}.
```
The remaining factor tends to $`2^{25}`$. The order 49 concerns the finite differential in these bases. A change of basis regular and invertible at zero preserves the order. The other 28 lost directions come from the upper entry of dimension 31.

The zero family above concerns the reduced energy before the paired maps of . Fixing their coefficient $`P L^3`$ leaves shifts $`\pm3y`$. With zero moment coupling, positive Dolbeault and composition penalties and a nonzero composition target, the local infimum at fixed small $`t`$ lies between positive multiples of $`t^4`$, even after the area, odd multiplier and both maps relax. This is an order estimate, not a quadratic mass. Transporting $`L^3`$ with the odd connection cancels both shifts and preserves the zero family if that transport has no additional cost.

If allowed, a separate flat even shift on the extra circle has $`x\ne0,\ y=0`$ locally. It changes neither curvature nor either arrow prescription, yet again leaves only $`19+15=34`$ directions. These counts concern the split object with zero differential, not a complex using the arrows as differential. Preserving its full graded cohomology would exclude both motions; energy alone need not do so.

# Finite particle geometry

## What the dimension 96 labels

The finite particle calculation and the response calculation use some of the same labels. In particular the family shift occurs both in the neutral response and in the embedding. That link makes it important to distinguish the following spaces .

<div class="center">

| Operator or compression               | Dimension | Rank | Nullity |
|:--------------------------------------|----------:|-----:|--------:|
| Finite Yukawa profile (A49)           |        96 |   92 |       4 |
| Weyl response (02C), both chiralities |       864 |  768 |      96 |
| Response compressed to the centre     |        96 |   96 |       0 |

</div>

The two nonzero neutral columns give one left and one right null direction, each with a conjugate partner. The three charged matrices are nonsingular. The historical numerical rank 94 arose from an absolute floating cutoff. A primed determinant must use the exact kernel. The centre in the last row cannot be the nullspace in the second row: the compression is invertible.

Here is a sensitive convention check. Put $`Z|j\rangle=\omega^j|j\rangle`$, $`\omega=e^{2\pi i/3}`$ and $`X_\pm|j\rangle=|j\pm1\rangle`$ with indices modulo three. The response polynomials use $`X_-`$. In a forward basis the coefficients of $`Z^a X^1`$ and $`Z^a X^2`$ must therefore be exchanged for each $`a`$. Merely substituting $`X_+`$ changes a phase Gram characteristic coefficient from $`105/4`$ to $`203/8`$ while leaving the two route traces unchanged. On the response nullspace the marked difference of the two band projectors has eigenvalues $`-1/4`$ and $`2/3`$, each 48 times. Its trace is $`48(-1/4+2/3)=20`$. This distinguishes a geometry comparison from a count of physical species.

## A minimal orbit and a larger fluctuation space

Remove the fixed family matrices and write $`U,D,N\in\mathbb C^2`$ for the up, shared down and charged-lepton, and neutral columns. Define $`Th=(-\bar h_2,\bar h_1)^t`$. The common weak orbit of $`(e_1,e_2,e_1)`$ consists of $`(h,Th,h)`$ for unit $`h`$. Its smallest real invariant linear span is
``` math
{\cal L}=\{(h,Th,h):h\in\mathbb C^2\}.
```
It has dimension four over $`\mathbb R`$. Real one-forms alone permit $`(U,TU,N)`$ of real dimension eight. Including the independent imaginary generators before Hermitian completion produces all twelve real directions . These are dimensions of different constructions. The orbit argument derives the image of the selected A51 map without stipulating the dimension of that image. It does not force the full algebra of fluctuations to preserve it.

A useful check is the profile $`(zv,zTv,zv)`$ at $`v\ne0`$. It lies in $`{\cal L}`$ precisely when $`z`$ is real since $`T(zv)=\bar z Tv`$. At a simple zero of $`\operatorname{Im} z`$ the point belongs to the graph but its velocity does not. This explains why an aligned event in a driven calculation is not an invariant reduction.

# Two tests of physical reduction

## Stationarity and forces

For each sector $`s=u,d,e,\nu`$ write $`G_s=Y_sY_s^\dagger`$ using its supplied Yukawa matrix and let $`m_s=3,3,1,1`$, respectively. Sum $`m_s\operatorname{tr}G_s`$ and $`m_s\operatorname{tr}G_s^2`$ within each column $`i`$ to obtain $`a_i,b_i`$. Put $`x_i=\|Z_i\|^2`$ for $`Z_i=U,D,N`$ and $`Q=\sum_i a_i x_i`$. The quartic trace is
``` math
\sum_i b_i x_i^2+2c_q|U^\dagger D|^2+2c_\ell|N^\dagger D|^2,
 \quad c_q=3\operatorname{tr}(G_uG_d),\quad c_\ell=\operatorname{tr}(G_\nu G_e).
```
On the selected graph both overlaps vanish. For a potential $`F(Q)`$ plus $`\lambda>0`$ times this quartic, transfer the common positive length $`x`$ to $`(x-t/a_U,x+t/a_D,x)`$ at fixed column directions. The derivative is
``` math
2\lambda x(b_D/a_D-b_U/a_U)<0,
 \qquad b_U/a_U\simeq1.05144,\quad b_D/a_D\simeq0.00060502 .
```
This test uses no fit of $`F`$ . It excludes stationarity in the enlarged domain even when the restricted variation is zero. A compensating interaction must supply the opposite derivative along the attained family. A differentiable penalty already minimized there has zero derivative.

For a different, paired-link potential, the three-pulse test of has normal readings $`S_i(g)=b(g_i+\bar g)`$ for $`g\in\mathbb R^3`$, $`\bar g=\sum_i g_i/3`$, $`b>0`$. Their matrix has eigenvalues $`b,b,2b`$. A positive residual square at a common zero preserving all three pulse Hessians must have an injective normal derivative if it alone cancels these readings. The result tests a possible completion; it does not identify this potential with the Yukawa trace or establish that a physical force is present.

## Does a reading predict its successor?

The other test keeps the upper states distinct even when their readings agree. On a matched family with radius $`r`$ and angle $`\theta`$, put $`C_\theta=\cos\theta`$, $`D_r=r(3-2r)`$. The four link readings are independent of $`\theta`$. The difference in radial velocities between angle $`\theta`$ and zero at equal $`r`$ in the positive stabilization model is
``` math
-\frac{2D_r}{3}(1-C_\theta)
 \left[4(1+C_\theta)+\frac{3-4r}{\sqrt{D_r}}\right].
```
At $`r=1,\ C_\theta=4/5`$ this equals $`-62/75`$. No autonomous evolution of those readings can describe both states on the whole matched domain. A prepared invariant section can still work. In this example keeping $`C_\theta`$ restores the missing information. The argument does not force motion away from a prepared sector. Nor does it turn missing information into a cosmological energy density. A gravitational interpretation would need a stress tensor and a common variation specifying the work exchanged between the retained fields and the omitted geometry.

# Numerical consequences and external inputs

## Which calculations share inputs?

The calculation record groups the original tests into ten replays. A replay reproduces a specified calculation or checks its certificate. It need not infer its input parameters from the cyclic label. The distinction matters most for the masses.

<div class="center">

|  | Test | Result and scope |
|---:|:---|:---|
| 1 | Precision transport | Seven matching and three conversion checks; 120 derivative comparisons and 36 covariance entries. The schemes and scales are part of the input. |
| 2 | Projected field | The rank-two field reproduces 42 grid statistics. The Wiener contraction at radius $`0.009`$ is a separate local bound. |
| 3 | Gauge indices | With the stated hypercharge normalization and one-loop weights, $`b=(41/10,-19/6,-7)`$. |
| 4 | Running | In units of $`10^{14}`$ GeV the archive uses $`1.71709699661`$; refining the relative dispersion minimum gives $`1.71709697624`$. The couplings remain unequal . |
| 5 | Overlaps | Two computations of the precision weak angle agree. The comparison with the geometric metric is reported in Section 1. |
| 6 | Neutral response | Three contractions of the shifted band give $`27/(8\pi^2)`$; a candidate amplitude is not a measured splitting. |
| 7 | Family response | The marked quartet is $`-1/8-i\sqrt3/24`$, a finite invariant, not an identification with a measured quark mixing matrix. |
| 8 | Strain | The eight masks give ranks $`3,4,5,6`$ with counts $`1,3,3,1`$. Imposing shared return restricts the covariance. |
| 9 | Weyl transfer | The checks reproduce 881 nonzero pairs, 17 204 triples and 693 208 quadruples with the finite homotopy identities. |
| 10 | Mirror systems | 29 exclusions in each of two spaces reproduce 58 of the 70 strata. Twelve strata and the parent charts are not excluded by this count. |

</div>

Two comparisons illustrate the importance of keeping observables fixed. The family and Higgs heat calculations share two nonzero Fourier bands and a log pseudodeterminant. Moving two zero modes to one adds $`2\log 1=0`$ to the latter, but changes the full heat trace by $`2(e^{-t}-1)`$. Likewise $`448^2`$ compares two candidate *squared* neutral amplitudes in dimensions ten and eleven at equal normalization. It is not a ratio to the measured profile.

## A test for a common repair time

The heat traces above compare different fields. A separate question is whether the selected gauge density can distinguish one internal repair time from a distribution of times. In the finite model of , write $`C=4.66721431336`$ for the additional color cost, $`L=3.02583466676`$ for the lepton doublet cost (both rounded) and $`E_c=C+L`$. The selected tower has least cost $`15`$. With the ground attenuation fixed at $`1/448`$, a single time gives
``` math
\tau=\frac{\log448}{15},\qquad \tau E_c\simeq3.13096489003.
```
Let $`K_i`$ be the three kinetic coefficients in the order of GUT-normalized hypercharge, weak and color. The finite trace contraction gives two combinations independent of their common scale:
``` math
A=1+\frac{5K_1-3K_2}{K_3},\qquad R=3(K_2/K_3-1).
```
With the same sector weights and no extra relative thresholds, a common probability law for the internal time $`t`$ gives $`A^{-1}=\mathbb E[e^{-E_ct}]`$ and $`R/A=\mathbb E[e^{-Lt}]`$. Strict concavity of $`z^{L/E_c}`$ gives
``` math
\log R-\frac{C}{E_c}\log A\le0,
```
with equality exactly for a single time. This is a conditional test of the density. A composition law alone does not require equality, and both combinations discard the overall action amplitude.

The calibrated central values give about $`+1.52\times10^{-6}`$ on the left, compared with a propagated uncertainty of $`0.00606`$ at fixed costs. The data do not resolve this small difference. The profile was known when the sector formula was developed. Its agreement with the reconstructed ratios is a consistency check, not a new independent measurement. The common coefficient still uses a weak-coupling input, distinct from the electroweak primitive.

## Forward and inverse mass calculations

The rank-two projected field supplies both angular and radial factors. With the shared electroweak input retained, the direct quartic is $`0.12604`$. The interval check bounds its deviation from this value by $`10^{-12}`$ for the nearby exact solution on the fixed $`24^4`$ grid, other symbols held fixed. This is neither a continuum error bar nor the uncertainty in a pole mass.

<div class="center">

| Inputs held fixed                   | Higgs mass (GeV) | $`W`$ mass (GeV) |
|:------------------------------------|:-----------------|:-----------------|
| 15 precision inputs including Higgs | supplied         | 80.35064         |
| Other 14 inputs and fixed quartic   | 125.07806        | 80.35070         |

</div>

Both rows use the same matching scale and the same running and conversion conventions . The inverse calculation uses the recorded PDG convention. Neither pole mass in the second row is a target in that solve. The Higgs result lies $`0.12147`$ GeV below the project reference. The shared electroweak formula has a prior search history, so this is a conditional inverse result, not a blind prediction. All nine charged masses are inputs to the transport test. The neutral sum $`0.05878431`$ eV uses two measured splittings, normal ordering, Dirac neutrinos and a zero lightest mass.

The adopted effective particle coordinates are a different count. One gauge anchor, nine charged magnitudes, one quark phase, the electroweak scale and one shared electroweak primitive give thirteen. Three neutral angles, a Dirac phase and two coordinates representing the splittings give six more. This makes nineteen excluding strong theta. It is not nineteen plus the fifteen precision inputs, nor a parameter count for gravity or for the choice of branch.

# Worldsheet checks that survive a change of description

## Counting a current once

The local aggregate monad has rank $`17-5=12`$. Four neutral complex left-moving fermions with zero $`E,J`$ couplings complete sixteen directions, giving internal central charges $`(22,9)`$ in the stated count. The nonabelian traceless directions contribute two and eight; two trace directions and the four spectators supply the remaining six. Bosonization must replace the corresponding determinants. The base number $`9+11=20`$ is not another signed mixed term .

In the protected *reference* trace one instead considers two circles and one independent $`E_8`$ current. A raw momentum sum of signature $`(10,2)`$ has weights $`(5,1)`$. A chiral oscillator contributes one inverse Dedekind eta. In the rank-twelve expression of , comparing with , the leading $`z^{10}`$ coefficient for a left denominator power $`d`$ has weight $`15-d/2`$ and translation phase exponent $`22-d`$ in twenty-fourths. Thus $`d=10`$ gives ten and twelve, whereas 18 would give six and four. At zero Wilson vector the independent current factors out as $`E_4/\eta^8`$. The insertion along the active circle is $`P^2`$, $`P=n_a+w_a`$, not the full shifted norm. Its inhomogeneous inversion term cancels the one from $`E_2`$. The corrected reference has index six. The direct aggregate uses the two-circle sum and already includes the four determinants; it has index eight. No extra $`E_8`$ was introduced.

## Two discriminating checks

For the polynomial aggregate model with zero $`E`$, a surjective monad map and the other fields inert under extra diagonal flavours, join sources and targets when their map entry is nonzero. Let $`b_g,c_g`$ be the respective counts per connected component. The allowed phase $`x_g`$ and spectator charges $`s_a`$ give
``` math
k_{FF}=-\sum_g(b_g-c_g)x_g^2-\sum_a s_a^2 .
```
Surjectivity requires $`b_g\ge c_g`$. A nonempty square block would be an isomorphism of sums of lines, excluded by the source and target degrees of this table. With $`k_{RF}=0`$, the trial function $`9+3k_{FF}`$ has a unique maximum at zero mixing on the allowed phase space. This constrains a trial R-symmetry. It does not show that the physical interaction exists or flows to the assumed infrared theory.

For sewing, retain independent markings of the two discriminant factors in the $`E_6,A_2`$ glue. Suppose only the three already paired kernels $`(a,a)`$ are present, with mark-independent scalar coefficients $`f_a`$. The off-diagonal entries under inversion are proportional to $`\sum_{a=0}^2 f_a(-1/\tau)\omega^{a(d-c)}`$ for $`c\ne d`$. Both nonconstant Fourier components must vanish. Hence the coefficients agree; arbitrary weighting of the three paired kernels cannot solve this modular problem. This does not exclude other sector assignments.

The calculation also checks a nonconstant genus-two coefficient. For the marked Wilson vector $`(7,11,14,21,15,9)/64`$ in the specified $`E_6`$ basis and shared $`R^2=1,2`$, the free $`(10,2)`$ numerator has sixteen left roots at right vacuum. At left powers $`(1,1)`$ the counts of ordered pairs at inner products $`-2,-1,0,1,2`$ are
``` math
(16,24,176,24,16).
```
Their sum $`256=16^2`$ tests separation. Keeping the off-diagonal period distinguishes the other coefficients as well. This is a lattice numerator, not a genus-two matter and ghost correlator. The interacting conformal condition (W8) and the full spin projection, partition function and sewing condition (W9) remain separate.

# What does a sheet recorder measure?

An experiment on the mean of three sheets and a calculation on a nine-dimensional matrix space share a projector only after a choice of how the sheets enter the matrix. We first make that choice visible. We then give a way to test it without using the answer as a calibration. All times in this section and the next are dimensionless.

## The operation supplied by the action

On a permutation triple the mean is the line of $`b=(1,1,1)^t/\sqrt3`$. The average squared displacement under permutations is twice the squared distance to this line. Thus the one-triple action and its Hessian are
``` math
\frac{\kappa}{4|S_3|}\sum_g\|(1-\rho(g))v\|^2
  =\frac{\kappa}{2}\|(I-bb^*)v\|^2,\qquad
 H_{\rm sheet}=\kappa(I-bb^*) .
```
Here $`\kappa>0`$. Two copies give the mean and defect ranks 2 and 4. In the one-anchor record model of , write $`M`$ for the mean and $`N=I-M`$. At horizon $`u`$ the no-count, mean and defect operators, after integrating the mark times without feedback, are
``` math
\sqrt{\eta}\,I,\quad \sqrt{1-\eta}\,M,\quad
 \sqrt{1-\eta}\,N,\qquad \eta=448^{-u}.
```
The root preparation with mean probability $`1/3`$ gives the three weights $`(1,149,298)/448`$ at $`u=1`$. This uses the supplied clock and preparation. The unread channel $`\Phi(\rho)=\eta\rho+(1-\eta)(M\rho M+N\rho N)`$ preserves the expectation of the sheet Hessian. It preserves any other observable on all inputs at $`u>0`$ exactly when that observable commutes with $`M`$, by examining the off-diagonal blocks .

In the Fourier basis $`(b,Zb,Z^2b)`$, put $`\ell=E_{00}`$ and use ordinary Euclidean matrix units on the response space. The centre is now $`j=I/\sqrt3`$. The fixed oriented polynomials of Section 5 give
``` math
R=\begin{pmatrix}0&0&1\\1&1&0\\0&0&1\end{pmatrix},
 \qquad S=\operatorname{diag}(0,-\bar\omega,-\omega),\qquad
 T_A Y=(AY+YA)/2 .
```
In particular $`S^*S=S+S^*=I-\ell`$. This identifies the defect on the triple, but $`T_{I-\ell}`$ on matrices has a third eigenvalue $`1/2`$, as well as 0 and 1. It is not a binary projector. Two implementations of the mean are
``` math
L(Y)=\ell Y,\qquad O(Y)=Y\ell .
```
Each gives three copies of the mean. Pairing one with its opposite on conjugate slots gives the original two-triple symbol tensored by an untouched triple, after a transpose in the second block. This finite identification does not produce a global detector.

## A charge reconstructed by the particle response

On a paired slot the bare operator is $`D_A=\left(\begin{smallmatrix}0&T_A^*\\ T_A&0\end{smallmatrix}\right)`$. Write $`D`$ for the full bare sum, $`H=D^2`$, $`Q`$ for the orthogonal projector onto its kernel, $`E y=j\otimes y`$, $`T=E^*`$ and $`C=TDE`$. In this section $`Q`$ is neither the sheet defect nor the scalar trace of Section 6. The harmonic directions of the phase pair are the two matrices
``` math
k=(e_0-e_1)(e_0-e_2)^t/2,\qquad k^* ,
```
one in each grade. Those of the shift pair are both $`\ell`$. Multiplication verifies these vectors; each $`T_A`$ has rank eight. For one slot, let $`a`$ be the squared centre overlap of its unit harmonic vector and $`c`$ the magnitude of the compressed exchange.

<div class="center">

| Route              | Slots |    $`a`$ |   $`c`$ | $`ac^2`$ |
|:-------------------|------:|---------:|--------:|---------:|
| Phase: $`u,e`$     |    48 | $`1/12`$ | $`2/3`$ | $`1/27`$ |
| Shift: $`d,\nu_D`$ |    48 |  $`1/3`$ | $`1/3`$ | $`1/27`$ |

</div>

Indeed $`a`$ is the squared trace divided by three and $`c`$ is the modulus of the route trace divided by three. Since $`TQE=(27C^2)^{-1}`$ and both spaces have dimension 96, $`\sqrt{27}\,CT|_{\ker D}`$ is unitary. In particular
``` math
\boxed{\|h\|^2=27\|CTh\|^2\quad(h\in\ker D).}
```
The coefficient is determined, not adjusted to match two norms. The equality says nothing of this kind for an arbitrary excited state. In fact $`D h=0`$: the terms $`TDET h`$ and $`TD(I-ET)h`$ cancel. Applying $`C`$ after reading is not an unobserved force.

For the single-charge law in , take $`d`$ to be the one-way chiral half of $`D`$, so $`d^2=0`$, and set
``` math
G=-i(\zeta d+\bar\zeta d^*)-\gamma H+Z_h Q,
 \qquad |\zeta|=1,\quad \gamma>0 .
```
Here $`Z_h`$ is any skew-adjoint harmonic rotation, extended by zero. For this family the continuous scalar invariants common to all choices of $`Z_h`$ are precisely functions of $`q_h(v)=\|Qv\|^2`$. With zero rotation the flow tends to $`Qv`$; hence every such invariant factors through $`Q`$. All unitary rotations on its range are then available, so only the norm matters. Conversely that norm is conserved. This is not uniqueness for a fixed rotation or an arbitrary curved differential. It is an amplitude invariant, not an electric charge.

## Does the action choose an endpoint?

Test one external sharp mean $`M`$ of rank three on matrices, independent of the particle label, commuting with simultaneous sheet permutations and calibrated in amplitude by $`M I=\ell`$. These are test hypotheses, not a reconstruction from count rates. The invariant matrix plane is spanned by $`\ell,I-\ell`$, and the calibration fixes their images to be $`\ell,0`$. The rest consists of one sign line and three standard copies. A remaining invariant two-plane must be one standard copy. In the two three-cycle eigenspaces, related by the sheet swap, the image basis is therefore
``` math
\ell,\quad f_i=\alpha E_{0,3-i}+\beta E_{i,0}+zE_{3-i,i}
 \quad(i=1,2),\qquad |\alpha|^2+|\beta|^2+z^2=1,\quad z\geq0 .
```
The common phase has been fixed. Denote the two route parts of Q by $`Q_p,Q_s`$. Taking the inner products with $`k,k^*,\ell`$ gives
``` math
QMQ=pQ_p+Q_s,\qquad
 p=\frac{1+\operatorname{Re}(\bar\alpha\beta)}2
       \in[1/4,3/4].
```
Both sides $`L,O`$ give $`p=1/2`$. The same sheet spectrum, calibration, symmetry and root counts also admit
``` math
(\alpha,\beta,z)=(1/2,-1/2,1/\sqrt2),\qquad
 (i/2,i/2,1/\sqrt2).
```
They give $`p=3/8,5/8`$, respectively. Even their opposite projections, obtained by conjugation by $`Y\mapsto Y^*`$, commute with them and are distinct: $`2\alpha\beta+z^2=0`$ makes the selected standard copies orthogonal. In fact distinct commuting opposites require orthogonality on the standard copies: on their multiplicity space they are distinct commuting rank-one projections. Hence $`2|\alpha\beta|=z^2\leq 1-z^2`$ and $`|p-1/2|\leq z^2/4\leq1/8`$. The two examples attain both limits; varying the opposite phases of $`\alpha,\beta`$ with product $`-1/4`$ gives the entire interval. Thus these conditions do not select the sides. Nor does preserving the original label algebra: it acts trivially on these matrix coefficients. The mass term of specifies no extra choice of an external measurement interaction here.

## Which minimum would select the sides?

Compare the effect of an unread record on the actual two route operators. Put $`A=T_R,\ B=T_S,\ D_b=B+B^*=T_{I-\ell}`$ and $`F_X=\|[M,X]\|_{\rm HS}^2`$, with unnormalized matrix trace. On the paired Hermitian block the squared change is $`2(1-\eta)^2 F_X`$, since the record attenuates only the off-diagonal blocks relative to $`M`$. With $`w=z^2`$, expanding $`\operatorname{tr}M(X^*X+XX^*)-2\operatorname{tr}(MX^*MX)`$ gives
``` math
\begin{split}
 F_A&=3/2+3w/2-w^2-2w(\operatorname{Re}(\alpha+\beta))^2,\\
 F_B&=3|\alpha\beta|^2+w(1-w),\qquad F_{D_b}=w(1-w).
\end{split}
```
The two sides give $`F_A+F_B=3/2`$. The admissible symmetric choice $`(1/2,1/2,1/\sqrt2)`$ gives $`23/16`$, strictly less. This comparison is on the calibrated family, before imposing any restriction on the opposite. In fact this cheaper recorder is its own opposite, so commutation alone does not remove it.

<span style="color: ink">**Selection with distinct commuting opposites.**</span> Require the opposite defined by matrix adjunction to commute with the recorder but not coincide with it on this matrix space. Then $`2\alpha\beta=-w`$, as proved above. In particular
``` math
(\operatorname{Re}(\alpha+\beta))^2+
 (\operatorname{Im}(\alpha-\beta))^2=1-2w .
```
Substituting rather than introducing a new penalty gives the exact gap at the equal multiplicities of the two routes:
``` math
\boxed{F_A+F_B-3/2=w/2+11w^2/4+
              2w(\operatorname{Im}(\alpha-\beta))^2.}
```
Only $`w=0`$ minimizes, which forces $`\alpha\beta=0`$. These are exactly the two sides. Within this class an excess of at most $`\delta`$ bounds $`|p-1/2|\leq\delta/2`$. More generally $`F_A+rF_B`$ gives the same selection for every $`r\geq1/2`$, since $`F_B=w-w^2/4`$ and the gap at $`r=1/2`$ is at least $`23w^2/8`$. For $`r<1/2`$ real $`\alpha,\beta`$ with sum $`\sqrt{1-2w}`$ and product $`-w/2`$ lower the cost for sufficiently small positive $`w`$.

Distinctness here is operational: for commuting sharp recorders it is equivalent to some state giving a nonzero disagreement probability, namely the expectation of $`(M-M^{\rm op})^2`$. In a sequential sharp test conditional on both counts, a maximally mixed matrix state gives disagreement $`4/9`$ for distinct commuting opposites and zero for coincident ones: the two rank-three images then intersect in dimensions one and three respectively. This is an independent check given commutation, both controls and that preparation. The centre alone cannot witness it. Distinct particle and antiparticle labels do not imply it on the matrix coefficients. The calculation also needs a variational rule on the recorder itself. Producing the one-sheet Hessian by variation of the state is not variation of that attachment.

<span style="color: ink">**Changing the objective instead.**</span> Return to the unrestricted calibrated family. There is a sharp threshold if one also charges $`\lambda F_{D_b}`$. Put $`v=|\alpha\beta|`$ and $`\lambda_*=(3-\sqrt6)/2`$. Since $`2v\leq1-w`$ and $`(\operatorname{Re}(\alpha+\beta))^2\leq1-w+2v`$,
``` math
\begin{split}
 F_A+F_B+\lambda F_{D_b}-3/2
 &\geq(\sqrt3 v-w/\sqrt2)^2\\
 &\quad +(4-\sqrt6)w((1-w)/2-v)
             +(\lambda-\lambda_*)w(1-w).
\end{split}
```
Only the sides minimize above the threshold. At equality the additional choice $`w=\sqrt6/(2+\sqrt6)`$, $`\alpha=\beta=\sqrt{(1-w)/2}`$ ties, and below it wins against both sides. The clock attenuation multiplies all costs alike: it cannot determine this relative weight.

Alternatively, following a short phase pulse from the centre, compare the expectation of $`D_b`$ with and without a record. The difference operator divided by $`1-\eta`$ is $`2MD_b M-MD_b-D_b M`$; it kills the centre. The outgoing opposite grade starts with $`-itR/\sqrt3`$, giving the excess
``` math
(1-\eta)t^2 w|\alpha+\beta|^2/3+O(t^4).
```
If its quadratic coefficient must not be positive at $`u>0`$, then either $`w=0`$ or $`\alpha+\beta=0`$. In the latter case with $`w>0`$, $`F_A>3/2`$; with $`w=0`$, the minimum of $`F_B`$ requires $`\alpha\beta=0`$. Thus any strictly positive weighting of the two particle costs selects the sides under this extra passivity condition. It matters what is protected: the Weyl Laplacian kills $`I`$ but sends $`\ell`$ to $`3\ell-I`$. Its expectation on the undriven centre increases by $`4(1-\eta)/3`$ for every calibrated recorder. Passivity of that observable would exclude both sides, not explain them.

<span style="color: ink">**A sufficient physical condition.**</span> Suppose an ordered refinement transmits both endpoints, one to each child, and inserts an independent inner pair, as in $`V E_{ij}=3^{-1/2}\sum_a E_{ia}\otimes E_{aj}`$. Require the same unread channel on the old endpoints whether or not one makes this cut and runs the two local meters independently, discarding the internal indices. Then the first output marginal cannot depend on the second input marginal for product inputs. The channel is a mixture of the identity and conjugation by $`U=2M-I`$, the latter with positive weight. Thus $`U^*(A\otimes I)U`$ must lie in the first factor for every A, by polarization. This gives an automorphism of the full matrix algebra. Removing its implementing unitary leaves a unitary in the commutant. Hence U is a product. Its factors can be rephased to involutions since $`U^2=I`$. If both factors are nonscalar the positive eigenspace has dimension four or five, not three. The rank and the sheet symmetry therefore force $`L`$ or $`O`$. Conversely both pass. This argument uses a physical refinement and preservation of endpoint statistics, not just reassociation of a product or regrouping the same cost . A child that carries no old index need not pass the marginal test on the two old endpoints. The physical premises remain substantive.

# How to test the half bound

## Which probability is bounded?

After a defect, retest the same system with the same apparatus, conditional on a count. This is not a second look at the stored pointer. If the probability of failing to repeat the defect is at most $`\epsilon`$, the harmonic weight before the retest satisfies
``` math
q_h\leq
 \left(\sqrt{(1-p)(1-\epsilon)}+\sqrt{p\epsilon}\right)^2
 \quad (0\leq\epsilon\leq p).
```
Here $`q_h=\operatorname{tr}(Q\rho)`$ for a density matrix. For a unit vector take the normalized direction of its harmonic projection, if nonzero. The mean probabilities of the vector and that direction are respectively at most $`\epsilon`$ and at least $`p`$. Split their overlap into mean and defect parts and apply Cauchy–Schwarz: the two unit probability-amplitude pairs are closest at the stated endpoints. A purification gives the same proof for mixed states. Equality is attained by
``` math
\sqrt{\epsilon/p}\,Mk+\sqrt{(1-\epsilon)/(1-p)}\,(I-M)k .
```
For exact repetition the ceiling is $`1-p`$. It is one half for a multiplication side, and approximately $`0.59950`$ at 99 percent repeatability for that side. The half is neither a universal detector efficiency nor a bound on the chance of a click.

<span style="color: ink">**Why a repeat count is insufficient.**</span> For a harmonic preparation $`\rho=Q\rho Q`$ the expected loss is $`2(1-\eta)p(1-p)\operatorname{tr}(Q_p\rho)`$. Nevertheless $`TMQ=TQ`$, since the trace of each kernel vector comes entirely from its 00 entry. Hence $`T\Phi(\rho)T^*=T\rho T^*`$. The entire first trace reading can miss the loss. Measuring the bound directly requires an independently calibrated test of the zero modes of D, not another application of the mean.

## Three rates and a distinguishing fourth

Start each trial in the centre on the up singlet. A first mean count prepares $`\ell`$ for every calibrated M, since $`Mj=\ell/\sqrt3`$. Keep preparation, failure and no-count totals. After preparation apply the bare phase pulse $`e^{-itD_R}`$, then test M with the same attachment on both grades. Denote the mean probability conditional on a final count by $`m(t)`$. Times must be calibrated independently of these outcomes.

Write the two outgoing matrices as $`Y,-iZ_1`$ with real entries. Each is fixed by transposition followed by interchanging 1 and 2 on both indices, since R is so fixed. For either matrix B define $`r_i=B_{0,3-i}=B_{i,0}`$ and $`d_i=B_{3-i,i}`$. With
``` math
x=\operatorname{Re}(\bar\alpha\beta),\quad w=z^2,\quad
 l=z\operatorname{Re}(\alpha+\beta),
```
the squared projection gives
``` math
m(t)=\sum_{B=Y,Z_1}\left\{B_{00}^2+
 \sum_{i=1,2}\left[(1+2x-w)r_i^2+w d_i^2+2l r_i d_i\right]\right\}.
```
Thus three measured rates determine the three combinations below. Only the constant column remains for either side.

<div class="center">

| $`t`$ |    Constant | Coefficient of $`x`$ |         of $`w`$ |    of $`l`$ |
|------:|------------:|---------------------:|-----------------:|------------:|
|     2 | 0.413112138 |          0.669487184 | $`-0.282274682`$ | 0.009575051 |
|     4 | 0.273579888 |          0.266234040 |      0.272228554 | 0.232874342 |
|     5 | 0.294421947 |          0.225114826 |      0.286576684 | 0.124361634 |

</div>

These entries are rounded. The pulse series through degree 60 has vector error at most $`8^{61}/61!<3\,10^{-29}`$ since $`\|D_R\|\leq\|R\|=\sqrt2`$; the integral remainder uses unitary evolution. The coefficient matrix has inverse with first absolute row sum below 5.1 by rational inversion and the remainder bound . Thus if all three rates agree with the exact constant column within $`\delta`$, then
``` math
|p-1/2|<2.55\delta\quad(\delta>0).
```
A one-percentage-point error budget in each rate would limit this deviation to 0.0255. This is error propagation, not a confidence level. Timing, imperfect preparation and sampling errors must all be included before such an inference.

<span style="color: ink">**Why the fourth test is needed.**</span> Exact agreement in the first three trials fixes $`x=w=l=0`$, but the mixture $`(\alpha,\beta,z)=(1,i,0)/\sqrt2`$ has these values too. Use the same preparation and $`t=2`$ pulse. Take its weak output, exchange the two weak slots by the existing signed quaternionic switch, and transfer through the shift pulse $`e^{-i\pi D_S}`$ to the down singlet. Count the joint event *down singlet and mean*, not the fraction of means only among successful transfers. Assign failures zero weight and divide the joint probability per prepared trial by the known final capture factor $`1-\eta`$. This assumes a state-independent clock. Do not mix in the conjugate process.

On the exact first-three-rate locus the two real weak entries $`r_1,r_2`$ of $`Z_1`$ suffice. The shift transfer on $`E_{ij}`$ multiplies by the conjugate phase of $`S_{ii}+S_{jj}`$ times $`\sin(\pi|S_{ii}+S_{jj}|/2)`$, up to a common phase, with zero transfer for a zero sum. On the two arms of the first pair these phases are $`e^{i\pi/3},e^{-i\pi/3}`$; on the second they reverse. The joint rate is therefore
``` math
\begin{split}
 m_4 &= r_1^2+r_2^2-\sqrt3(r_1^2-r_2^2)
                  \operatorname{Im}(\bar\alpha\beta)\\
 &\simeq 0.240953551-0.416858013\operatorname{Im}(\bar\alpha\beta).
 \end{split}
```
The mixed example gives $`0.032524545`$. Matching the two sides’ fourth value exactly forces $`\bar\alpha\beta=0`$, hence L or O. This distinguishes the unordered pair from every other member of the calibrated family. Finite errors require the full projection formula, not setting $`z`$ to zero after an approximate fit. A weak basis change applied to apparatus and fields together is not the switch required here.

<span style="color: ink">**What a test would establish.**</span> The times specify different experiments, not inferred constants. The protocol assumes a common matrix mean, independent control of the two pulses and the weak exchange, resolved grades and the stated count law. If those controls are established, the four rates test the attachment without taking the half as an input. An independent harmonic measurement after a defect then tests the interpretation of the charge. Agreement in a programmed simulation verifies the finite algebra, not the physical origin of the apparatus. No laboratory identification of these preparations is assumed.

## A separate readout of the harmonic weight

There is a way to test the ceiling without using the fitted recorder coefficients to define the observable. It requires a different control: a measurement distinguishing the two grades that does not resolve or reset the matrix within a grade. Work in the up singlet grade of a single phase pair. In matrix units ordered by row, put
``` math
A=(R\otimes I+I\otimes R^t)/2,\qquad J=A^*A .
```
The characteristic polynomial of $`J`$, by direct expansion, is
``` math
\begin{split}
 \det(sI-J)={}&s(16s^3-32s^2+12s-1)\\
 &{}\times(64s^5-384s^4+864s^3-892s^2+409s-64)/1024 .
\end{split}
```
The two factors after $`s`$ have a square-free product. Positivity and nullity one give eight distinct positive roots $`\lambda_i`$. These are calculated frequencies squared, not fitted gaps.

Run the phase pulse for $`\tau_i=\pi/(2\sqrt{\lambda_i})`$ and keep the trial only if it returns to the singlet. The return amplitude on that grade is $`\cos(\tau_i\sqrt J)`$, by the even powers of the paired operator. Thus an eight-step run has unnormalized successful amplitude
``` math
\prod_{i=1}^{8}\cos(\tau_i\sqrt J)=|k\rangle\langle k|.
```
Every excited eigenvector is removed at least once; the kernel is untouched. The fraction passing the entire run estimates the harmonic weight at entry. Count all failures in the denominator. For relative timing errors at most $`e`$, the assigned zero of each excited eigenvalue has amplitude at most $`\pi e/2`$. The false survival probability is therefore at most $`(\pi e/2)^2`$ times the initial excited weight, provided the generator and intervening grade tests are otherwise exact.

Start from the prepared mean $`\ell`$. The first run passes with probability $`1/4`$ and prepares $`k`$. Condition next on a defect. Under the sharp record law the new state is $`Nk/\sqrt{1-p}`$. It repeats the defect perfectly, conditional on a count, and a second filter passes with probability
``` math
|\langle k,Nk\rangle|^2/(1-p)=1-p .
```
For either side this is exactly one half. Per prepared mean, the joint probability of first pass, counted defect and second pass is $`(1-\eta)(1-p)^2/4=(1-\eta)/16`$ for the sides. Use separate trials to check repeatability without an intervening filter. An excess above the ceiling after error allowances tests the joint assumptions, not the abstract bound in isolation.

If only the final grade can be read, there is an alternative weight measurement for a supplied singlet-grade state. Choose each $`\tau_i`$ independently with probability one half and apply a single pulse for the sum of the chosen times. The expected return probability is $`(1+q_h)/2`$, since for each nonzero frequency the average of the double-angle exponential contains a factor $`(1+\exp(i\pi))/2=0`$. This version measures but does not prepare the harmonic state. Neither version derives laboratory access to the grades or an absolute clock from the sheet action.

## An exact first balance that fails under repetition

For a side put $`F=2M-I`$. Multiplying the phase and shift kernel matrices gives $`QFQ=Q_s`$ and $`QFHFQ=Q_p/2`$. Thus for $`K=I,M,I-M`$ one has $`QK(Q+2H-I)KQ=0`$. Starting in a unit harmonic state, every normalized nonzero immediate branch satisfies
``` math
q_h+2\operatorname{tr}(H\rho)=1.
```
At $`u=1`$ a unit phase input has unread harmonic weight $`449/896`$ and repair cost $`447/1792`$. These are not the three root counts.

Take a phase harmonic input in one grade and interpose a bare pulse of duration t between two visits to the same side. For capture fractions $`c_1,c_2`$ the final expectation of $`B=Q+2H-I`$ is $`3c_1c_2t^2/32+O(t^4)`$. Indeed, writing $`\mathcal P(A)=MAM+NAN`$, compress $`\mathcal P(D\mathcal P(B)D-\{H,\mathcal P(B)\}/2)`$ to the phase harmonic pair. It is $`3I/32`$; the odd terms vanish on the chosen grade. With $`G=-iD-\gamma H`$ instead, the initial derivative of the subnormalized final expectation is $`-3\gamma c_1(2-c_2)/16`$ . The coefficient 2 is not a universal energy conversion factor.

For records summed over all outcomes, the norm is preserved at each visit and between visits its derivative is $`-2\gamma\operatorname{tr}(H\rho)`$. The exact history balance therefore accounts for harmonic weight, excited weight and integrated dissipation, with no silent renormalization. A pointer-only additive correction cannot restore the harmonic reading for every input: the unread channel leaves pure rays in either recorder sector unchanged, so any pointer observable in an isometric realization pulls back to a block-diagonal operator. The lost observable $`(1-\eta)(MQN+NQM)`$ is off diagonal. A joint observable may retain correlations. Neither this fact nor the history balance supplies a spacetime stress tensor.

# Which results did not require a fit?

A number can be a consequence of a fixed construction without being a prediction made before the data were known. The distinction is particularly important here. The following inventory separates three questions: what follows by algebra, what follows if a specific physical operation is implemented, and what was already supplied or examined in the course of selecting the model. The entries are not independent pieces of statistical evidence.

## Consequences of the specified geometry and representation

<div class="center">

| Fixed before calculation | Consequence without another fitted parameter |
|:---|:---|
| Two cyclic residues | $`79\bmod448`$. On the separately specified two-element orbit $`79,369`$, exchange invariance gives equal weights; it does not choose the retarded branch. |
| K3 pairing, primitive circle and a trivial shared circle | The Betti numbers are $`1,1,21,42,21,1,1`$ by the circle sequence. There are 88 cohomology dimensions, not the 96 dimensions before the differential. |
| Selected linear system and sheet action | $`83\cdot3=249`$ sections, 248 projective parameters, degree three and the sign determinant. The shared odd character gives the combined lift; the strict binary lift fails. |
| Marked signed geometry | At most nine translates of the integral period group. The mixed readings on the chosen slice are $`18\ell`$ and $`-18\ell`$ in the signed comparison, not two cancelling ordinary positive sectors. |
| Smooth target rows, forgetting equivariance | For $`c_1(V)=0,c_2(V)=9u_X,c_3(V)=6\Omega`$, $`\int_X\Omega=1`$, adding the graded character $`9+9u_X`$ leaves $`12+3\Omega`$. The rank-subtracted index is three. This uses the top Chern input, so it does not predict three generations. |
| Specified split holomorphic data | $`92\to15`$ extension directions, $`111\to34`$ in degree zero and determinant order 49 in the paired lower complex. These are different tests of the same shift. |
| Chosen finite algebra, representation and chiral anomaly rows | The primitive direction $`(3,-1,3)`$ gives $`6Y=(1,-4,2,-3,6,0)`$ on $`Q,u^c,d^c,L,e^c,N^c`$. The central kernel has order six. Five local sums vanish; three families give twelve weak doublets. |
| Weak orbit and its larger variation spaces | Real dimensions $`4,8,12`$ in Section 5. The orbit does not by itself constrain all variations. Under the preserved neutral holonomy of the two tested branches, no pair of eigenvalues has product one, excluding an invariant Majorana entry there. |
| Fixed Weyl pair and oriented routes | The Weyl multiplicities are $`1,4,4`$ at rates $`0,3,6`$. The reduced Green Gram is $`\frac1{27}\left(\begin{smallmatrix}7&1\\1&5\end{smallmatrix}\right)`$, of determinant $`34/729`$. The distinct $`1/27`$ norm identity in Section 9 uses harmonic overlaps, not this determinant. |
| Worldsheet matter and trace conventions | The four neutral spectators enter once. The raw $`(10,2)`$ momentum convention requires the ten oscillator powers in Section 8; the 16 roots and their five pair counts test the specified Wilson example. |

</div>

The proofs and archived inputs are separated in . In particular the finite gauge traces $`(6,6,6)`$ in the unified convention do not set the common kinetic coefficient. Nor does an internal index measure the occupied harmonic weight of a state.

## Dynamical implications, not new particle inputs

<span style="color: ink">**How much memory is needed?**</span> For a linear realization preserving all centred amplitudes of words in the specified letters and their adjoints, the least dimension is the rank of the Gram matrix of columns $`wE`$. Their span realizes the words; any alternative must factor the same matrix of pairwise products. The finite ranks are
``` math
\begin{array}{c|rrrr}
\text{letters}&H&D&H\ \text{and weak exchange}&D\ \text{and weak exchange}\\
\hline
\text{dimension}&384&432&480&864 .
\end{array}
```
Here $`H=D^2`$ as in Section 9. A 96-component instantaneous output does not generally store these histories. Conversely on the harmonic subspace alone the centre map is invertible. This explains why reconstructing one invariant and losing the future evolution law are compatible.

<span style="color: ink">**A comparison with two invisible directions.**</span> Heat and the coefficient-independent weak exchange preserve the involution that transposes a matrix and interchanges indices 1 and 2. The centre is even. The two tested odd directions cannot be driven linearly from it by those operations. Two separate D visits with an intervening weak exchange can access them. A nonzero matrix element alone supplies neither an occupied mode nor a physical force. In particular the test with a bare upper fermion propagator cancels its directly compressed mass at zero momentum after exact elimination. It does not derive the Yukawa profile.

<span style="color: ink">**When can a comparison carry a persistent load?**</span> In the normalized positive matched-profile comparison the diagonal $`\sqrt{3/4}\operatorname{diag}(\sqrt2,1,1)`$ gives both fractional readings $`3/4`$. It minimizes the tested phase–shift quadratic cost precisely at relative Weyl weight $`1-f/4`$, where f is the phase fraction, or $`7/8`$ at equal counting. This determines a condition on a weight, not its physical value. In a separate homogeneous rotating comparison with load slope $`W'(3/4)=1/3`$ and the stated kinetic normalization, $`\Omega_{\rm rot}^2=9/2+\sqrt2`$. A completed square bounds the excess by $`\Delta\rho\geq\Omega_{\rm rot}|j_{\rm rot}|`$; the saturating positive rotating family has $`\Delta p=0`$. Neither nonzero circulation nor locking to each material element is forced. A common phase permits exchange. With a single shared scalar amplitude the radial and tilt kinetic matrix can instead have rank one, not a second propagating scalar.

In the mobile cold-load example the accelerating equilibrium has $`dp/d\rho<-8/9`$; passive delay alone does not remove its static instability. A different constrained rotating model can have positive longitudinal stiffness. An attractive interaction follows on eliminating a shared profile with the specified positive spatial cost and common sources, not by eliminating a one-body quadratic operator alone. These are discriminating hypotheses, not a dark matter density, a cosmic acceleration fit or a lensing calculation.

<span style="color: ink">**Recorder and correlation tests.**</span> The existing binary record law gives rates and conditional states on its declared domain. Under the additional two-endpoint factorization, herald and specified analyzer rules, the centred example gives $`|S_{\rm CHSH}|=5/2`$ and $`L_3=\sqrt3>5/3`$ in the stated three-setting convention. Its pre-setting herald weight at unit horizon is $`149/224`$. The initial matrix centre is already nonseparable in that factorization. Every calibrated attachment gives the same centred test, so those numbers cannot select one. The switched experiment in Section 10 addresses a different question.

## Comparisons with known inputs

The ten checks in Section 7 remain in their original conventions. For example, the fixed kinetic coefficients $`(14.895507065699,7.612006534645,2.358484275439)`$ give $`g_1/g_2=0.714861536574`$ and $`g_3/g_2=1.796524249522`$ using $`g_1=\sqrt{5/3}\,g_Y`$. An absolute comparison still uses the measured weak anchor. The correlated ratio statistic $`5.725294667\,10^{-6}`$ is an in-sample $`\chi^2`$, not evidence from an independent trial. The charged magnitudes, phase convention, neutral splittings, electroweak primitive and prior formula search matter for the mass comparisons. The absence of a second Higgs-specific fit does not make them input-free. The model fixes neither a laboratory pulse duration nor an absolute gravitational coupling by these ratios.

# Does reuse determine the scale?

Suppose the two directional rates grow by the same factor. Does the reference used to compare them grow too? The answer depends on *what is reused*. We give a test of the answer and then a construction in which the reference is an output.

## A necessary and sufficient test

Let $`K=M_3(\mathbb C)`$, with its Hilbert–Schmidt metric. For the Weyl shift and clock $`X,Z`$, put
``` math
P_J=(2I-\operatorname{Ad}_J-\operatorname{Ad}_J^*)/3,
 \qquad L_x=a_xP_X,\quad L_z=a_zP_Z,\qquad a_x,a_z>0.
```
Conjugation has order three, so each $`P_J`$ is a rank-six orthogonal projection. The two conjugations commute. The nine Weyl monomials give the joint eigenvalue pairs $`(0,0),(a_x,0),(0,a_z),(a_x,a_z)`$ with multiplicities $`1,2,2,4`$. For $`H_j=\lambda I+L_j`$ with $`\lambda>0`$, use the equal-weight recursive comparison per unit, in the normalization of :
``` math
D=\log\det((H_x+H_z)/2)-\tfrac12\log\det H_x-\tfrac12\log\det H_z.
```
On the equal ray $`a_x=a_z=ta,\ t>0`$, let $`r=ta/\lambda(t)`$. Only the four singly active coefficients contribute. Thus
``` math
D=4\log(1+r/2)-2\log(1+r),\qquad
 \frac{dD}{d\log t}=
 \frac{2r^2}{(2+r)(1+r)}
 \left(1-\frac{d\log\lambda}{d\log t}\right).
```
Consequently $`D`$ is constant on an interval exactly when $`\lambda(t)/t`$ is constant there. This also follows by strict monotonicity in $`r`$, without differentiability. At a stationary point the second logarithmic derivative is minus the displayed positive prefactor times $`d^2\log\lambda/d(\log t)^2`$; matching one slope alone does not ensure a flat direction.

Both $`\lambda(t)=\lambda(1)`$ and $`\lambda(t)=t\lambda(1)`$ use the very same initial calibration. One retains the calibration; the other repeats it on the deformed input. Both obey the recursive identity for every subdivision of their respective lists. Even without a new dimensional constant, a saved earlier reading and a fresh reading differ. Recursive activation in the Book and regrouping of one list do not say which reading is made.

## When the reference is an output

Here is a sufficient rule with no fitted scale. In the conditional two-child realization , split a matrix unit by the isometry
``` math
V E_{ij}=3^{-1/2}\sum_{k=0}^2 E_{ik}\otimes E_{kj}.
```
It is coassociative by relabeling the two inner indices. For an operator $`O`$ on $`K`$, let $`\Phi_p(O)`$ be the compression by $`V`$ of $`p(O\otimes I)+(1-p)(I\otimes O)`$, with $`0<p<1`$. On $`K=\mathbb C^3\otimes\overline{\mathbb C^3}`$, contraction of the inner index gives
``` math
\Phi_p(B\otimes C)=p\,B\otimes I\,\tau(C)
             +(1-p)\,\tau(B) I\otimes C,\qquad \tau=\operatorname{tr}_3/3 .
```

<span style="color: ink">**Reference theorem.**</span> Let $`R`$ take scalar readings of positive semidefinite operators, calibrated by $`R(sI)=s`$. Require compatibility with arithmetic averaging and invariance under the mixed placement: $`R(\Phi_p O)=R(O)`$. Then
``` math
R(O)=\operatorname{tr}_K(O)/9 .
```
Indeed, splitting each matrix factor into scalar and traceless parts gives multipliers $`1,p,1-p,0`$. Iteration leaves precisely $`(\operatorname{tr}_K(O)/9)I`$. An affine functional on this finite-dimensional positive cone is continuous: it is additive and homogeneous there by its zero value at zero and extends linearly by differences. This proves uniqueness, and normalized trace satisfies the tests. For the particular rates here the limit is unnecessary: $`\operatorname{tr}_3 X=\operatorname{tr}_3 Z=0`$ gives $`\Phi_p(P_X)=\Phi_p(P_Z)=2I/3`$. Thus the single-step calculation for their mean needs only invariance and scalar calibration.

If the reference is the reading of the *bare mean*, the result is
``` math
\boxed{\lambda_{\rm int}=R((L_x+L_z)/2)=(a_x+a_z)/3.}
```
The rule tells us how to extract a scalar from that input. It does not choose the input. Reading the entire shifted mean instead would demand $`\lambda=\lambda+(a_x+a_z)/3`$, which is impossible. Replacing both directional operators by the common reading would erase their distinction. In the test only the reference is read this way. In particular we do not replace the particle links by averages: $`VT_A=(L_A^{(1)}+R_A^{(2)})V/2`$, where the two terms multiply the exterior indices on the left and right, respectively.

## One free direction and one restoring direction

Set $`a_x=A(1+u),\,a_z=A(1-u)`$, $`A>0,\ |u|<1`$. With the preceding internal reference, $`A/\lambda_{\rm int}=3/2`$. The full nine-coefficient comparison is independent of $`A`$, and
``` math
\begin{align*}
 D(0)&=\log(2401/1600),\\
 D(u)-D(0)&=2\log(1-9u^2/49)-3\log(1-9u^2/25)\\
           &=\frac{873}{1225}u^2+O(u^4).
\end{align*}
```
For example, the four doubly active coefficients contribute $`-2\log(1-9u^2/25)`$; dropping them would change the stiffness. Differentiation in $`u^2`$ gives a strictly positive result throughout the interval. Thus equal rates are the unique minimizing ratio, with arbitrary positive common scale. This is a minimum of the specified comparison, not a stationary solution of the field equations.

<span style="color: ink">**A flat restriction can hide a force.**</span> If the common rate $`A`$ and its reference are varied independently, on the equal ray at $`\lambda=2A/3`$ one finds
``` math
(\partial_{\log A}D,\partial_{\log\lambda}D)
       =(18/35,-18/35).
```
The sum vanishes but the gradient does not. A smooth penalty minimized on this relation contributes zero first derivative and cannot by itself restore stationarity there. This is the same constrained variation issue as in Section 6. The relation must be an actual definition or constraint, or the remaining terms must supply a force.

Even a reference built entirely from the same internal readings need not track instantly. After $`N`$ equal-weight visits with rates $`A_1,\ldots,A_N`$, reusing the arithmetic mean of the bare responses gives $`\lambda_N=2\sum_i A_i/(3N)`$. At a constant history, varying just the latest rate gives logarithmic elasticity $`1/N`$, hence the latest comparison has slope $`(18/35)(1-1/N)`$ with respect to $`\log A_N`$. Rescaling the entire history gives slope zero. Both statements use the same averaging law with no external clock. This is a test of the latest charge, not variation of an action summed over histories.

## Local comparisons and the integrated moment

Two further tests distinguish this result from a choice of units. First, actually compare two cells with different common scales. For a fixed positive nine-dimensional response $`H`$ the gap between $`t_1H`$ and $`t_2H`$ is exactly
``` math
9\log\cosh\!\left(\tfrac12\log(t_2/t_1)\right).
```
It starts with $`9(\Delta\log t)^2/8`$. Regrouping an equally weighted list of two axes at two cells first by cell gives this term for the two means in addition to the mean of the local charges, when each cell has the same shape. A rigid scaling costs nothing extra, while a relative scaling costs something. This does not select neighbouring cells, a physical metric or a time derivative.

Second, do not replace the spectral variable in a continuum trace by the internal reference. With $`a_x=a_z=ta`$ and a running external eigenvalue $`\lambda`$, the integrated comparison is
``` math
\int_0^\infty D(\lambda;ta)\,d\lambda=2ta\log 2 .
```
Integrate the three logarithms to a common cutoff using $`z\log z-z`$; the upper terms cancel. The logarithm at zero is integrable, not a prescription for a discrete zero mode. A simultaneous change of scale leaves an individual dimensionless gap fixed but changes the integration measure. The curvature moment of therefore still carries a scale.

# Which deformation survives?

## Gauge, transport and the response projection

Use the four signed edges of in order $`+x,-x,+z,-z`$. Their automorphisms $`\sigma_s`$ are the corresponding Weyl conjugations and inverses. For connection links $`B_s`$ the frame action and curvature are
``` math
B_s\mapsto g^{-1}B_s\sigma_s(g),\qquad
 F_{st}=B_s\sigma_s(B_t)-B_t\sigma_t(B_s).
```
The two real radii in $`(b,b,c,c)I`$, $`b,c>0`$, are flat for every value and satisfy the linear gauge condition. They are not frame directions: $`\det B_s`$ is invariant since $`\sigma_s`$ is inner. The tangent vectors $`e_x=(1,1,0,0)I`$ and $`e_z=(0,0,1,1)I`$ are orthonormal in the half-edge trace metric. The Fourier quarter-turn exchanges them, leaving just $`(e_x+e_z)/\sqrt2`$ invariant in this plane. This is a finite symmetry statement, not an assignment of physical holonomy.

For the mode of forward characters $`\alpha,\beta`$ the archived degree-one retraction is
``` math
Q(v)=\tfrac12(v_{+x}-\alpha v_{-x},v_{+z}-\beta v_{-z}).
```
Thus both central radii disappear from the old first-order symbol. Both survive in the extra harmonic ideal of the 48-dimensional response retract. Imposing genuine inverse module transport is different again: it requires $`B_{-i}=\sigma_i^{-1}(B_{+i}^{-1})`$, excluding nonunit positive paired radii. A real amplitude is not a change of the shared phase.

There is nevertheless an exact feedback to the old response. The twisted differential at the flat pair is exterior multiplication on this mode by
``` math
(b(\alpha-1),b(\alpha^{-1}-1),c(\beta-1),c(\beta^{-1}-1)).
```
This is the old inclusion $`(v,w)\mapsto(v,-\alpha^{-1}v,w,-\beta^{-1}w)`$ applied to $`(b(\alpha-1),c(\beta-1))`$. Taking exterior powers shows that the old image is stable for this differential. The half-edge metric gives the squared rates $`0,3b^2,3c^2,3(b^2+c^2)`$ with multiplicities $`1,2,2,4`$. Varying $`b`$ changes six rates but fixes the coefficient identity. This need not rotate the rank-96 particle centre.

## A source, including the discarded force

Work in a clock-diagonal basis with a traceless real diagonal $`D=\operatorname{diag}(d_i)`$, $`n=\tau(D^2)`$. Take $`B_{+z}=cI+iD,\ B_{-z}=cI-iD`$. This pulse is in the old image: the clock conjugation fixes $`D`$. It is transverse to gauge, since the nonconstant diagonal modes have only a shift difference. Use forward shift entries $`f_i`$ and their paired reverse translate as in . The opposite-shift term is unchanged by the clock choice. Each mixed norm sees only a difference of clock entries; multiplication by $`i`$ leaves its square unchanged. Thus, with cyclic indices, $`s_i=(d_{i-1}-d_i)^2,\ \xi_i=s_i-3n,\ a=\sum_i f_i^2/3`$,
``` math
\begin{align*}
 V&=\tfrac1{24}\sum_i(f_i^2-f_{i+1}^2)^2+\tfrac16\sum_i f_i^2s_i\\
  &=\tfrac18\sum_i(f_i^2-a+2\xi_i/3)^2+\tfrac32 an-\tfrac34 n^2 .
\end{align*}
```
The second line uses $`\sum_i\xi_i=0,\ \sum_i\xi_i^2=27n^2/2`$, obtained by setting $`d_2=-d_0-d_1`$. Here $`a`$ denotes a squared amplitude, not the spectral gap. At $`f_i=b`$ the two radius derivatives are $`(3bn,0)`$. Projection on the invariant unit direction retains half their squared norm. The ordinary traceless shift derivative is $`b\xi/3`$, nonzero for every $`n>0`$. Thus replacing all three shift entries by their mean before variation loses a force. At fixed $`a,D`$ the pointwise minimum in the second line is attained when $`f_i^2=a-2\xi_i/3`$, provided these entries are nonnegative. This is not elimination in a spatially varying action.

## Where a long-range term would come from

Assume a Euclidean base with a product curvature norm and fixed internal frame. Mixed curvature has the form
``` math
F_{\mu s}=\partial_\mu B_s+A_\mu B_s-B_s\sigma_s(A_\mu).
```
At scalar links the last two terms have vanishing trace together. They cannot cancel the radial gradient. The minimum over base gauge fields of the mixed half norm squared is consequently $`(|\nabla b|^2+|\nabla c|^2)/2`$, attained at zero base connection. Imposing flat mixed curvature instead would require both radii to be constant. A positive norm, a flatness equation and a physical kinetic action must therefore be distinguished.

For the following static test set the base connection to zero and fix the clock mean. With $`\langle\cdot\rangle`$ denoting entry average, write $`f=\sqrt a\,U,\ d=\sqrt n\,W`$ for positive intensities. The elementary radial split is
``` math
\tfrac12\langle|\nabla f|^2+|\nabla d|^2\rangle
 =\frac{|\nabla a|^2}{8a}+\frac{|\nabla n|^2}{8n}
   +\tfrac a2\langle|\nabla U|^2\rangle
   +\tfrac n2\langle|\nabla W|^2\rangle .
```
The two Fisher terms follow without an extra density weight. The variational derivative of $`\int|\nabla q|^2/q`$ is $`-4\Delta\sqrt q/\sqrt q`$ for interior variations. Compare the mass-density energy and the positive self-interacting scalar example of . Here neither $`n`$ nor $`a`$ has been identified with measured mass or a gravitational potential. The scale-invariant scalar log gap alone has a different local metric, proportional to $`(dq)^2/q^2`$.

Add $`V`$ and vary all positive $`f_i`$, prescribing the clock profile. Then
``` math
\frac{\Delta f_i}{f_i}=\tfrac32(f_i^2-a)+s_i,\qquad
 \frac{\Delta B}{B}=3n-
 \left\langle|\nabla\log(f_i/B)|^2\right\rangle,\quad
 B=(f_0f_1f_2)^{1/3}.
```
The second equation follows by averaging logarithmic derivatives. The relative gradients correct the scalar law with a definite sign.

On a smooth bounded domain prescribe $`f_i=b>0`$ at the boundary and $`d=\epsilon d^0`$ with $`d^0`$ smooth. Put $`n_0,\xi^0,s^0`$ for its unscaled data. Let $`P`$ average the three entries and $`T=1-P`$. The Dirichlet linearization $`\mathcal L=-\Delta I+3b^2T`$ is invertible, so the local implicit function theorem gives $`f=b{\bf1}+\epsilon^2 p+O(\epsilon^4)`$ with $`\mathcal Lp=-bs^0`$. The order-four energy difference from the unrelaxed shift, divided by $`\epsilon^4`$, is $`(p,\mathcal Lp)/6+b(p,s^0)/3`$ to leading order, with unaveraged spatial and entry inner products. Completing the square gives
``` math
-\frac{b^2}{6}\left[
  27(n_0,(-\Delta)^{-1}n_0)
  +(\xi^0,(-\Delta+3b^2)^{-1}\xi^0)\right].
```
The mean thus mediates an attractive cross term between disjoint positive intensities. In three-dimensional free space the first kernel is $`1/(4\pi r)`$; the second has the additional factor $`\exp(-\sqrt3 b r)`$. Fixing the shift mean pointwise removes the first term. Conversely, on a closed base with freely varied shift, scaling $`f`$ alone forces the sum of its gradient norm squared, four times the shift quartic and twice the mixed potential to vanish at stationarity. All are nonnegative. The sourced boundary problem does not describe an autonomous nontrivial static vacuum.

<span style="color: ink">**Let the two means move together.**</span> One can test this restriction explicitly in the same static model. Set $`c=\langle f\rangle`$ pointwise, with the same boundary value. The internal potential is independent of $`c`$; the imaginary clock pulse is orthogonal to its real mean. The extra kinetic cost is $`|\nabla\langle f\rangle|^2/2`$. Consequently the new linearization is $`-\Delta(I+P)+3b^2T`$. The coefficient 27 above becomes $`27/2`$, while the screened term is unchanged. Locking the means is not freezing them. This is a variation on a stated constraint, not a demonstration that the unconstrained relative equation vanishes. The calculation uses the positive curvature norm alone. It does not append the recursive gap to the action or assume a field-dependent choice of how a physical source is normalized.

# Can an internal clock decide the question?

A sequence of records gives a useful test of what rescaling can hide. Use either sheet attachment of Section 9 and the bare shift-to-phase switch in . Start on the down singlet with coefficient $`I/\sqrt3`$. Monitor with fresh pointers at constant total hazard $`\gamma=\log448`$ per unit of recorder time. Between counts evolve coherently with the two paired generators $`\nu_S D_S,\nu_R D_R`$ of Section 9. After $`n`$ defect counts exchange the two weak slots by the signed quaternionic exchange, leaving the singlets fixed. Measure the conditional probability $`J_n`$ of a mean at the next count. This is an active switch, not relabeling. Assume independent exponential gaps and no other feedback or relaxation.

Put $`C=I-\ell`$. Since $`T_S C=S,\ T_S^*S=C`$ and the defect commutes with the shift evolution, the probability of the entire defect history is $`2/3`$, not $`(2/3)^n`$. The conditioned pair immediately before exchange at time $`t_n`$ is
``` math
2^{-1/2}\big(\cos(\nu_S t_n)C,-i\sin(\nu_S t_n)S\big).
```
Only its second entry can give a mean after the switch. Let $`k_S`$ be the one-gap probability starting from this normalized weak input in the phase pair. Averaging over the $`n`$ gaps gives
``` math
J_n=\tfrac12 k_S(1-\operatorname{Re}z^n),\qquad
 z=(1-2i\nu_S/\gamma)^{-1}.
```
Thus where $`J_1>0`$, $`r=J_2/J_1`$ determines
``` math
\left|\nu_S/\gamma\right|^2=\frac{3-r}{4(r-1)},\qquad
 \frac{J_3}{J_1}=r^2-\tfrac32r+\tfrac32,\qquad
 J_1(J_3-J_2)-(J_2-J_1)^2=-\tfrac12(r-1)J_1^2 .
```
Indeed $`\operatorname{Re}z=|z|^2=(r-1)/2`$. For a positive mixture $`J_n=\int_{[-1,1]}(1-y^n)\,d\mu(y)`$ the same determinant is nonnegative by Cauchy–Schwarz with measure $`(1-y)d\mu`$. At $`r=2`$ the coherent prediction is $`5J_1/2`$ instead of at least $`3J_1`$. This distinguishes those specific mechanisms, not all classical oscillations.

<span style="color: ink">**A relative measurement is not a clock calibration.**</span> Under common multiplication of $`\nu_R,\nu_S,\gamma`$ by a positive factor, every gap experiment above has the same probabilities by a change of time variable. In separate preparations a change of $`r`$ would refute common tracking of the shift speed and count hazard under the protocol. Constancy would not establish why they track. In particular these are frequencies in a recorder model, not the squared rates of Section <a href="#sec:scale" data-reference-type="ref" data-reference="sec:scale">12</a>; no identification of $`\gamma`$ with $`\lambda`$ has been made.

## A charge-conserving comparison

A single charged switch is not an isolated operation on one quark. The same weak field couples to a second current in the action ansatz . Eliminating a quadratic field with symmetric inverse gives the mixed term $`-g_2^2\langle J_q,\mathcal K^{-1}J_l\rangle`$ for the convention $`\langle W,\mathcal K W\rangle/2-g_2\langle W,J_q+J_l\rangle`$. An isotropic weak contraction with Pauli generators divided by two acts on the doublets as $`\sum_a t_a\otimes t_a=\tfrac12{\rm Swap}-\tfrac14I`$. The swap exchanges weak indices only. The transition $`d_L\nu_L\to u_L e_L`$ conserves total charge and has group coefficient $`1/2`$. The representation does not force the spacetime overlap of the currents to be nonzero.

Prepare the initial down coefficient $`C/\sqrt2`$ by a defect and the weak neutrino coefficient $`\ell`$ by a mean. The latter is stationary for its shift link. For one short, sheet-independent encounter with fixed transfer probability on the weak pair and negligible simultaneous free evolution, the preceding singlet probability is multiplied by the transfer probability. The ratio test survives incomplete transfer. More generally, suppose no other branch changes either mark and the transferred branch gives independent outgoing marks. If the two change probabilities and their coincidence are $`D,L,B>0`$, the transferred fraction is $`DL/B`$, since the three probabilities are $`Fk,Fh,Fkh`$. No selection of successful encounters is needed.

<span style="color: ink">**Two short-time ratios.**</span> In a different experiment retain the two-particle interaction throughout. Use a bounded time-local generator with the bare free links, a nonzero constant charged element $`g`$ on the weak slots, scalar on the sheets, and no shortcut to either changed mark. Use sharp initial preparations: $`k=1`$ for $`d_L`$, $`k=2`$ for $`d_R`$. Count the first subsequent mark on each particle; keep the interaction on after the first arrival. Write $`D_k,B_k`$ for a quark change and for both changes, respectively.

The shortest path to exchange has length $`k`$, since the singlet must first use the down shift. One outgoing phase link is needed per changed mark. For either sheet attachment $`M`$, direct multiplication gives $`\|M T_R^*Y/\sqrt2\|^2=1/8`$ for $`Y=C,S`$ and $`\|(1-M)T_R^*\ell\|^2=1/4`$. Set $`w_k=|g|^2|\nu_d|^{2(k-1)}`$, $`a=|\nu_u|^2/8,\ b=|\nu_e|^2/4`$, where the speeds refer to the indicated free links. For matched gaps $`t`$, the two final links commute and their amplitudes add. Hence
``` math
D_k\sim\frac{w_k a\,t^{2k+2}}{((k+1)!)^2},\qquad
 B_k\sim\frac{4w_k ab\,t^{2k+4}}{((k+2)!)^2},\qquad
 \lim_{t\downarrow0}\frac{B_2D_1}{B_1D_2}=\frac9{16}.
```
Matched gaps mean a conditional density limit. Instead condition on both independent first arrivals by time $`T`$ with constant positive hazards. After division by $`T`$ the gaps are asymptotically uniform. For the earlier and later rescaled times $`r,t`$ the joint amplitude has time factor $`F_k=\int_0^r u^{k-1}(r-u)(t-u)\,du/(k-1)!`$: exchange must precede both outgoing links. The coefficients replacing the two factorial factors above are
``` math
U_k=\frac{1}{((k+1)!)^2(2k+3)},\qquad
 V_k=2\int_0^1\!\int_0^t F_k^2\,dr\,dt .
```
They are $`(1/20,11/1680)`$ and $`(1/252,23/90720)`$. The same ratio now tends to $`V_2 U_1/(V_1 U_2)=161/330`$. Both limits assume nonzero leading terms. These are different preparations of the timing data, not two estimates of a universal coupling. Neither the contact generator nor laboratory access is inferred.

## Physical identification

A complementary obstruction comes from the spin-current test . A scalar unitary acts trivially by conjugation on every spin observable. Two transports implementing the same conjugation on all traceless Hermitian two-by-two matrices differ by a scalar, since the commutant is scalar. Thus a change of phase cannot supply a missing mixing return on the same path. The conditional three-dimensional balanced response requires sensitivity to spin and covariance under the two geometric returns; identifying all physical covectors requires separation as well. A positive change in a clock rate is not a spin rotation.

<span style="color: ink">**What would protect a massless mode?**</span> The shared direction is flat for the isolated internal curvature cost. A finite symmetry alone does not protect it: for example, $`\mu\sum_s(\tau B_s^*B_s-1)^2/16`$ is invariant under unitary frame changes and edge permutations, is stationary at the identity and gives each radius Hessian $`\mu`$. This is a counterexample to a symmetry inference, not a term introduced into Q79.

At a stationary background, remove gauge and constraints first. Write $`K`$ for the quadratic operator and $`j`$ for an independently normalized matter source. For retained fields $`r`$ and invertible complement $`y`$ the tests use
``` math
K_{\rm eff}=K_{rr}-K_{ry}K_{yy}^{-1}K_{yr},\qquad
 j_{\rm eff}=j_r-K_{ry}K_{yy}^{-1}j_y .
```
Keep all zero modes explicitly. A simple static long-range pole requires a null vector $`v`$ at zero momentum, positive spatial stiffness and nonzero $`v^*j_{\rm eff}`$. For example, a reading depending only on $`a_x/\lambda_{\rm int}`$ and $`a_z/\lambda_{\rm int}`$ has zero derivative along a common rescaling. The very mechanism that removes the local restoring cost can also remove the source. A temporal kinetic term and stability are additional tests for propagation. None of these scalar tests establishes a tensor law of gravity.

# A fixed-point projection without a fit

Suppose a particle is prepared on the first of three sheets. Its three clock positions are the three diagonal marks. Why retain a third of each? A three-step return by itself says only that the fourth position repeats the first. It leaves open what can be recovered from the intervening positions. Here we obtain the equal weights from a test of the particle response and the curvature of the links. The test can fail. Its inputs contain no projection.

<span style="color: ink">**The question at a fixed frame.**</span> Use the particle frame of on $`M_3(\mathbb C)`$, viewed as a real vector space with $`\langle u,v\rangle=\Re\operatorname{tr}(u^\dagger v)`$. Put $`\omega=\exp(2\pi i/3)`$, $`A=\operatorname{diag}(1,\omega^2,\omega)`$ and $`B e_j=e_{j+1}`$, with indices modulo three. Write $`\alpha=\operatorname{Ad}_A`$, $`\beta=\operatorname{Ad}_B`$, $`C=\beta\alpha`$, where $`\operatorname{Ad}_D(y)=DyD^\dagger`$. Since $`AB=\omega^2 BA`$, the conjugations commute and $`C^3=I`$. The positive Fourier change of frame in takes these to the two coefficient transports. The index here counts internal clock positions.

Vary the two links on the left by $`I+tx`$ and $`I+tz`$. The relative first variation of the reverse product $`BA`$ is $`r=z+\beta x`$. Subtracting the two path orders, with their Weyl phase, gives the coefficient of the linearized curvature
``` math
\begin{equation}
 N=(\alpha-I)z-(\beta-I)x=(I-C)x+(\alpha-I)r.
 \label{eq:return-split}
\end{equation}
```
This is also the degree-two entry of the first variation of the connection square on the unit. Its vanishing is equivalent to vanishing of that linearized square in the finite calculus .

<span style="color: ink">**Why a condition is needed.**</span> For a common infinitesimal change of frame generated by $`v`$, the pair $`((\alpha-I)v,(\beta-I)v)`$ has $`N=0`$ and $`r=Cv-v`$. For $`(u,-\beta u)`$ the answers are $`N=u-Cu`$ and $`r=0`$. Adding the pairs gives both effects at once. Curvature loses the frame component. The particle comparison is also unchanged when the links, preparation and detector are rotated together. A test of *relative* motion must therefore specify its reference.

For example, take $`u=v=i\,\operatorname{diag}(2,-1,-1)`$ here. Both variations respect unitary tangency and extend to the inverse links. Their sum has nonzero $`N`$ and nonzero $`r`$. Requiring $`r=0`$ in advance would remove a possibility that the bare clock allows. We next ask what two particle comparisons can remove.

<span style="color: ink">**How to recognize an answer.**</span> There are two distinct questions. Which coefficients have zero curvature? Given a displaced coefficient, which of those flat coefficients is closest to it? Even a known kernel generally admits many projections onto it. An answer to the second question should specify a metric and explain whether the choice matters. For the finite clock one can test both statements with the same operator. In particular, the squared curvature will determine the squared distance to the retained state.

The distinction also matters for the fixed-point papers. A projector can be supplied as part of the data of a projected time step. Here we ask where such a projector could come from in one specific application. The test below concerns the internal coefficient alone. It uses no spatial hypersurface or dimension to choose the retained states.

## Two readings of the same interaction

The two matrices of the fixed particle response are
``` math
R=\begin{pmatrix}0&0&1\\1&1&0\\0&0&1\end{pmatrix},
 \qquad S=\operatorname{diag}(0,-\omega^2,-\omega).
```
Write $`T_M(y)=(My+yM)/2`$. Use weights $`a,b`$ for the phase and shift rows in the quadratic comparison
``` math
E(y)=\tfrac12\left(a\|T_{R^\dagger}y\|^2+
                         b\|T_{S^\dagger}y\|^2\right).
```
The usual positive comparison takes nonnegative weights. The identities below allow any real $`a,b`$ with $`(a,b)\ne(0,0)`$. The derivative of $`E`$ at the identity is $`y\mapsto\langle k,y\rangle`$, where direct multiplication gives
``` math
k=\begin{pmatrix}
 a&a/2&a/2\\a/2&3a/2+b&0\\a/2&0&3a/2+b
 \end{pmatrix}.
```
Take $`k_0=k,\ k_1=Ck`$. The second reading uses the same interaction with input $`C^{-1}y`$. No independent second coupling enters.

<span style="color: ink">**A scalar test.**</span> Compare each response with its own image under relative transport and add the two real overlaps. For a unitary $`g`$ this gives
``` math
\begin{align}
 H(g)&=\sum_{j=0}^1\langle k_j,\operatorname{Ad}_g k_j\rangle,
 \nonumber\\
 2\bigl(H(I)-H(g)\bigr)&=\sum_{j=0}^1
                  \|\operatorname{Ad}_g k_j-k_j\|^2 .
 \label{eq:ceiling}
\end{align}
```
The ceiling is reached precisely when both matrices commute with $`g`$. For skew $`r`$ let $`D_r y=[r,y]`$. It is skew-adjoint for the displayed real pairing. Along $`g(t)=\exp(tr)`$, the two derivatives of the overlap at zero are
``` math
\begin{equation}
 H'(0)=0,\qquad
 H''(0)=\sum_{j=0}^1\langle k_j,D_r^2 k_j\rangle
       =-\sum_{j=0}^1\|[r,k_j]\|^2 .
 \label{eq:overlap-jet}
\end{equation}
```
Here the primes mean derivatives along this curve. Lean checks the linear and quadratic coefficients using $`D_r`$ directly. Even a motion that changes both readings passes the first derivative test. The second derivative vanishes precisely when both centre response functionals are unchanged to first order on every test input. Equality of a single sampled value of each functional would be a weaker condition.

<span style="color: ink">**What is compared.**</span> For a specified relative return, the two scalar inputs to <a href="#eq:ceiling" data-reference-type="eqref" data-reference="eq:ceiling">[eq:ceiling]</a> use the preparations $`k_0,k_1`$ themselves. The reference value is $`H(I)=4a^2+4(3a/2+b)^2`$. A loss in one overlap cannot be compensated by a gain in the other, because each loss is a squared distance divided by two. This explains why saturation of one sum can test two entire functionals. The construction requires access to the two matched preparations and the chosen real pairing. It does not identify a laboratory protocol.

## What the second clock position removes

Suppose $`H''(0)=0`$. Set $`s=a/2`$, $`v=3a/2+b`$. Then
``` math
k_1=\begin{pmatrix}
 v&\omega s&0\\\omega^2s&a&\omega s\\0&\omega^2s&v
 \end{pmatrix}.
```
If $`a\ne0`$, the lower right block of $`[r,k_0]=0`$ gives $`r_{10}=r_{01}=r_{02}=r_{20}`$, using indices $`0,1,2`$. The $`00`$ entry of $`[r,k_1]=0`$ then gives $`s(\omega^2-\omega)r_{01}=0`$. Its $`02`$ and $`20`$ entries kill $`r_{12},r_{21}`$. The two remaining off-diagonal equations from $`k_0`$ equate the three diagonal entries of $`r`$. Thus the residual motion is scalar. If this motion also has zero clock mean, it vanishes. The calculation did not use the value or sign of $`b`$.

If $`a=0`$, the two matrices are $`b\operatorname{diag}(0,1,1)`$ and $`b\operatorname{diag}(1,0,1)`$. Their common commutant consists of diagonal matrices. For instance $`i\operatorname{diag}(2,-1,-1)`$ is invisible to both and has zero clock mean. It is nonzero. Nevertheless every such residual commutes with $`A`$. Thus in *both* cases $`\alpha r=r`$, precisely the condition that removes the last term of <a href="#eq:return-split" data-reference-type="eqref" data-reference="eq:return-split">[eq:return-split]</a>.

<span style="color: ink">**One clock position can fail.**</span> With $`a=1,b=0`$, let $`r`$ be $`i`$ times the matrix with zeros on the diagonal and ones elsewhere. The row and column sums of $`k_0`$ are all 2, so $`r`$ commutes with $`k_0`$. It has zero clock mean and fails to commute with $`A`$ and $`k_1`$. This exhibits what the second comparison detects.

<span style="color: ink">**Finite and infinitesimal statements.**</span> For finite left factors $`m,l`$ the relative reverse product is $`g=l\beta(m)`$. When $`m`$ is invertible, exact Weyl flatness is equivalent to $`m\alpha(g)=gC(m)`$. For $`a\ne0`$, if $`g`$ is unitary and the ceiling in <a href="#eq:ceiling" data-reference-type="eqref" data-reference="eq:ceiling">[eq:ceiling]</a> is reached, the same two commutators force $`g`$ scalar. Flatness then means $`C(m)=m`$. The shift-only case leaves a diagonal $`g`$ which need not commute with $`m`$. The weaker condition suffices at first order.

<span style="color: ink">**Why clock period alone is insufficient.**</span> In the reduced continuation of the two frozen rows take
``` math
S(A)=(I+A^2-2A)/3,\qquad
 R(A,B)=(2I+2B-A^2-A-\omega^2BA^2-\omega BA)/3 .
```
Keep $`A`$ fixed and replace only $`Be_1=e_2`$ by $`B_d e_1=d e_2`$, where $`|d|=1`$. Both matrices retain their reference values. Yet $`(B_dA)^3=dI`$, even though conjugation by $`B_dA`$ still has cube equal to the identity. This phase distinguishes preservation of the order of the clock from preservation of its action on the response.

There is an independent cost check. Write $`C_d=\operatorname{Ad}_{B_d A}`$, $`K=4T_R T_{R^\dagger}I`$ and $`J_d=(I+C_d+C_d^2)K`$. Recomputing the three inputs gives
``` math
2E(J_d)-2E(J_1)=3a|d-1|^2 .
```
A positive $`a`$ favours $`d=1`$ in this comparison. Unequal exposure can change that preference. Neither this cost nor the equality of the frozen rows establishes saturation of <a href="#eq:ceiling" data-reference-type="eqref" data-reference="eq:ceiling">[eq:ceiling]</a> in the interacting action.

## The projection determined by curvature

<span style="color: ink">**Conditional finite result.**</span> Take a real-linear response $`x\mapsto(x,z(x))`$ for which the relative generator $`r(x)`$ is skew and the second derivative in <a href="#eq:overlap-jet" data-reference-type="eqref" data-reference="eq:overlap-jet">[eq:overlap-jet]</a> vanishes for every input. Then $`N x=x-Cx`$. Let $`G`$ be any positive definite real symmetric pairing preserved by $`C`$. With the adjoint taken in that pairing, we obtain
``` math
\begin{equation}
 \boxed{\quad P=I-\tfrac13 N^{*_{G}}N
          =\tfrac13(I+C+C^2).\quad}
 \label{eq:no-fit-projection}
\end{equation}
```
Indeed $`C^{*_{G}}=C^{-1}=C^2`$, so $`N^{*_{G}}N=2I-C-C^2`$. The clock average is idempotent and self-adjoint. Its range is $`\ker N=\operatorname{Fix}(C)`$. Consequently $`Px`$ is the unique nearest flat coefficient to $`x`$ in every such metric. Equivalently,
``` math
G(Nx,Ny)=3G(x,y-Py),\qquad
 \|Nx\|_G^2=3\|x-Px\|_G^2 .
```
This determines the coefficient $`1/3`$ without adjusting a weight to a desired output. The same operator works for every nonzero pair of particle weights satisfying the test. The pairing $`G`$ is an independent kinetic comparison. We have not assumed the particle quadratic form itself is invariant.

For the first sheet $`x=E_{00}`$, the other two clock positions are $`E_{11},E_{22}`$. Thus $`Px=I/3`$, and in the unnormalized trace metric the squared curvature is 2 while the squared distance to this mean is $`2/3`$. A nonzero link response survives. The choice $`z=-\beta x`$ passes the test for every $`x`$, and the skew contrast $`i\operatorname{diag}(2,-1,-1)`$ has nonzero curvature. By contrast, holding both full particle matrices fixed to first order in the reduced continuation of eliminates every discarded unitary link variation in that frame.

<span style="color: ink">**A check on the remaining force.**</span> Selecting the phase and varying the state are separate operations. At $`J_d`$, allow an independent state variation in the original direction $`w=\operatorname{diag}(2,-1,-1)`$. For every unit $`d`$ the derivative of $`E`$ in this direction is
``` math
\left.\frac{d}{ds}E(J_d+s w)\right|_{s=0}
     =-\frac{33}{2}a-32b .
```
For nonnegative weights with at least one positive entry, stationarity would require an opposite contribution from the other terms of the action or a constraint on this variation. The projection formula alone provides neither.

<span style="color: ink">**Physical boundary.**</span> The missing implication is that the interacting action preserves the matched responses on the physical variations, or enforces $`\alpha r=r`$ by another mechanism. Stationarity of the overlap alone supplies no such implication. For a normalized coherence condition one must also identify which physical displacement supplies $`x`$. The result identifies a finite projector for the fixed-point programme. It supplies neither a proof of equilibrium for a time step nor a count of spatial dimensions.

# What a phase mark leaves behind

An output bit can remain unchanged while the state used at the next operation continues to move. Here we compare three objects: the two amplitudes needed to propagate a projected state, the two earlier probe directions, and the complete record of norm emitted during a repair. They have different definitions. None is added to the particle spectrum.

## Two amplitudes suffice for the exact return

Work on one phase pair of the 864-dimensional response, in ordinary Hilbert–Schmidt coordinates. Use matrix units with indices $`0,1,2`$, and regard matrices as columns when forming projections. Write
``` math
R=I_3-E_{00}+E_{10}+E_{02},\quad A X=(RX+XR)/2,\quad
 D=\begin{pmatrix}0&A^*\\ A&0\end{pmatrix},\qquad H=D^2 .
```
Let $`k=(E_{00}-E_{01}-E_{20}+E_{21})/2`$, $`h=k^{\mathsf T}`$ and $`K=\operatorname{diag}(hh^*,kk^*)`$. This is the projection onto $`\ker D`$, not the scalar centre. Let $`m`$ multiply by $`E_{00}`$ on the left or on the right, using the same side on both grades. Put $`Z=2m-I`$. For orthogonal output marks $`p,q`$, define the complete coherent capture
``` math
W_c v=mv\otimes p+(I-m)v\otimes q
      =(v\otimes e_+ +Zv\otimes e_-)/\sqrt2,\qquad
 e_\pm=(p\pm q)/\sqrt2 .
```
The two descriptions are equivalent as amplitudes. Replacing the record by a classical choice between $`p`$ and $`q`$ is a further operation.

Set $`K'=ZKZ`$, $`C=I-K-K'`$, $`F=CDC`$, $`N=K'DC`$ and $`H_d=CHC`$. The ranks of $`K,K',C`$ are $`2,2,14`$. For either multiplication side, direct multiplication gives
``` math
KK'=K'DK'=0,\quad K'HK'=K'/2,\quad
 NN^*=K'/2,\qquad H_d=F^2+N^*N .
```
Thus compressing the square and squaring the compression differ. Use the finite single-charge law with no extra harmonic rotation, $`v'=(-i\nu D-\beta H)v`$, where $`\nu`$ is real and $`\beta\ge0`$. For $`x=Cv`$, $`y=K'v`$, $`L_0=i\nu I+\beta F`$ on $`C`$, one obtains
``` math
x'=(-i\nu F-\beta H_d)x-L_0N^*y,\qquad
 y'=-NL_0x-\beta y/2 .
```
The harmonic component is constant on the gap. Solving for $`y`$ gives
``` math
\begin{aligned}
 x'(t)={}&(-i\nu F-\beta H_d)x(t)
          -e^{-\beta t/2}L_0N^*y(0)\\
 &+L_0N^*NL_0\int_0^t e^{-\beta(t-s)/2}x(s)\,ds .
 \end{aligned}
```
The rightmost $`L_0`$ is not an adjoint. The return is negative for unit reversible motion and positive for pure damping; neither sign creates norm. Indeed $`(\|v\|^2)'=-2\beta\|Dv\|^2`$.

On $`C`$, $`F`$ has rank 14 by elimination in the displayed matrices. Hence $`L_0`$ is invertible there unless both parameters vanish. The kernel at zero has rank two. It factors through the auxiliary state of any finite linear time-independent realization of this regular convolution, so at least two complex coordinates are necessary. The original $`y`$ attains the bound. Even at $`y(0)=0`$ the second derivative of the compressed propagator differs from the square of its first derivative by $`L_0N^*NL_0`$. An autonomous constant generator on $`C`$ therefore fails for the full input space. This minimality does not count physical particles or rule out a smaller model for one particular reading.

## A moving harmonic reading and the absence of exact return

For a reversible gap put $`V(t)=e^{-itD}`$ and $`K'_t=VK'V^*`$. A joint projection $`J`$ on system and pointer must give $`K`$ on ready states and intertwine capture: $`JW_r=W_r K`$, $`JW_c=W_c K`$, with $`W_r v=v\otimes r`$ for a third orthogonal pointer $`r`$. Test whether a system frame $`U(t)`$, starting at the identity, can carry this same joint reading as $`V`$ does. With identities on idle factors suppressed, existence of one such $`J`$ for the path is equivalent to
``` math
\begin{equation}
\label{eq:history-path}
 UKU^*=K,\qquad UK'U^*=K'_t .
\end{equation}
```
Indeed $`UJU^*=VJV^*`$ implies $`S=U^*V`$ commutes with $`J`$. Compression to ready and clicked inputs implies that $`K`$ commutes with $`S`$ and $`(S+ZSZ)/2`$, hence $`[S,K']=0`$. Conversely use $`J=K\otimes s_+ + K'\otimes s_-`$, where $`s_+`$ projects onto $`r,e_+`$ and $`s_-`$ onto $`e_-`$. This proves sufficiency without postulating a classical charge attached to each bit.

To see why a fixed reference fails, let $`W`$ interchange indices 1 and 2 simultaneously on both matrix indices. The two isometries $`w\mapsto(w,\pm Ww)/\sqrt2`$ give blocks $`\pm T/2`$, $`T=2WA`$ real symmetric. Write $`z`$ for $`Z`$ on one grade and $`b=zh`$. Direct expansion gives
``` math
\det(\lambda I-T)=\lambda(\lambda^3+2\lambda^2-2\lambda-2)
 (\lambda^5-2\lambda^4-10\lambda^3+18\lambda^2+22\lambda-32).
```
The eight columns $`T^j b`$ for $`0\le j<8`$ span $`h^\perp`$ on either attachment, as do the eight columns $`T^{2j} b`$ (exact ranks in ). Return of the line of $`b`$ requires all eight nonzero eigenvalues to have equal phases. For $`t\ne0`$ they would lie in one translate of $`(4\pi/t)\mathbb Z`$. The cubic and quintic means are $`-2/3`$ and $`2/5`$, so their nonzero rational difference would force $`4\pi/t`$ rational. Either mean then makes all roots rational, impossible already for the cubic. Consequently $`K'_t=K'_s`$ only for $`t=s`$. This does not exclude arbitrarily close returns.

For successive fresh pointers the same construction takes a current projection $`J_0`$ to
``` math
J_0\otimes s_+ +(ZJ_0Z)\otimes s_- .
```
Conjugate by $`V`$ between captures, acting trivially on earlier pointers. Starting at $`K`$, the four two-capture blocks in order $`++,+-,-+,--`$ are $`K,K',K'_t,ZK'_tZ`$. After a nonzero gap even the two equal-parity pairs differ. Thus these coherent readings carry more than parity. The comparison of a moving detector with a passive change of frame is made in the companion recursive-cost calculation .

# What reaches the relaxing geometry

Take $`\beta>0`$ and $`T_t=\exp[(-i\nu D-\beta H)t]`$. With $`f(t)=\sqrt{2\beta}\,D T_t v`$ one has
``` math
\|T_tv\|^2+\int_0^t\|f(s)\|^2\,ds=\|v\|^2 .
```
This choice of output uses the signed $`D`$ in the given frame. A further isometry on the output would leave the balance intact but could alter its distribution among fixed probes. Write $`P`$ for the scalar centre, $`Q=I-P`$, and $`j=Qf`$. The inverse calculation in gives $`\|f\|^2=j^*Mj`$ with $`M=Q+\alpha^{-1}QKQ`$ on $`Q`$, $`\alpha=1/12`$ on phase and $`1/3`$ on shift slots. The full multiplicities of weights $`12,3,1`$ are $`48,48,672`$ respectively. This is a metric for the specified output.

## Initial power and the integrated fraction

On a unit phase harmonic input $`\psi`$, take $`v=W_c\psi`$. The symmetric branch is stationary; the other is orthogonal to $`K`$. Thus the loss is
``` math
\ell(t)=\tfrac12(1-\|T_t Z\psi\|^2)=\beta t/2+O(t^2),
 \qquad \ell(\infty)=1/2 .
```
Let $`\Pi`$ project on each grade onto the complex span of the two matrices
``` math
B(w)=\tfrac12\begin{pmatrix}0&-w&\bar w\\-\bar w&0&0\\w&0&0\end{pmatrix},
 \qquad w=1,i .
```
These are the earlier hidden probes, not $`K'`$. For the Weyl bands $`L=3P_3+6P_6`$ the squared norms of $`DZ\psi`$ under $`I,P,P_3,P_6,\Pi`$ are respectively $`1/2,0,1/6,1/3,1/8`$ by substitution. Since $`P_6\Pi=\Pi`$ the last amount is already included. The probes receive one quarter of the initial power. In the shift control the harmonic matrix $`E_{00}`$ is fixed by the mark, so the loss is zero and there is no fraction.

For $`x=(\nu/\beta)^2`$ put
``` math
n(x)=128x^3+632x^2+645x+115,\qquad
 d(x)=592x^3+2800x^2+2804x+529 .
```
The fraction of the *lost half* received by the probes is
``` math
\frac{\int_0^\infty\|\Pi f(t)\|^2\,dt}{\ell(\infty)}
 =\frac{2n(x)}{d(x)}\ \in\ (16/37,\,0.45248).
```
It is $`10/23`$ for pure heat and $`608/1345`$ at equal speeds. The large-ratio limit is taken after complete damping, not at $`\beta=0`$.

For a direct computation in either mirror block use the orthonormal columns $`(E_{02}-E_{10},E_{01}-E_{20},E_{11}-E_{22})/\sqrt2`$. They span an invariant space on which
``` math
T_3=\begin{pmatrix}0&1&0\\1&0&-1\\0&-1&-2\end{pmatrix},
 \qquad \Pi_3=\operatorname{diag}(1,1,0).
```
The reflected vector projects to $`\pm e_1/\sqrt2`$ in these coordinates, with $`e_1`$ the first unit column. The pointer and this projection give a factor $`1/4`$ in squared amplitude. The two mirror signs give conjugate motions on this real column. With time $`\beta t/4`$, write $`G=T_3^2+2i(\nu/\beta)T_3`$. The integrated Gram solves
``` math
G^*Y+YG=2T_3\Pi_3 T_3 .
```
It is unique since $`T_3^2>0`$. Elimination gives $`Y_{11}=4n/d`$. The lower bound follows from $`74n-16d=1968x^2+2866x+46`$; $`45248d-200000n`$ is positive at zero and has no positive real root by Sturm division. The exact replay checks the matrix equation and root count. Since $`\Pi`$ is orthogonal to $`K`$ and $`P`$, its $`M`$ weight is one. This fraction concerns a specified amplitude write, not the abundance of an invisible material component.

## What the field itself retains

If the same input drives $`a'=-La+j`$ on $`Q`$ from zero, the minimum integrated cost of a past reaching $`a`$ is $`\mathcal S(a)=a^*A_s a`$ with $`A_s=X^{-1}`$ and $`LX+XL=M^{-1}`$ . In the two bands $`P_rXP_s=P_r M^{-1}P_s/(r+s)`$. Substituting these blocks gives $`\Pi A_s=12\Pi`$ and, for the clicked input above,
``` math
\mathcal S(a(t))=\tfrac{761}{136}\beta t^2+O(t^3),\qquad
 \mathcal S(\Pi a(t))=\tfrac32\beta t^2+O(t^3).
```
In fact, for $`w=DZ\psi`$ the mixed matrix element is $`w^*P_3 A_s P_6 w=-81/17`$ for either attachment. Its conjugate also enters the real quadratic form. Independent penalties on the two bands would miss this term. Thus even a nonzero write does not immediately store all the norm lost at order $`t`$. The missing balance is the integrated squared remainder $`\|j-M^{-1}A_sa\|_M^2`$, not a second copy of the input. This tests a particular coupling to a relaxing field; the norm law alone does not impose that coupling.

# Can a record and a survivor carry separate readings?

Let $`U_t=T_tW_c`$ and $`R_t v=(\sqrt{2\beta}D T_sW_cv)_{0\le s\le t}`$. The map $`J_t=(U_t,R_t)`$ is an isometry into the survivor and time history. By the separate-reading criterion in , bounded positive readings in those two outputs can sum to the original harmonic weight for every input exactly when $`[U_t^*U_t,K]=0`$. Here $`E_t=e^{-2\beta t H}`$ gives
``` math
S_t=U_t^*U_t=(E_t+ZE_t Z)/2,\qquad
 [S_t,K]=0\quad\Longleftrightarrow\quad [E_t,K']=0 .
```
For every finite $`t>0`$ the exponential is injective on the real spectrum. Yet $`K'H(I-K')HK'=3K'/16`$, from $`K'H^2K'=7K'/16`$. No such split exists at any finite positive delay. The coherent decoder $`KJ_t^*`$ still recovers the amplitude. Neither conclusion contradicts constancy of the isolated harmonic component on a gap.

At complete relaxation $`T_\infty=K`$ and $`S_\infty=(K+K')/2`$. With fresh captures and complete gaps, $`KmK=K/2`$ implies the survivor effect after $`n\ge1`$ captures is $`2^{-n}(K+K')`$. Each successive loss effect is the difference of consecutive survivor effects, starting from the identity. All commute with $`K`$. With coherent time histories the survivor and archive can now be credited with $`2^{-n}`$ and $`1-2^{-n}`$ of the initial harmonic weight. This is a limit at each step, not a physical half-life.

For finite predetermined gaps let $`b_i=\beta_i t_i`$, and let $`\lambda_+,\lambda_{\max}`$ be the least positive and largest eigenvalues of $`H`$. Bounding $`E_i`$ above by $`K+e^{-2\lambda_+b_i}(I-K)`$ and using $`KK'=0`$ gives
``` math
e^{-2\lambda_{\max}b_i}I\le S_i\le
 \tfrac12(1+e^{-2\lambda_+b_i})I ,
```
where $`S_i`$ denotes the single-step effect. Iterating these bounds with identity on all prior pointers shows that the survivor vanishes on every input exactly when $`\sum_i b_i=\infty`$. Indeed $`1-e^{-2\lambda_+ b}`$ is bounded below by a positive multiple of $`\min(b,1)`$, while the lower product is positive for finite sum. In the divergent case the entire coherent loss history is an isometric image of the incident state.

<span style="color: ink">**A two-capture check.**</span> After a complete first gap, compare the symmetric amplitude of the first pointer and the antisymmetric amplitude of the second. The immediate unscaled residual is $`\Pi DZKv/2`$, of squared norm $`\|Kv\|^2/32`$ by the initial calculation. This is a calibrated comparison, not a unit-efficiency recovery. In the first grade the two inputs $`(E_{00}\pm E_{12})/\sqrt2`$ have initial weights $`1/2`$ and zero. Dephasing the first $`p,q`$ marks produces identical density matrices, since only their relative sign differs. No later operation on those dephased data can recover this distinction. An irreversible classical record can coexist with continued motion without guaranteeing access to the phase history that this comparison needs.

# Can an internal frequency be a generation?

<span style="color: ink">**Two questions about the same construction.**</span> Section <a href="#sec:history-flux" data-reference-type="ref" data-reference="sec:history-flux">17</a> identifies a place where amplitudes can be stored. To identify an amplitude with a particle requires more. The same external states must give the masses and carry the weak generators. Here we test this requirement without deriving any mass from the measured spectrum a second time.

Work in ordinary Hilbert–Schmidt units, $`j=I/\sqrt3`$. With $`h=E_{00}`$, write the marked links in their Fourier frame as
``` math
R=I-h+E_{10}+E_{02},\quad S=\operatorname{diag}(0,-\bar\omega,-\omega),
 \qquad T_M v=(Mv+vM)/2,\quad \omega=e^{2\pi i/3}.
```
Let $`A=T_RT_R^\dagger`$, $`B=T_ST_S^\dagger`$ on the weak slots. In this section $`A,B`$ denote squares, not signed generators. Test the singlet-to-weak links $`a_fT_M\otimes Y_f`$, with $`R`$ for $`u,e`$ and $`S`$ for $`d,\nu_D`$. The $`Y_f`$ are the supplied profile. Allowing even an arbitrary positive $`a_f`$ per species makes the exclusion stronger. No calibration is fitted here.

## Which transitions are counted?

For $`A`$ the squared-mass polynomial is
``` math
p(x)=\frac{x}{1024}(16x^3-32x^2+12x-1)
 (64x^5-384x^4+864x^3-892x^2+409x-64).
```
The centre sees zero and the five simple quintic roots. These six bands really can interact in a specified signed perturbation. For example, vary the cycling radius with $`R'=E_{10}+E_{02}`$, and set $`G=A'`$. On the centre cyclic space take $`U=[e,Ae,\ldots,A^5e]`$ with $`e=I`$ vectorized. Start with $`M_0=AG-GA`$ and set $`M_{n+1}=AM_n+M_n A`$. Stack the strict upper triangles of $`U^tM_nU`$ in lexicographic order for $`0\leq n<15`$. The determinant is 9 modulo 101. This tests an exact rational determinant. In an eigenbasis the entries are $`(x_i-x_j)(x_i+x_j)^n G_{ij}`$. A missing pair would preclude full rank. Thus all fifteen distinct pairs have nonzero entries, ten between massive bands. The calculation does not assign them to fifteen particle processes.

Indeed the charged family singular values have successive ratios above 16, whereas the positive square roots of both sheet spectra are between 0.34 and 1.4. The three charged masses in any species therefore require one pole per family, in the original order. Exact ratio matching requires the same internal multiplier in all three families of that species. In their singular bases the derivative $`T'_M\otimes Y_f`$ connects internal modes of one family only. None of the fifteen pairs becomes a transition between the retained generations. This is compatible with the neutral radial derivative $`\delta u\,Y_f`$ of the single weak doublet.

## A bound independent of the mixing angles

For an up eigenline of $`A`$ let $`r_\alpha`$ be a unit sheet vector. For the down state of family $`j'`$ choose any unit $`s_{j'}`$ in its massive $`B`$ eigenspace. The projections $`D_1,D_{1/4}`$ select the last two diagonal entries and all six off-diagonals, respectively. For the minimal weak generator, the identity on the sheet, the normalized squared row strength satisfies
``` math
\sum_{j'} |V_{ij'}|^2|\langle s_{j'},r_\alpha\rangle|^2
 \leq\max_{\beta\ {\rm allowed}}\|D_\beta r_\alpha\|^2 .
```
Here $`V=U_u^\dagger U_d`$ is the product of the two left mass rotations. Its own row strength is one. The bound follows from orthogonal projection; it needs no choice of mixing angles.

<div class="center">

| Allowed massive poles on both legs | Strict upper bound |
|:-----------------------------------|-------------------:|
| Visible from the centre            |       $`0.363501`$ |
| Including the invisible ones       |       $`0.969643`$ |

</div>

For replication, evaluate $`\operatorname{tr}(D_\beta\operatorname{adj}(xI-A))/p'(x)`$ at each positive root. The same formula with $`jj^\dagger`$ tests visibility. The first row allows only $`\beta=1`$ on the shift side. Rational isolating intervals and bounds on the Taylor remainders give the two strict inequalities . These are generator strengths, not measured branching fractions. The lost strength goes to other states of the upper theory.

<span style="color: ink">**Why elimination does not rescale the answer.**</span> At a real external energy with an invertible discarded block, write $`F=E-\mathcal H`$, let $`P`$ retain the centre, $`N=I-P`$ and $`L=P-(NFN|_N)^{-1}NFP`$. Then $`NFL=0`$ and the derivative of $`L^\dagger F L`$ with respect to energy is $`L^\dagger L`$. Terms differentiating the lift vanish by the discarded equations. The same calculation between two external legs gives the vertex $`L_d^\dagger V_{\rm full}L_u`$. With the derivative norm on each leg this is the full normalized matrix element, not a rescaling of the centre to unit Euclidean norm. The bound in the full space does not require a regular inverse. It concerns a separable pole identification with a minimal current; a different induced current would itself have to be derived.

# How can a common profile move?

<span style="color: ink">**Current saturation.**</span> Consider preparations rather than mass eigenvectors. Prepare the two weak partners by separately applying spectral functions of $`A,B`$ to $`j`$ and normalizing. Preserving a unit charged matrix element requires the two vectors to coincide up to phase. The shift cyclic space has orthonormal columns
``` math
F=(h,(I-h)/\sqrt2).
```
Both columns lie in the phase cyclic space: adjoining them to $`U`$ leaves its rank six. Thus the common positive profiles are exactly
``` math
v(r)=\operatorname{diag}(\sqrt{3-2r},\sqrt r,\sqrt r)/\sqrt3,
 \qquad 0<r<3/2 .
```
This reduces the earlier moving-profile example to its zero-angle branch under the individual spectral preparation hypothesis. Products that switch between the two operators need not obey that hypothesis. Gauge symmetry alone allows more general common vectors.

## The same plane detects the order of repairs

Let $`\mathcal L`$ be the original Weyl Laplacian on one sheet matrix, $`Q=FF^\dagger`$, and $`D_o=[\mathcal L,B]`$. Then
``` math
\boxed{\quad Q=-D_o^2/2,\qquad
 v'(1)=D_o j/2,\qquad P_C Q=jj^\dagger .\quad}
```
Here $`P_C`$ denotes the clock average of Section <a href="#sec:projection" data-reference-type="ref" data-reference="sec:projection">15</a>, not the projection onto the common plane. To verify the first identity, on off-diagonals $`B=I/4`$ and the Laplacian preserves that subspace. The diagonal difference $`E_{11}-E_{22}`$ is a common eigenvector. On the remaining plane the two matrices are
``` math
F^\dagger\mathcal L F=
 \begin{pmatrix}2&-\sqrt2\\-\sqrt2&1\end{pmatrix},\qquad
 F^\dagger BF=\operatorname{diag}(0,1).
```
Their commutator squares to $`-2I`$. Acting on the centre gives $`D_o j=-(3h-I)/\sqrt3`$, twice the tangent. The clock cycles the diagonal entries, proving the last equality.

Thus a weak-compatible profile can carry precisely the direction that distinguishes the two orders at the centre. Averaging the profile first kills that tangent. This does not make the generator of a difference between two ordered products a canonical momentum. Nor does the coefficient test in Section <a href="#sec:projection" data-reference-type="ref" data-reference="sec:projection">15</a> instruct us to average the physical state.

<span style="color: ink">**A force normal to the allowed plane.**</span> Multiplication in this frame gives
``` math
F^\dagger AF=M=\begin{pmatrix}1/2&\sqrt2/4\\\sqrt2/4&5/4\end{pmatrix},
 \quad F^\dagger A(I-FF^\dagger)AF=M/4,\quad
 F^\dagger B F=\operatorname{diag}(0,1).
```
Since $`\det M=1/2`$, the phase square has a nonzero normal component everywhere on the unit plane. The shift square preserves it. For independently normalized $`e^{-sa A}j`$ and $`e^{-sb B}j`$, the loss of squared overlap is
``` math
s^2\left\{a^2/3+\tfrac29(a/2-b)^2\right\}+O(s^3).
```
This is the squared difference of the tangents perpendicular to j. Tuning the second rate cannot cancel the first term.

There is a useful check on a proposed drive. For the finite comparison $`E(v)=\tfrac12\langle v,(aA+bB)v\rangle`$,
``` math
\left.\frac{dE(v(r))}{dr}\right|_{1}=\frac{a+2b}{6},
 \qquad \|(I-Q)(aA+bB)j\|^2=a^2/3.
```
The shift term alone contributes exactly $`br/3`$ and stays in the plane. Adding a phase term changes the drive but requires a reaction outside the plane. No adjustment of the shift weight supplies it. In particular the projected slope alone does not give a closed law. These are comparison weights, not a derivation of the sign or magnitude of a physical fermionic source.

There is a finite test as well. Write $`P_x`$ for the phase spectral projection at a visible root and $`z_x=\langle h/\sqrt3,P_xj\rangle/\langle j,P_xj\rangle`$. Membership of $`f(A)j`$ in the common plane is equivalent to $`f(x)=a_0+b_0 z_x`$ on this support. The first three $`z_x`$, in order of increasing visible root, are $`1`$, a number below $`-3`$, and a number strictly between 0 and 1. Thus a real monotone f must be constant there. In contrast $`f(x)=1+(c-1)z_x`$ and $`g(0)=c,\ g(1)=1`$ give the same normalized profile with $`r=3/(c^2+2)`$ for $`c>0`$. This gives a preparation by interpolation, not an action selecting it.

## Which part can matter read?

For this comparison only, take the same real profile also on singlets. The weak current does not require that extension. For the embedding $`E_r=v(r)\otimes I`$ one has $`E_r^\dagger dE_r=0`$. Scale each signed letter in the marked short words by $`\rho`$, including reverse letters. The phase diagonal is $`(2-2\rho,2+\rho,2+\rho)/3`$. The shift diagonal starts with $`(1-\rho)/3`$ and its last two entries sum to $`(2+\rho)/3`$. The two expectation values divided by their respective seed coefficients $`2/3`$ and $`1/3`$ both equal
``` math
1+\rho(r-1).
```
This is a test of the stated continuation, not a proof that the harmonic data stay fixed under it. A radius change at fixed $`r=1`$ has no direct effect. A change of profile at that point does. If the readings enter only through the total weak field $`u_{\rm tot}=u[1+\rho(r-1)]`$, they preserve the family ratios. The kinetic pullback of a single radial term then has rank one. A second parametrization of the same amplitude is not a second propagating field.

## Return and a matter record

On this curve write $`r=(3/2)\sin^2\xi`$, $`\tan\xi_0=\sqrt2`$. In the ordinary metric $`\|dv\|^2=d\xi^2`$. The clock of Section <a href="#sec:projection" data-reference-type="ref" data-reference="sec:projection">15</a> cycles the diagonals. The half squared residual in its quadratic model therefore restricts to $`(3/2)\sin^2(\xi-\xi_0)`$. For negative gradient motion add a continuous nonnegative drive $`c(s)r`$. At $`r=1`$ the initial velocity is $`dr/ds=-2c(s)`$. A pulse positive on an interval decreases the profile below one. After switch-off at $`s_0`$,
``` math
\tan(\xi(s)-\xi_0)=\tan(\xi(s_0)-\xi_0)e^{-3(s-s_0)}.
```
This is an exact scalar return in repair time. It does not restore the full charge calibration of Section <a href="#sec:histories" data-reference-type="ref" data-reference="sec:histories">16</a>. At zero drive a system already at this minimum stays there. In particular, the positive drive cannot simply be inferred from a fermion mass derivative. If $`K`$ projects onto $`\ker D`$, then $`K(D^2)'K=0`$, whereas the cycling cost need not vanish there.

For an explicit conditional reading, fix $`u`$ and $`\rho=1`$, set $`s=\gamma t`$ with $`\gamma>0`$ and use a homogeneous pulse $`c(\gamma t)=\varepsilon C(t)`$ of compact support. The linear term $`r=1+\varepsilon R_1+O(\varepsilon^2)`$ obeys $`\dot R_1+3\gamma R_1=-2\gamma C(t)`$. At momentum magnitude k the flat one-family Hamiltonian $`k\sigma_1+mr(t)\sigma_3`$ gives a first-order phase relative to free motion
``` math
\Delta\varphi=\frac{2\varepsilon m^2}{3\sqrt{k^2+m^2}}
                   \int C(t)\,dt+O(\varepsilon^2).
```
Indeed the unperturbed positive-frequency expectation of $`\sigma_3`$ is $`m/\sqrt{k^2+m^2}`$; integrate the linear return equation with both endpoints zero. At rest the phase before reduction modulo $`2\pi`$ is exactly $`m\int(1-r)\,dt`$. A relative clock or a comparison path is required. The drive, normal reaction, physical time and energy exchange with the source have not been derived. Neither a new species nor a gravitational coupling follows.

# Can motion conceal a discarded interaction?

There are two ways to reduce a linear system. A restriction keeps a space on which the original equation closes. Elimination solves the other equations and substitutes the answer. A frequency-dependent inverse, or a new contact term, can survive elimination even when a literal restriction is impossible. The following test concerns the first operation only.

## Which part of transport can cancel?

Take differentiable isometries $`F(t)`$ into one positive kinetic space, $`P=FF^*`$, $`Q=1-P`$, and a Hermitian generator $`H`$. For $`i\partial_t U=HU`$, define $`G(t,s)=F(t)^*U(t,s)F(s)`$. The difference made by inserting all retained states at an intermediate time $`u`$ is exactly
``` math
G(t,s)-G(t,u)G(u,s)=F(t)^*U(t,u)Q(u)U(u,s)F(s).
```
In particular a comparison on weak states must still sum over the ordinary singlets at the cut. For smooth data the outgoing amplitude at a short interval $`\delta`$ is $`-i\delta B+O(\delta^2)`$, where $`B=Q(HF-i\dot F)`$. Consequently the norm deficit is $`\delta^2 B^*B+O(\delta^3)`$; the displayed difference at $`(t,u,s)=(u+\delta,u,u-\delta)`$ is $`-\delta^2 B^*B+O(\delta^3)`$. The opposite signs result from taking an adjoint in the first experiment and two successive steps in the second.

Let $`\Gamma`$ distinguish weak and singlet slots. Assume $`[P,\Gamma]=0`$ along the path and split $`H=H_e+H_o`$ into parts preserving and exchanging the grades. Put $`\nabla^e P=\dot P+i[H_e,P]`$. In a graded frame,
``` math
BF^*=QH_oP-iQ(\nabla^e P)P,\qquad
 \|B\|_{\rm HS}^2=\|QH_oP\|_{\rm HS}^2+
                         \tfrac12\|\nabla^e P\|_{\rm HS}^2 .
```
Indeed $`\dot P F=Q\dot F`$. The two terms change with opposite signs under conjugation by $`\Gamma`$, so are orthogonal. The derivative of a projector has only two mutually adjoint off-diagonal blocks. This gives the half. Motion respecting the grade cannot remove an odd defect. Another odd term could: the theorem tests the *total* odd generator.

The grade assumption has a useful sufficient test. Within a fixed particle type, separately from its conjugate, require the isometric compressions of the weak generators and hypercharge to be the original matrices. The weak $`t_3`$ weights attain the two endpoints $`\pm1/2`$; the right singlets attain the two extreme hypercharges $`y\pm1/2`$, with $`y`$ the doublet hypercharge. Extremal expectations force the images into the corresponding eigenspaces. A unitary charged matrix then forces the two weak multiplicity ranges to agree by equality in the projection norm. Thus $`P`$ preserves the grade and commutes with the weak group. This argument requires a fixed sector and a common kinetic normalization. The weak readings alone admit a false singlet, as explained in .

## How many coordinates must a restriction retain?

Fix one colour and family, ignoring the identical copies for the moment. On $`K=M_3(\mathbb C)`$ with the Hilbert–Schmidt norm use
``` math
\begin{gathered}
 j=I/\sqrt3,\quad R=I-E_{00}+E_{10}+E_{02},\quad
 S=\operatorname{diag}(0,-\bar\omega,-\omega),\\
 \omega=e^{2\pi i/3},\qquad T_M y=(My+yM)/2 .
 \end{gathered}
```
Write $`T=T_R,\ V=T_S,\ \widehat h=(-\bar h_2,\bar h_1)^t`$. For a unit weak column let
``` math
Y(h)=[\,h\otimes T\quad \widehat h\otimes V\,],\qquad
 D(h)=\begin{pmatrix}0&Y(h)\\Y(h)^*&0\end{pmatrix}.
```
The two arms are exchanged in the lepton block. These matrices describe the bare coefficient experiment, not the measured masses.

<span style="color: ink">**Two directions.**</span> A fixed linear subspace containing the centre $`j`$ in each of the two right slots and invariant under $`D(h),D(g)`$ for $`|h^*g|<1`$ contains the whole block. To see this, put $`v=Tj,w=Vj,A=TT^*,C=VV^*`$. The first images contain the full doublet over both $`v,w`$. On any such doublet, the left square has the two independent actions $`A,C`$ on the axes $`h,\widehat h`$. The second orientation then supplies both copies of each image. In row-major coordinates direct multiplication gives
``` math
\det[\,v,w,Av,Aw,Cv,A^2v,A^2w,ACv,CAv\,]=i/393216 .
```
Thus both weak slots contain $`K`$. The two adjoint images have rank eight and each misses its original centre, giving another nine dimensions per singlet. For the two coordinate axes the successive ranks through length six are $`2,6,10,16,22,30,36`$. With one fixed axis alone the same two seeds generate only 14 dimensions. This is a distinction between allowed operations, not a jump in the number of particle species.

If $`H_o=\gamma D(h)`$, with real $`\gamma\ne0`$, reduction by the weak group supplies both axes by conjugation at a *single* point. A no-loss restriction with the stated seeds therefore keeps 36 dimensions per block, or 864 for the independent copies of the 96-slot preparation including conjugates. Requiring only that the trace readings be onto, not that these seeds be present, gives the different minimum 528 of the joint commutant calculation . Neither count is a requirement on an effective theory obtained by elimination.

<span style="color: ink">**Size of the defect.**</span> For a projector of rank $`r`$ on one block containing the seeds and commuting with the weak group, one has
``` math
\|B\|_{\rm op}^2\ \ge\ 9\cdot10^{-11}(36-r)|\gamma|^2 .
```
Here is a short way to reproduce the bound. Form all words of lengths zero to six in the contractions $`D(e_1)/2,D(e_2)/2`$ applied to each seed. Write $`W`$ for the sum of the 254 column outer products. Its four diagonal blocks are $`L,L,C_1,C_2`$, with the other blocks zero. Begin with $`0,0,J,J`$, $`J=jj^*`$, and update six times by
``` math
L'=(TC_1T^*+VC_2V^*)/4,\quad C_1'=J+T^*LT/2,\quad
 C_2'=J+V^*LV/2 .
```
Inverting these nine-dimensional blocks gives $`\operatorname{tr}W^{-1}<6\,340\,000`$, checked over the quadratic field in . The odd part of $`BF^*`$ has operator norm at most $`\|B\|_{\rm op}`$ by taking the half-difference with its conjugate. Hence each normalized letter leaks at most $`\epsilon=\|B\|_{\rm op}/(2|\gamma|)`$. By induction a column of length $`k`$ leaks at most $`k\epsilon`$. This proves
``` math
(36-r)/\operatorname{tr}W^{-1}\ \le\ \operatorname{tr}(QW)
   \ \le\ 2\sum_{k=0}^6 2^k k^2\epsilon^2=6900\epsilon^2.
```
It is a worst-input estimate. It is not a predicted decay rate for a specified particle. If the grade itself moves without a compatible connection, the separation need not hold. For example $`P(t)=U(t,0)P(0)U(t,0)^*`$ gives zero leakage by construction.

# Two experiments on the same preparation

In what follows $`q,z>0`$ are Euclidean squared parameters, unrelated to the integer 79. Here $`P=1-vv^*`$ denotes the *complement* of a unit preparation $`v\in K`$, in both grades. For $`M=R,S`$ put
``` math
L_M=PT_MP,\quad A_M=L_M L_M^*,\quad
 W_M(y)=P(y+A_M)^{-1}P,\quad U_M(y)=W_M(y)T_M v .
```
These definitions use a fixed positive metric. For the amputated singlet input the other component is $`V_M=v-PT_M^*U_M`$: its retained amplitude is one, $`PU_M=U_M`$, and $`P(T_M V_M-yU_M)=0`$. Thus the weak field to be inserted is determined by the complement equation, not by a bare internal eigenvalue.

With $`O=\langle U_R(z),U_S(q)\rangle`$ compare
``` math
F=\tfrac12\operatorname{Re}(O^2),\qquad
  H=\langle U_S(q), W_R(z) U_S(q)\rangle.
```
The first is the real two-line Pauli exchange coefficient, with external spin and the common coupling stripped. The second is the one-line sequential response after subtraction of all ordinary retained intermediate states. Indeed for an invertible block propagator $`G`$ with invertible retained block, the subtracted complement is $`G_{22}-G_{21}G_{11}^{-1}G_{12}=((G^{-1})_{22})^{-1}`$. Solving there gives the displayed $`W_R`$. The outgoing parameter in the first experiment is the intermediate one in the second. Neither is an additional current on top of a saturated weak vertex. In a strictly minimal tree model with no complement the second residual vanishes, not the ordinary propagating amplitude.

## Can both first variations vanish?

Use $`v(t)=(j+tm)/\sqrt{1+t^2}`$, where $`m=(E_{01}+E_{10}+E_{02}+E_{20})/2`$. The preparation remains positive definite for $`|t|<\sqrt{2/3}`$. This motion tests a departure from the matched real column:
``` math
\left.\frac{d}{dt}\operatorname{Re}\operatorname{tr}(v(t)^2(R-2S))\right|_0
 =2/\sqrt3 .
```
It is not the evolution predicted by imposing that column at every time. Dots below mean the specified derivative at zero.

At $`z=1`$, $`\dot F=0`$ at $`q=2534393/10418228`$. At the same $`z`$, with $`D=9q^2+7q+1`$, one has
``` math
\dot H=-\frac{36\sqrt3(q+1)
 (1670034249q^2+1130974430q+137980581)}
 {2581216525(4q+1)D^2}<0 .
```
The inverse and variation at this slice are checked in the *WeakReturn* and *NeutralMotion* supplements . In the latter’s finite timing model a sum of these early variations with nonnegative constant weights and zero late derivatives vanishes precisely when every early weight is zero. Keeping the external state fixed need not give this answer.

<span style="color: ink">**A separation that survives averaging.**</span> For all $`q,z>0`$,
``` math
\dot F-c\dot H>0\qquad (1/2\le c\le6).
```
In particular a common positive average with nonzero weight cannot erase both. This version for arbitrary $`z`$ uses exact polynomial arithmetic, not a formalization of the entire calculation. Here are the operations needed to reproduce it. In a rotating frame use $`D_0=mI^*-Im^*`$ with $`I`$ vectorized, and $`\dot T_M=[T_M,D_0]/\sqrt3`$. Then $`P`$ is fixed. With $`u=U_S,\ a=U_R,\ w=W_R u`$, evaluate
``` math
\begin{split}
 \dot U_M&=W_M(\dot T_M j-\dot A_M U_M),\\
 \dot F&=\operatorname{Re}\{O(\langle\dot a,u\rangle+
                                      \langle a,\dot u\rangle)\},\\
 \dot H&=2\operatorname{Re}\langle\dot u,w\rangle-
                         \langle w,\dot A_R w\rangle .
 \end{split}
```
Put
``` math
\begin{split}
 C&=16z^3+32z^2+12z+1,\\
 G&=576z^5+2176z^4+2592z^3+1020z^2+137z+4 .
 \end{split}
```
Divide $`\dot F-c\dot H`$ by the positive factor $`18\sqrt3(q+1)/[(4q+1)D^2CG^3]`$. At $`c=1/2,6`$ the resulting polynomials have bidegree $`(2,16)`$, all 51 coefficients positive, with respective minima 5584 and 2328. To check without numerical inversion, use
``` math
\sqrt3D u=3[(3q+1)S-\operatorname{diag}(q+1,q,q)] .
```
For $`CG=\sum_{i=0}^8 n_i z^{8-i}`$, start $`W_{-1}=0`$ and set $`W_i=n_iP-A_RW_{i-1}`$, $`0\le i\le7`$, checking $`A_RW_7=n_8P`$. The numerator of $`W_R`$ over $`CG`$ is then $`\sum W_i z^{7-i}`$. Substitute in the three derivative formulas; linearity in $`c`$ completes the interval proof.

<span style="color: ink">**How different may the weights be?**</span> Write the normalized polynomial as $`f+c g=A_cq^2+B_cq+D_c`$. Use $`f_i,g_i`$ for the coefficients of $`q^i`$, and set
``` math
\alpha=\sup_{z>0:g_2>0} -f_2/g_2,\qquad
 \beta=\inf_{z>0:g_0<0} -f_0/g_0 .
```
Here $`\beta`$ is a real endpoint, not the global class. The exact certificate in gives
``` math
30.70788679977<\beta/\alpha<30.70788679979 .
```
For clarity, the following sign tests suffice to check the bound including its endpoints. In units of $`10^{-14}`$, take $`a_0=26120502588118`$, $`b_0=802105436629280`$, and increase each integer by one for the upper bounds $`a_1,b_1`$ in the same units. On the positive $`z`$ axis $`A_{a_1},D_{b_0}>0`$. At $`z=0.16112613156166`$ one has $`g_2>0,A_{a_0}<0`$; at $`z=0.02691134683699`$, $`g_0<0,D_{b_1}<0`$. At both $`a_i`$, $`D_c>0`$, $`B_c>0`$ up to $`z=1/6`$, and $`A_c,4A_cD_c-B_c^2>0`$ beyond. At both $`b_i`$, $`A_c,B_c>0`$. These univariate signs follow by testing an endpoint and counting real roots on each stated interval. Interpolate the positive quadratic forms above $`1/6`$ for the lower endpoint. Below $`1/6`$ use $`A_\alpha\ge0`$, and at the upper endpoint use $`D_\beta\ge0`$. The result is strict at every finite $`q>0`$ for $`c\in[\alpha,\beta]`$, the largest possible interval by the limits $`q\to\infty,0`$.

For a nonzero positive measure on the open quadrant and finite absolute integrals, compare $`\int\dot F\,d\mu`$ with $`\int\rho\dot H\,d\mu`$. If $`0<l\le\rho\le h`$ and $`h/l\le\beta/\alpha`$, apply the inequality at $`c=\alpha\rho/l`$. The readings cannot both vanish. Conversely the two slope ratios $`\dot F/\dot H`$ approach $`\alpha`$ with both slopes negative and $`\beta`$ with both positive, by the defining limits. Balance the charged readings with positive masses on these two points and multiply the neutral weight at the positive point by the positive point’s ratio divided by the negative point’s ratio. Both averages then vanish. For example $`(q,z)=(1/1000,27/1000)`$ and $`(1000,161/1000)`$ suffice with spread below 31. This proves sharpness for the stated comparison. Sign-changing contractions, disjoint supports, moving weights and coherent sums of amplitudes are not covered. The difference of the readings here is a test for a common zero, not a postulated term in the action.

## Reading motion within the matching condition

Instead of testing departure from the constraint, keep $`z`$ fixed and vary $`q`$ on identical preparations. Assume $`v`$ is positive definite Hermitian of unit norm, and more generally use $`H(q)=\langle U_S(q),K U_S(q)\rangle`$ with $`K`$ fixed and positive definite on $`v^\perp`$. This includes $`K=W_R(z)`$. An unknown constant gain and one positive input rescaling are allowed.

<span style="color: ink">**The number of rates.**</span> The rational continuation from real $`q`$ has exactly two distinct double poles if $`v`$ is diagonal, three if one unordered off-diagonal pair is present and four if at least two are present. To prove this, put $`T=T_S,\ b=PTv,\ D=TT^*`$. On $`v^\perp`$, $`PTP`$ is invertible: $`Tx=cv`$ forces $`c=0`$ in slot $`00`$, and the only null line $`E_{00}`$ is not orthogonal to $`v`$. The cyclic span of $`b`$ under $`A_S=PDP-bb^*`$ equals that under $`PDP`$, since their difference maps into the seed line. This dimension counts the distinct active rates by interpolation. For each spectral component $`b_\lambda\ne0`$ of $`A_S`$ the coefficient of $`(q+\lambda)^{-2}`$ in the continued partial fractions is $`b_\lambda^*K b_\lambda>0`$.

On the present bands $`d=0,1/4,1`$ of $`D`$ put $`w_d=\|v_d\|^2`$, $`\mu_d=\langle v_d,Tv_d\rangle/w_d`$. The extreme bands are always present. On a band orthogonal to its $`v_d`$ one direction contributes if $`Tv_d-\mu_d v_d\ne0`$. This happens always at 1, never at 0, and at $`1/4`$ exactly for at least two pairs: the three pair eigenvalues are $`(1\pm i\sqrt3)/4`$ and $`1/2`$. A missing band contributes no such direction. On the span of the $`v_d`$ orthogonal to $`v`$, the remaining eigenvalues satisfy $`\sum w_d/(d-\lambda)=0`$, one per gap. The overlap of $`\sum v_d/(d-\lambda)`$ with $`b`$ has positive real part in the first gap. In the upper gap of three bands that real part is
``` math
\frac{w_0}{2\lambda}+
 (\operatorname{Re}\mu_{1/4}-1/2)\frac{w_{1/4}}{1/4-\lambda}>0 .
```
This proves the count, even for arbitrarily small nonzero pairs. It does not bound the visibility of a small residue in noise.

<span style="color: ink">**A finite comparison.**</span> Ten distinct positive sample agreements with a positive two-rate model force diagonality. Six suffice for identity between two diagonal responses. Indeed, for counts $`n,m`$ and union size $`d`$, multiply the difference by one squared linear factor per distinct pole. The numerator has degree at most $`2d-2`$ by decay at infinity. If the pole lists intersect, $`d<n+m`$. Otherwise the numerator has opposite strict signs at the two sets of negative poles, hence at least one negative real root. In either case $`2(n+m)-2`$ distinct positive agreements imply identity, forcing equal pole sets. These are sufficient counts, not assertions of optimality.

<span style="color: ink">**Recovering the profile.**</span> On the diagonal let $`a=v_{00}^2`$, $`b_i=v_{ii}^2`$, $`i=1,2`$. The determinant of $`PTP`$ on the active two-plane is $`a`$, by the $`v,v`$ cofactor of $`\operatorname{diag}(0,S_1,S_2)`$. The two rates therefore have product $`a^2`$. Taking the trace of $`PDP-bb^*`$ on that plane gives sum $`(a^2+6a+1+3(b_1-b_2)^2)/4`$. The real-column condition $`\operatorname{Im}\operatorname{tr}(v^2S)=0`$ forces $`b_1=b_2=(1-a)/2`$. The sum divided by the square root of the product is then
``` math
R_*=(a+6+1/a)/4,\qquad
 a=u-\sqrt{u^2-1},\quad u=2R_*-3 .
```
The ratio decreases strictly on $`0<a<1`$, equals $`7/3`$ at the centre and is independent of gain and momentum units. It fixes the common factor $`3(1-a)/2`$. Without reality, $`a=1/2,\ b_1-b_2=\sqrt5/6`$ already gives the centre’s ratio.

For a direct reconstruction in the two-rate case solve for a quadratic numerator and a monic quartic denominator using seven samples. Cross multiplication has degree at most six; the two genuine double poles preclude cancellation. Check that the denominator is $`(q^2+T_1q+T_0)^2`$ with distinct negative roots, and use $`R_*=T_1/\sqrt{T_0}`$. If the input was $`kq`$, then $`k=a/\sqrt{T_0}`$. With the true phase inverse at $`z=1`$, an exact synthetic control recovers $`a=2/3,\ k=5/7`$ and a withheld eighth reading without supplying the test gain 13. This is a check on inversion, not an experimental fit. Positivity and the realization of the model must still be checked. A contact term or a $`q`$-dependent metric can change the count.

## What a charged onset could see

The calculation above reads a prepared state. A time-ordered transfer requires a different calibration. If early and late maps $`R_0,L_0`$ are known, respectively onto and injective, and the isolated coefficient is $`L_0 M R_0`$, a left and right inverse recover $`M`$. In the two-visit heat test in this is enough to recover both durations and the ordered phase ratios when the two harmonic lines are neither equal nor orthogonal. Rank alone is insufficient. An extra path between source and detector spoils the inversion. In particular the sequential subtraction, the two-line variation and this onset measurement cannot be substituted for each other. A conditional response to an imposed motion does not generate that motion, identify the clock, or prove that the required source survives the physical projection.

## Two family inputs, one matrix

There is a different use of the same normalized down and charged-lepton maps $`T_{3S}`$ and $`T_{3R/2}`$. The finite example in *Entanglement, Locality, and Measurement from Coherent Sector Dynamics*, section *One shared matrix before separation*, starts with independent family vectors and evolves both on $`j`$ in one common region. Write $`F_{mn}`$ for the matrix averaged over all orders of $`m`$ down and $`n`$ lepton flips, each species beginning with a forward flip and then alternating with its adjoint. The one-lepton column satisfies
``` math
27 F_{11}-12 F_{31}+F_{51}=0 .
```
This follows from the single marked insertion between powers of a diagonal multiplier with one zero. The same relation on the three-lepton column gives a nonzero vector. These statements compare whole matrices, not traces.

Using that difference, the cited preparation passes a CHSH and a three-setting Leggett test even after the geometry is traced out. For the stated trine analyzers the latter costs a raw success of order $`\tau^{16}`$ at short times, with both local successes fixed before settings. No entangled input or sheet outcome is selected. This protocol assumes coherent local family analysis and a shared operator before separation. It is not the charged onset experiment, the two-line exchange calculation, the binary stopped recorder or a derivation of physical controls. Still less does it require the marked period to vanish.

The earlier centred correlation example uses a different tensor factorization: its centre is already nonseparable. Its finite herald weight $`149/224`$ does not apply to this product-input experiment.

## A clock and a charge are different inputs

The rotating chart also permits a sensitive test of the retained reference. In *Projection-First Dark-Sector Diagnostics*, the trial local potential compares a positive angular amplitude $`y`$ with the amplitude $`y_*(x)`$ specified by one retained charge per unit load at density $`x`$. The extra term is $`\kappa x L\log\cosh(\log(y/y_*))`$, where $`L`$ is the common reading. It vanishes with its first derivatives on that orbit. With a fixed reference the linear longitudinal test can pass even with positive relative phase transport. Updating the reference to the current amplitude at every evaluation erases the term. The comparison without it has one growing longitudinal rate at positive relative transport in the accelerating range. Even the locally stable example admits a two-region state of lower energy at the same totals. This calculation neither supplies a physical clock nor equates angular momentum of this profile with the harmonic projector or electric charge.

# Do the same data select the field and the action?

For the full F member with $`q=79,\ m=1`$ there is a useful distinction between the existence of a common representation and the existence of one physical interaction. We can now test it in three different ways, on unchanged fields. The numerical labels in this section refer to different, explicitly stated comparisons.

<span style="color: ink">**Two steps before projection.**</span> Write the common weak columns as $`U,V,N`$; the down and charged lepton column is $`TV=(-\bar V_2,\bar V_1)^t`$. At a fixed background the excursion through the weak doublet and back to distinct right labels is proportional to $`\det(U,V)`$ or $`\det(N,V)`$, with conjugation and a sign. The two family factors have ranks three and two. The actual coefficient cross term is $`1/3`$, compared with $`2/9`$ for an intervening centre projection. It does not conceal this distinction. If the species-changing return is required to vanish throughout a common additive domain containing the seed orbit, translate the three columns by the same $`h`$ and subtract. The two equations are $`\det(h,V-U)=\det(h,V-N)=0`$. Two independent axes leave just the common doublet. The two successive dimension tests are $`12\to8\to4`$ and $`8\to6\to4`$ in the enlarged and original real spaces . Preserving total charge while transporting the measuring reference does not impose this fixed-background condition.

The distinction persists for histories. In one common positive amplitude realization, a calibrated endpoint overlap of one forces the two endpoints to agree. An overlap of modulus one leaves a phase. A positive mean of squares equals the square of a Hermitian mean only when the variance vanishes, and that does not supply a reference. A single unital completely positive retraction from the original eight-coordinate operator family to the common fields would have to copy the up coefficient. It cannot also preserve the sharp neutral projection . Restricting the fields before variation is thus different from aligning every input by a later operation.

<span style="color: ink">**Does a singular reading eliminate a field?**</span> In the two-arm harmonic test let $`r`$ be the squared normalized overlap of the weak axes, $`0\le r<1`$. Their harmonic Gram has determinant $`d=1-r/4`$. The excess in the tested Weyl cost is $`7r/(16d)`$; the squared inverse centre gain is $`3+9/(1-r)`$. Thus the cost remains finite at the collision where the inverse fails. For a regular transverse complex coordinate $`w`$ with $`1-r`$ comparable to $`|w|^2`$, the local mean squared gain with a smooth positive sampling density contains $`\int_0^\epsilon ds/s`$. A positive determinant power that vanishes there can make it finite. Such a sampling weight is additional information. Finite repair cost and survival of a particle label do not alone determine it. A moving kernel likewise requires a transport rule; following a slowly varying gapped space need not be the same as applying the frozen letter to a zero vector.

<span style="color: ink">**Stability can select a domain.**</span> A different, variational test uses $`d_{\rm eff}=(\operatorname{tr}M^2)^2/\operatorname{tr}M^4`$ for the completed 96-state Hermitian mass link. It measures concentration, not the number of fields. For the unweighted Dirac quartic plus a function of its quadratic trace, a nonzero local minimum on any larger invariant real linear domain containing the seed requires $`d_{\rm eff}\ge 16.23955`$ at the archived sector moments. The supplied profile has $`d_{\rm eff}\simeq12.01656`$. Under these hypotheses even the weaker requirement $`d_{\rm eff}<16`$ forces the common-doublet space . This is consistent with the earlier downhill variation: a minimum on a larger domain can change the relative lengths and lose precisely that concentration. A stable vacuum of the assumed kind is a premise, not a result of this comparison.

<span style="color: ink">**Normalization is a further test.**</span> Here we use the SMDR data at $`172.5590883453979`$ GeV. These are not the preceding $`M_Z`$ matrices. The direct colour bound for a single trace is $`\lambda g_3^2\ge 3y_t^4/8`$. The separable upper trace gives quartic floors $`0.16286544`$ without the absolute colour magnitude and $`0.16952727`$ with it, against $`0.12628921`$. If only the kinetic row changes, the missing fraction of the final coefficient is at least $`22.461976`$ percent . Smooth equivariant reducing motion of a projector depending only on one doublet has zero derivative at the symmetric origin. Pure gradient mixing with a gapped mode starts at fourth derivative order. A static lift can contribute at second order but must also pass the static and vertex tests. Terms depending only on geometry and total density cannot repair a descent curve at fixed density and geometry. The specified one-loop continuation with no thresholds also fails. These are tests of proposed identifications. The previously used electroweak primitive has not been recalculated from geometry.

# Does nonclosure have to keep moving?

At a constrained minimum a residual can be nonzero while its tangential gradient vanishes. Both a skew evolution and dissipative motion driven by that gradient then permit rest. This remains a meaningful distinction if a perturbation can reveal a hidden state. One need not infer a self-sustaining motion from a response to an intervention.

<span style="color: ink">**Rotation, trapping and stability.**</span> In the previously used Hermitian chart one may write the angular component as
``` math
H(w)=\tfrac12\begin{pmatrix}0&-w&\bar w\\-\bar w&0&0\\
 w&0&0\end{pmatrix},\qquad w=\sqrt{y}\,e^{i\psi}.
```
Single-arm norms can be independent of $`\psi`$ while an ordered mixed product winds. This is a geometric rotation, not by itself a particle or a spinorial sign. The finite tests distinguish four questions:

1.  A held load can support a trapped mode. The tested unsupported scalar problem does not supply the same binding, and a unit winding need not minimize energy at fixed angular integrals.

2.  The rotated profile may carry the algebra and the real structure but fail the reducing-subspace test. Projected levels need not be eigenvalues of the full operator.

3.  In the three-visit comparison a sixth harmonic can survive before the rate restriction and disappear after it. In the literal strain assignment a vanishing angular component near marked triple collisions precludes a uniform lower rank bound. A phase-shifted comparison with another reference is a different test.

4.  In the occupied-level feedback problem, binding on a restricted chart need not persist as a minimum on the larger cone. Calibrated ordered compression can open the charged contacts and select a static anisotropy instead. Neither the sign of a winding nor an occupied level gives pressure, cosmological abundance or a coupling to a spacetime metric.

These are scoped comparisons of the same matrix data. They are not a stability theorem about an unrestricted field theory.

<span style="color: ink">**Two grades and the direction of time.**</span> A single grade can miss a signed off-diagonal response. Opposite coherent returns on the two grades can reverse the mean radial term, and a delayed comparison can reverse the sign again. An instantaneous passive rule need not align the radii, even under indefinite renewal. Keeping the diagonal part as well as the exchange in the Pauli interaction permits a signed signal from a single left–left input. The channel tested determines whether harmonic capture begins at order six or eight. Conditional current among survivors, flux of unconditioned trials and the current after a return channel re-injects the trials are different observables. The prompt signed return test has zero net stationary current despite opposite resolved currents. Unequal time gaps can still distinguish an ordering under a fixed orientation; averaging a symmetric orientation at the level of a whole history can erase it. No time orientation is deduced from reciprocity. A switched protocol has to account for the work done by the switches.

# Two encounters on the same spatial domain

A vanishing one-pass matrix element need not exclude a signal at a second encounter. The important choice is where to project. In the following example we can do the spatial sum before choosing a model for the motion of the internal field.

## The nine-site calculation

Use probability measure on $`\mathbb F_3^2`$, with unit characters $`\chi_m`$. In the transport frame of the selected gauge complement the scalar operator per adjoint direction has eigenvalues $`a b(m)`$, where $`a=4\pi^2/9`$ and $`b(m)`$ is the number of nonzero entries. The multiplicities are $`1,4,4`$. Transform the currents by the same frame change. For band weights $`d_0,d_1,d_2`$, summing the characters gives
``` math
g(x,y)=d_0+(c_1+c_2)d_1+c_1 c_2d_2,\qquad
 c_i=3{\bf1}_{x_i=y_i}-1.
```
The single-field convolution matrix is $`g/9`$. The two-body transfer for local multiplication of both full-site currents is instead the multiplier $`g`$ on pair amplitudes. We test this identification; the gauge spectrum alone does not impose it.

For the complementary inverse $`d=(0,1/a,1/(2a))`$, $`g`$ takes values $`6,0,-3/2`$ in units $`1/a`$ at distances $`0,1,2`$. There are 45 nonzero entries on the 81-dimensional pair space. With the shifted inverse $`d_j=1/(z+aj)`$, $`z>0`$, the respective numerators on $`z(z+a)(z+2a)`$ are $`9z^2+15az+2a^2,\ 3az+2a^2,\ 2a^2`$, all positive. A shift of this kind is a comparison, not a choice of particle mass.

For a pair starting at zero momentum, diagonal intervening phases $`u_m`$ and opposite outgoing momenta $`n,-n`$, the two contacts give
``` math
\sum_m d^{(2)}_{b(n-m)}\,u_m\,d^{(1)}_{b(m)}.
```
For identical complementary transfers, $`n=0`$, and bandwise unit phases $`u_1,u_2`$, this is $`(4u_1+u_2)/a^2`$. Its magnitude is at least $`3/a^2`$. With trivial phases the three final bands give $`(5,7/2,17/4)/a^2`$. One uniform-to-uniform amplitude is zero. Two contacts with a projection to the uniform pair in between still give zero. The unreset elastic return is $`5/a^2`$. For a general intervening propagator one must use the matrix product, not this diagonal formula. No nonzero overlap for arbitrary packets has been assumed.

## What two separate states can miss

For a joint history $`\rho`$, the particle state and the geometric state are two partial traces. The relevant question is whether every future effect factors through this pair of maps. It suffices to find one accessible difference in their common kernel that a future experiment sees. In the fixed charged comparison one can say more.

Start with an uncorrelated up singlet and a weak charged lepton, one colour and the centre and mean preparations. Take the largest up and smallest charged-lepton singular lines of the frozen profiles. Keep the free links during both weak contacts. Vary durations, not couplings, and finally distinguish $`(u,e)`$ from $`(d,\nu)`$, of equal total charge. The following is the rank count on the converted part of this experiment, not on all density matrices. There are two speeds in each of three down families, with a weak and a singlet axis for each pair. The real symmetric differences on these twelve axes with zero sum of the two diagonal entries in each pair have dimension $`12\cdot13/2-6=72`$.
``` math
\begin{array}{lrrr}
 \text{coordinates}&\text{dimension}&\text{two marginals}&
       \text{missed}\\ \hline
 \text{one pair}&12&7&5\\
 \text{one family, distinct speeds}&12&2&10\\
 \text{distinct families, one speed}&24&12&12\\
 \text{distinct families and speeds}&24&0&24\\ \hline
 \text{total}&72&21&51
 \end{array}
```
In the first row the diagonal contrasts give three family sums and two speed sums with one relation. The other six contrasts give three family sums with sheet overlap $`1/2`$. In the next row the two same-grade crosses survive only as sums. Each unordered family pair in the third row gives four particle sums over speeds. In the last row the opposite trace kills each contribution. These are ranks of linear readings, not ranks of states.

Accessibility and detection require more than this dimension count. In the stated profile test the double, sum and difference frequencies isolate the real contrasts by translating the free intervals. One uses the first interval to remove stationary contributions to comparisons, not to apply a signed preparation. In the span of actual trace-one histories take a finite basis and its strictly positive mean. A sufficiently small perturbation of its weights along each traceless kernel direction remains a mixture. On return the order-two charge effect and its translates recover the five missing within-pair coordinates. The mixed contact distinguishes the other 46, at order four for coherent evolution and order three for the specified inclusive signed returns at fixed positive rate. This last separation uses the nonzero family and cross-band matrix elements of the profile, not the abstract rank count. Finite damping multiplies a frequency component by a nonzero exponential on any fixed finite interval. The result is a family of distinguishable joint differences, not 51 new degrees of freedom in nature. The number is unrelated to the name A51. The comparison does not imply that any particular physical detector resolves all those frequencies.

## A charge-and-grade test with a record

For an explicit alternative use two matrix registers, incident $`u_L e_L`$, one colour, uniform families and ordinary sheet vector $`j=I/\sqrt3`$. Include the same nonzero weak switch to $`d_L\nu_L`$ and its adjoint, the free odd links and real scalar label energies. Record $`h=d_R\nu_L`$ and finally $`u=u_R e_L`$. Let $`H(t)=\Pr(h)`$, $`J(t,b)=\Pr(h\text{ then }u)`$ and $`R(t,b)=J(t,b)/H(t)`$. Here $`a,b`$ denote durations, not the spatial eigenvalue. With $`S_u=\operatorname{tr}Y_uY_u^*`$ use
``` math
{\cal D}=\frac{16}{3a^2 S_u}
          \left(1-\frac{R(a,b)}{R(a/2,b)}\right).
```
The first arrival is counted before any scalar filter. The joint event includes failures and starts at order $`t^4 b^6`$. The score is not itself a probability.

Compare a handoff passing just the two subnormalized family densities for acceptance on $`j\otimes j`$ and rejection, with no coherence between flags. The return may be any common positive linear functional of those data. There is no independent path carrying the first setting. For $`\|H_{\rm gen}-cI\|(a+b)\le1/300`$, $`c`$ real, the bounded duration comparison on this profile gives $`{\cal D}<0.011`$ for this handoff, $`>0.042`$ for the unreset test and $`>0.017`$ with one complete canonical endpoint mark. The two-mark comparison is inconclusive. The mechanism is that a normal component orthogonal to the leading arrival survives in the down link and interferes on return. The numerical intervals require the particular Hamiltonian and short-exposure estimates. They are not thresholds for arbitrary meters or continuum fields.

## A restart bound needing no intermediate record

A simpler certificate can be checked without the family matrices. For one pure ordinary label let $`S`$ be its one-step probability, $`L`$ the total on other ordinary labels, and $`H`$ the two-step probability of the original label, all per input. For any stationary trace-nonincreasing completely positive operation on the ordinary space used twice with fresh environment,
``` math
\sqrt H\le S+\sqrt L .
```
Indeed split a purification after the first step into the initial line and its complement. The first has norm $`\sqrt S`$, and returning to the initial line gives a second multiplier $`\sqrt S`$. The complement has norm $`\sqrt L`$ and the operation is contractive on the dilated amplitudes. Apply the triangle inequality.

In the bare signed shift test $`T_t=\exp[(-\beta D_0^2-i\nu D_0)t]`$, $`\beta>0`$. On the participating diagonal block $`D_0^3=D_0`$. Writing $`x=e^{-\beta t},\ c=\cos(\nu t),\ s=\sin(\nu t)`$, end-only compression gives
``` math
S=(1+2xc)^2/9,\qquad L=x^2s^2/9,\qquad
 H=[1+2x^2(2c^2-1)]^2/9.
```
For $`0\le x\le1/4`$ the bracket for $`H`$ is positive and
``` math
\begin{split}
 9(\sqrt H-S-\sqrt L-11/168)
 &=3x(1-|s|-c^2/2)+(3x/2-6x^2)c^2\\
 &\quad+14(xc-1/7)^2+(1/4-x)(3+6(1/4+x))\ge0 .
 \end{split}
```
The first term uses $`1-|s|-c^2/2=(1-|s|)^2/2`$. Thus the full semigroup fails this particular 96-state restart test by at least $`11/168`$ in amplitude units. It is not a failure of the semigroup on its own domain. Nor does a failure of a same-particle restart establish transfer to a fresh particle. That requires a reciprocal source.

# Can a fresh particle read what another left behind?

A particle can be transported with the geometry and still respond to its deformation. We separate a frame change, an actual evolution of the links relative to one another, and a constraint forbidding that relative motion. The following finite result requires no separate measuring interaction. It does require the same signed interaction in the matter equation and in the variation of the geometric action.

## Which comparison does identity determine?

For an isometry $`F`$, $`P=FF^*`$ and signed generator $`H`$, the part of the retained equation that is not represented is
``` math
(1-P)(HF-i\nabla F).
```
Changing all frames together transports this expression unitarily. Dropping it and solving a norm-preserving reduced equation does not prove that it was zero. If a particle is a map between endpoint modules, compatibility with evaluation on transported vectors gives
``` math
(\nabla\Psi)v=\nabla_1(\Psi v)-\Psi\nabla_2v .
```
Identical endpoint connections therefore act by a commutator. A common line phase cancels. This specifies how a connection acts, not which connection the physical action supplies.

For example, write $`w_i=-i\dot U_iU_i^*`$ for two unitary links, $`dJ=(J-U_iJU_i^*)_i`$, $`E=w+dA`$. With time connection $`iA`$ the electric variable $`E`$ is covariant. For any smooth equivariant real linear rule $`{\cal T}`$, $`\widetilde A=A+{\cal T}E`$ is another connection. With kinetic term $`\mu\|E\|^2/2`$, $`\mu>0`$, and matter pairing $`-\langle\widetilde A,\Xi\rangle`$, variation gives
``` math
\mu d^*E=(1+{\cal T}d)^*\Xi,\qquad
 \pi=\mu E-{\cal T}^*\Xi,\qquad d^*\pi=\Xi .
```
Different material comparisons preserve the same canonical charge. We therefore allow an arbitrary common first-order commutator comparison rather than choosing the answer by fixing the frame.

## Data and claim

In this subsection $`U,V`$ are the two geometric links, not the weak columns. In a Fourier frame let $`X=\operatorname{diag}(1,\omega,\bar\omega)`$, $`Ze_i=e_{i+1}`$ cyclically, $`\omega=e^{2\pi i/3}`$. Use $`U=X,V=Z`$ at the mark. For the active ordered continuation take
``` math
S=(I+U-2U^2)/3,\qquad
 R=(2I-U-U^2+V(2I-\bar\omega U-\omega U^2))/3 .
```
In particular
``` math
R_0=\begin{pmatrix}0&0&1\\1&1&0\\0&0&1\end{pmatrix},\qquad
 S_0=\operatorname{diag}(0,-\bar\omega,-\omega).
```
Replacing $`X^2`$ by $`X^*`$ in a frozen expression can change its derivative off the fixed-spectrum locus. The marked value alone does not determine the continuation.

Use the block $`Y^*\otimes T_R^*`$ from L to R and its adjoint in reverse, $`T_R v=(Rv+vR)/2`$. Use one colour for the up arm. Each trial is on $`2\cdot3\cdot9=54`$ dimensions of the existing carrier, not a new particle multiplet. The initial L columns are the three families at $`j=I/\sqrt3`$, uniformly mixed. Sum the ordinary L survival over the three output families without conditioning on a successful return.

<span style="color: ink">**Experimental hypotheses.**</span> Use full unitary signed dynamics or its exact transfer, including induced terms. The two grades and all families use the same material commutator. First exclude an independent relative grade phase. Keep the four relative fixed-spectrum directions mobile. The geometric coordinates have a positive regular kinetic tensor, a resting reference and autonomous empty evolution. The writer and the fresh reader each source the same classical geometry through the variation of that interaction. There is one source for the mixture, not one geometry per mixture component. Remove the writer completely with continuous geometric velocity. Vary the small positive loads, visit lengths and intervening empty gap independently. Allow the reader to react. There is no reset, bypass, extra contact, independent profile change or history-dependent efficiency. The comparison is local in controls with a fixed open interval for testing the reader.

<span style="color: ink">**Conditional two-visit result.**</span> Keep the marked value $`R_0`$. Within any *one* of the following classes of products, the total ordinary L count of a fresh up input cannot equal the blank count for all those controls: at most two signed steps, at most three forward steps, or at most three steps with the clock reversed and the shift forward. A signed step permits either link or its adjoint. Complex coefficients and scalar traces within the same total length are allowed. A linear combination across classes is not included. The assertion is existence of a difference, not detection at every gap or a lower bound on a laboratory rate.

## Why the first interaction cannot be made silent

Let $`P_s e_i=e_{-i\bmod 3}`$, $`\sigma B=P_sB^tP_s`$. On velocities modulo a common rotation use one unscaled trace per link. Write
``` math
Jv=\partial_v R+i[{\cal A}(v),R_0],\qquad
 {\cal J}v=\tfrac12(1+\sigma)\operatorname{Im}(Jv),
```
where the imaginary part is entrywise and $`{\cal A}(v)`$ is Hermitian. Take real Hilbert–Schmidt products on the output. On the four relative directions one has the sharp inequalities
``` math
\|{\cal J}\|_{\rm HS}^2\ge
 \begin{cases}
 1352/2475&\text{two signed steps},\\
 169/342&\text{three forward steps, either clock convention}.
 \end{cases}
```
These are bounds on derivatives, not transition probabilities.

Here is a finite certificate. Set $`E_a=e_a e_{a+1}^t`$ cyclically, $`A=E_0-E_1,\ B=E_2-E_1`$, fix $`U`$ and use $`\delta V=i[H,Z]`$ with $`H`$ in the order
``` math
A+A^t,\quad B+B^t,\quad i(A-A^t)/\sqrt3,\quad i(B-B^t)/\sqrt3 .
```
Removing half the simultaneous rotation gives the quotient Gram $`g=\operatorname{diag}(3,1)\otimes
\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)`$; the commutator freedom absorbs the change of representative. Flatten the four even imaginary outputs in row-major order as rows of $`D`$. The dual test $`\langle C,D\rangle`$ uses the following rows. For two signed steps $`C=(d,-d,0,0)^t`$, and for forward and reversed clock $`C=(d,-d,h,h)^t`$ with $`\epsilon=1,-1`$:
``` math
\begin{array}{cl}
 \text{signed}& d=(4,-18,0,0,-2,12,-18,3,-2)\\
 \text{forward}& d=(2,-9,0,0,-1,6,-9,0,-1)\\
                & h=\epsilon(-2,-1,0,0,1,4,-1,0,1).
 \end{array}
```
For a marked word value $`W`$ put $`r(W)=(\operatorname{Re}W,
\operatorname{Im}W/\sqrt3)`$ in the same order. The product rule gives $`\langle C,D\rangle=m\cdot r(W)`$ with the two rows
``` math
\begin{split}
 m_{\rm signed}&=((0,-8,26,26,0,-2,-8,20,0),0),\\
 m_{\rm forward}&=((0,-2,13,13,0,-2,-2,10,0),
                  \epsilon(0,0,-3,3,0,0,0,0,0)).
 \end{split}
```
For verification one need only traverse words through the stated length, put a normalized trace around each possible prefix and differentiate one factor at a time. Test both the word and $`\omega`$ times the word for real linearity. Products of traces reduce at first order by freezing all but one factor in turn and correcting the constant. Every row kills the commutator contribution at $`R_0`$: test real symmetric generators, since imaginary skew generators contribute a real variation. The right sides at $`R_0`$ are $`52,26`$, with $`\operatorname{tr}C^t g C=4950,1368`$. Cauchy–Schwarz in the metric $`g^{-1}`$ gives the displayed bounds. The real system imposing the marked value and $`D=(m\cdot r(R_0))gC/\operatorname{tr}(C^tgC)`$ has coefficient and augmented ranks $`38,38`$ in each class. Thus the bounds are attainable at the mark.

#### How a derivative becomes a source.

In a normal matter frame at the mark the force per unit writer load at age $`a`$, in the direction $`v`$, is
``` math
F(a)(v)=-\tfrac13\operatorname{tr}
   (J_L^*e^{iaH}\delta_v H e^{-iaH}J_L),
```
where $`J_L`$ comprises the three ordinary L columns. The velocity comparison appears in $`J`$; terms quadratic in the load cannot cancel the first-order source. Starting at $`v_0=I`$ apply $`T_{R_0^t}`$ and $`T_{R_0}`$ alternately. For an imaginary matrix variation $`iB`$, $`B`$ real, the normalized odd force derivatives are
``` math
D_j=\frac{-9 F^{(2j-1)}(0)}{2\operatorname{tr}((YY^*)^j)}
 =(-1)^{j-1}\sum_{\substack{0\le k<2j\\k\ {\rm even}}}
 {2j-1\choose k}\operatorname{tr}(v_k^* T_B v_{2j-1-k}).
```
Only the even imaginary part contributes for this input. For $`j=1,\ldots,6`$ these six real rows have rank six, the full even space. This can be checked by using the nine matrix units as $`B`$. Thus the force $`F(a)={\cal J}^* f_0(a)`$, with $`f_0`$ the ordinary response covector, cannot vanish identically near $`a=0`$. There is no prescribed initial motion.

## Why a single total count suffices

Take the negligible-load limit of the reader on a fixed empty continuation. In a common kinetic frame let $`P=J_LJ_L^*`$ and let $`U(t)U(s)^*`$ denote the propagator. For all nearby entry and exit times the return probability is
``` math
P(t)=U(t)^*P U(t),\qquad p(s,t)=\tfrac13\operatorname{tr}(P(s)P(t)).
```
This formula uses unitarity on the full signed space, not an arbitrary contractive compression. Suppose that all these probabilities agree with the blank. We show why the family sum cannot hide every difference in this experiment.

At the blank, for singular value $`y_j`$ of the family matrix, the incident column has the eleven rates
``` math
{\cal A}_j=y_j\{0,\pm\sqrt{\alpha_1},\ldots,\pm\sqrt{\alpha_5}\},
 \qquad
 64z^5-384z^4+864z^3-892z^2+409z-64=0 ,
```
where the $`\alpha`$’s are the five positive roots. For example the Krylov span of $`I`$ under $`T_{R_0}T_{R_0}^*`$ has dimension six and is killed by $`z`$ times the displayed polynomial. Every listed rate participates. Write $`S_j=({\cal A}_j-{\cal A}_j)
\setminus\{0\}`$. For the given up profile there are 60 nonzero differences per family with only the sign-reversal repetitions. The three sets are disjoint. The 10800 sums from different families are distinct and avoid all within-family sums including zero entries. The charged-lepton profile passes the same tests.

To specify the numerical input to this part, the following integers $`b`$ enclose the singular values in $`[b,b+2]\,10^{-17}`$, in increasing order:
``` math
\begin{array}{c|rrr}
 u&1291499947163&761147630162930&102542721110437000\\
 e&291591564275&60291886945337&1013971148490693 .
 \end{array}
```
They are outward summaries of the archived matrices, not new mass estimates. Isolate square roots of the five polynomial roots to the same absolute width. On the integer grid a floored product costs less than ten units, so a comparison of two sums of differences costs at most 80. The indicated separations exceed $`10^{-7}`$ and $`10^{-9}`$ respectively in these time units. Nothing here requires arbitrary integer independence.

#### Recovering the individual tests.

Equality of all $`p(s,t)`$ is equality of Grams of Hermitian projectors over the reals. The assignment from the blank projectors to the new ones is isometric on their span, because every real linear combination has the same norm. It transports the finite trigonometric expansion to the new trajectory. Write $`P(t)=P_c+\sum_j L_j(t)`$ with frequencies $`S_j`$ and put $`B_j(t)=L'_j(t)`$. Frequencies can be extracted on any open interval, by the Vandermonde determinant. Thus their coefficients are also close to the blank coefficients for nearby histories. At a cross sum, $`P(t)^2=P(t)`$ gives anticommutation of the two corresponding coefficients. In particular $`B_j(t)B_k(s)+B_k(s)B_j(t)=0`$ for distinct families, even at different times.

We give details of the local separation, since simply assuming independent motion in the three families would bypass the question.

1.  On the eleven-dimensional blank cyclic space of $`j`$ there is no common kernel and no nonzero operator anticommuting with the entire derivative band. The double frequencies give the two matrix units connecting each pair of opposite rates. An anticommuting operator commutes with their products and is diagonal with opposite entries on each pair. The coefficients at the single rates connect both entries to rate zero, forcing each to be the negative of the central entry. Thus all vanish.

2.  On a compact subinterval of positive length, take the spectral projection $`D_j`$ of $`\int B_j(t)^2dt`$ onto the eleven eigenvalues positive at the blank. This cluster persists for small changes. Anticommutation implies $`B_k(s)`$ commutes with $`D_j`$ for $`k\ne j`$. Its restriction would anticommute with all $`D_jB_j(t)D_j`$ on this space. The preceding injectivity is open, since finitely many times suffice. Therefore $`D_jB_k(s)=B_k(s)D_j=0`$.

3.  In the instantaneous frame the ordinary columns map to orthogonal opposite-grade columns of distinct squared lengths $`y_j^2\|R\|_F^2/3`$. The commutator transport kills the identity matrix. Hence $`\dot P`$ has rank six. Since $`\dot P^2=\sum B_j^2`$, the sum of their ranges has dimension six. Each $`D_j B_j D_j`$ has rank at least two by continuity. The joint map of the three projections on the sum of the ranges therefore has rank at least six. It is injective there, and the three ranges are independent and two-dimensional. Products $`B_jB_k=-B_kB_j`$ at equal times have image in two disjoint ranges, so vanish.

The separated nonzero spectral pairs of $`\dot P^2`$ now identify these ranges with the instantaneous pairs of the incident column and its image under the Hamiltonian. Each $`B_j`$ is the derivative of the corresponding rank-one projector trajectory. Integrating between $`s`$ and $`t`$, the isometry of derivatives gives the blank squared distance for each rank-one pair, hence the blank same-input probability for each family. This is an inverse result under equality on an interval, not a practical frequency-resolution bound.

#### From silence back to the source.

The second and fourth duration coefficients of each such probability give
``` math
\|R\|_F^2=4,\qquad
 y_j^2(C_2-13/2)+\|\dot W_{{\rm par},j}\|^2=0,\qquad
 C_2=\|(RR^*+R^*R)/2\|_F^2 .
```
Here $`W_{{\rm par},j}`$ is the whole outgoing column in a parallel frame, with $`y_j/\sqrt3`$ removed. The two-insertion term uses the squared norm of the time integral of this column; with constant norm its fourth-order speed correction is obtained from $`\operatorname{Re}\langle W,\ddot W\rangle=-\|\dot W\|^2`$. The four-insertion term at that order uses only the instantaneous Hamiltonian. In the common representation the stripped speeds are the same for all families. Subtract the equations at two distinct strengths: the speed must vanish.

Let $`K(T;a)`$ denote the writer-load derivative of the geometric displacement at total time $`T`$ for departure at $`a`$. If all reader counts were blank, the leading speed would obey $`J\dot K(T;a)=0`$ for every $`T>a`$. Write the linear response as the integral of the empty evolution against $`F`$ from zero to $`a`$. Differentiate in $`a`$ *at fixed $`T`$*, then let $`T`$ decrease to $`a`$. Continuous release velocity and the instantaneous velocity response of the positive kinetic tensor $`M`$ give
``` math
J M^{-1}{\cal J}^* f_0(a)=0 .
```
Take the even imaginary part and pair with $`f_0(a)`$. The result is $`\|M^{-1/2}{\cal J}^* f_0(a)\|^2=0`$, contradicting the force test. Continuity gives a difference at small positive reader load. This is the step requiring the *same* derivative in propagation and variation. Two unrelated nonzero response matrices would not suffice.

## What if the two grades carry different phases?

In the ordered product let $`U=X,\ \delta V=i H Z`$, with $`H`$ Hermitian. A relative grade phase adds $`i\theta R_0`$ to the variation. It is not the common line phase. Direct use of the force rows gives, for $`c=\operatorname{Re}(H_{01}-H_{12})`$,
``` math
\operatorname{Im}\delta(\det R)=c,\qquad
 15643D_1+16750D_2+4340D_3+316D_4=-307c .
```
This combination kills both the commutator and the new phase column. The first rotation above gives $`c=3`$. Consequently for this ordered continuation the ordinary test survives that additional freedom, provided propagation uses the same phase law as variation, independent of family. This does not extend the sharp bounds to arbitrary products with an independent grade phase.

#### Which motions preserve a particle label?

Here is a finer test using only fixed spectra. Keep the one-dimensional phase kernel, set $`W=V,\ z=W_{00},\ d=W_{22}`$, and use $`R=I-E_{00}+W(I-E_{11})`$. Then $`\det R=z+\overline{W}_{11}=0`$ and $`d=\bar z-z`$. In particular the preceding determinant test is lost. For the unmodified response with denominator 27 the remaining equality is
``` math
|1+z|^2|2+z|^2-4-|z|^2+|W_{12}|^2=0 .
```
Indeed $`\operatorname{tr}R=2+\bar z,\ \operatorname{tr}\operatorname{adj}R=1+\bar z`$ and $`\|\operatorname{adj}R\|_F^2=4+|z|^2-|W_{12}|^2`$. The diagonal projection to $`W_{00},W_{11}`$ on the conjugacy class has real rank four at $`Z`$, by differentiating $`i[A,Z]`$ for Hermitian $`A`$. On this determinant locus the real derivative of the equality in $`\operatorname{Re}z`$ is 12. The implicit function theorem gives curves with nonzero imaginary velocity. For example one tangent is
``` math
W'=i\begin{pmatrix}1&-2&0\\0&1&1\\1&0&-2\end{pmatrix},
 \qquad
 R'=i\begin{pmatrix}s&0&0\\0&0&s\\s&0&t\end{pmatrix},
 \quad (s,t)=(1,-2).
```
On that tangent the commutator again cancels in
``` math
-534D_1-199D_2-16D_3=79(s+t+2\theta).
```
With opposite grade rates on the up and charged-lepton arms, the two separately normalized readings sum to $`-158`$. Their two family spectra pass the separation conditions above. At least one species can therefore both source and register the change, in a same-species experiment with a fresh visitor, if the tangent is mobile and the other hypotheses are respected. This is not a coherent sum of states of different charge.

Impose in addition the original $`2:1`$ relative calibration at *every* shape. Then $`|\operatorname{tr}R|=2`$, so $`4\operatorname{Re}z=-|z|^2`$. The other calibration gives
``` math
0=4|1+\bar z|^2-\|\operatorname{adj}R\|_F^2
   =|z|^2+|W_{12}|^2.
```
Now $`z=d=W_{11}=W_{12}=0`$. Unitarity near the cyclic shift makes $`W`$ a phased shift, and determinant one removes the product of the phases. A diagonal conjugation suffices. Here the proposed relative degree of freedom is absent. A calibration at one point cannot be used as this extra law.

## A control in which nothing is written

A product bound has content. Four forward factors already allow the even imaginary derivative to vanish without making the whole derivative vanish. With three signed or five forward factors it is possible even to match the two marked letters with zero first derivative in a common comparison on all eight relative directions. These last linear compatibility tests use the value and first derivative of each product and its adjoint, adjoining the simultaneous commutators with the two marked letters at each velocity. For single products the coefficient and augmented ranks agree, at 265 and 264 respectively after complexification. Conjugate averaging gives a real comparison. Stationarity at one point is not silence on an interval.

For a counterexample to an inference from identity alone, take a smooth local slice of the irreducible pair modulo conjugation. Hold the two particle letters constant there. Extend by conjugation; the common centre acts trivially. On the traceless space set $`G=(d^*d)^{-1}`$. In slice coordinates choose the vertical part of $`{\cal T}`$ by
``` math
D=1+{\cal T}d=G_0^{1/2}G^{-1/2},
         \qquad DGD^*=G_0 .
```
The remaining horizontal part cancels the angular connection on slice velocities, since their horizontal projection is an isomorphism. The matter derivative is ordinary there and the eliminated electric susceptibility is constant. The same canonical charge and marked values are retained, but the reduced matter and geometry separate. This smooth local control is neither the ordered continuation nor the minimal derivative on a neighbourhood. It exhibits the data that must be selected by a physical action, not a proposal to replace the fixed model.

#### An independent test over a longer arc.

Suppose instead the continuation is equivariant and analytic from the mark along
``` math
f=(1,1,1)^t/\sqrt3,\quad P_f=\operatorname{proj}(f-e_0),
 \quad Q=I+(e^{i\alpha}-1)P_f,\quad V=QZQ^*,\quad U=X,
```
with a continuous limit at $`\alpha=\pi`$ and no symmetry-breaking tensor. For $`M=T_RT_R^*`$ put $`m_k=\langle j,M^k j\rangle`$. The ordinary static return of family $`d`$ is $`\langle j,\cos(a y_d\sqrt M)j\rangle^2`$; its series determines these moments successively, also after a positive family average. At the mark $`\det(m_{a+b})_{a,b=0}^4=613/509607936`$. At the endpoint $`Qf=e_0`$. A common eigenline forces a scalar block and a two-dimensional block for the equivariant letter. In the latter block the identity, the traceless part and its adjoint span a space preserved by both Jordan actions by the size-two anticommutator identity. The iterates of $`j`$ thus span at most four dimensions. The determinant vanishes there. Analyticity excludes silence in all coefficients through order sixteen on any open subarc. This is a test of a displacement, not a reason that a visitor must cause that displacement.

## What the comparison changes for MTT

The distinction is experimentally meaningful even before a time scale is chosen. Compare a blank and an occupied first interval, remove the first input, allow the same empty delay and measure the total ordinary return of a newly prepared input. An unchanged value at one duration tests very little. Equality throughout the allowed controls would instead exclude the short interacting realization above. A difference would test memory of the preparation, not by itself identify the particular geometry responsible.

The construction therefore supplies a mechanism for a material history to affect a later particle without adding a separate recorder coupling. This does not force the mechanism to operate in nature. A physical completion has to give the moving family, its signed action and current, the surviving tangent directions, the spatial profiles at both encounters and the observation map in one normalization. The same distinction applies to the scalar problem: a test that rules out a larger field domain is not a derivation of the measure on the smaller one. Neither a nonzero internal force nor a delayed signal provides an independent stress tensor or determines Newton’s constant.

The finite checks for the normalization, the two returns and the force rows accompany this edition in the [Q79 calculation supplement](https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-29/checks). They do not construct the physical action. The scope of the separate formal implications is described in .

# Can the last visitor identify the history?

Imagine two preparations which have exactly the same particle reading now. We keep one particle, allow other particles to pass through, and at the end ask a single question about the last visitor: did it leave its incident spatial mode? No one inspects the persistent particle. The question is whether a change of description which preserves the answers must carry the geometry of the earlier encounters.

There are two distinct conclusions. First, for the finite experiment below, the joint internal state on the active charge sectors is exactly what is needed to predict all these answers. Secondly, within a specified class of ordered interactions, preserving the answers forces the first link in the two free interactions to have one history. We allow three trial link histories at the outset. We do not obtain the choice of experiment, the probability rule or the physical action from these implications. The difference between a state and a sufficient description is central here .

## The preparation and the comparison

Use the full F member with $`q=79,m=1`$. Use one homogeneous cell of the ordered, fixed-spectrum motion of the preceding section. Thus $`U,V`$ move on the unitary conjugacy classes through $`X=\operatorname{diag}(1,\omega,\bar\omega)`$ and $`Z e_i=e_{i+1}`$. Write $`P_j(U)`$ for the ordered projections of $`U`$ at $`1,\omega,\bar\omega`$ and put
``` math
R=Q+VP,\qquad Q=I-P_0(U),\quad P=I-P_1(U),\qquad
 S=-\bar\omega P_1(U)-\omega P_2(U).
```
The product $`VP`$ is ordered. Set $`T_M D=(MD+DM)/2`$. Use the same material connection on both ends, keeping the fixed spectra but not imposing a Weyl relation during motion. The geometry has electric inertia $`\mu>0`$ in the link metric and potential $`\kappa\|UV-\omega VU\|_{\rm HS}^2/6`$. Use $`\kappa=3\mu`$ for the rank certificates. First send a short positive-load writer, initially left up, mixed equally over families, on either $`j=I/\sqrt3`$ or $`w=P_1(X)`$. Remove it with continuous reduced velocity. The ensuing analytic unoccupied motion is the same in all reader trials: take the limit of negligible reader load. The two writer preparations are alternatives, not extra degrees of freedom in one particle.

The persistent target occupies one colour of the quark doublet $`(f,g)=(u,d)`$, or the lepton doublet $`(e,n)`$. Each left space is $`E=\mathbb C^3\otimes M_3(\mathbb C)`$, of dimension 27. In a material frame the silent Hamiltonian on each arm has the form
``` math
H_i(t)=\begin{pmatrix}0&T_i\\T_i^*&0\end{pmatrix},
 \qquad T_f=Y_f\otimes T_R,\quad T_g=Y_g\otimes T_S .
```
The nonzero aligned amplitude is included in the stated matrices $`Y_i`$ of the finite profile . Only the right kernel of $`Y_n`$ times the sheet is silent for all these preparations. Thus the active sizes are $`54,54`$ or $`54,45`$, without removing any state from the underlying model. Start in the left $`f`$ mixture. The reference uses the printed family coefficients throughout.

At each visit bring a fresh distinguishable left participant in the other doublet, with uniform spatial amplitudes, mixed families, the fixed occupied spin contraction and one of the two weak positions. Choose that position opposite to arm $`a`$ to allow $`a\to b`$, but not $`b\to a`$. Both settings are available. Choose the schedule in advance, allow omissions and vary independent durations on open sets including arbitrarily short visits. Release every participant unread except the last. There is no feedback from a released participant, reset of the target or bypass around the cut. Use the complementary spatial multiplier and the signed Pauli interaction of the two-encounter calculation, with nonzero coupling $`x(t)`$ in the units below. No hopping is allowed in this exact reduction. A gauge propagator or general renormalized vertex is not inferred from the multiplier.

<span style="color: ink">**What is being compared.**</span> The data are probabilities for all these schedules, including a common clock, interval and initial condition. They are not a single bit from one run. A separate trial for another doublet does not identify the relative axes of two independent apparatus frames. All generic statements below are on an open dense set of sufficiently small writer controls and regular times. Zero load, zero coupling, a static comparison or tests restricted to total charge need not have the ranks found here.

## What remains after each visitor has gone

Write $`J_i(t)`$ for the left inclusion transported back to a common reference time by the free unitary, $`P_i=J_iJ_i^*`$ in this paragraph and $`K=J_bJ_a^*`$. These are grade projections, not the three spectral marks above. Denote the reduced Hermitian charge blocks by $`X_a,X_b`$, of total trace one. They are sufficient: with no hopping, tracing over the target position discards its off-diagonal position blocks; each diagonal position gives the same map on averaging the new visitor by translation. This is also true of the terminal spatial test. Distinct outgoing visitor charges are orthogonal. There is no need to store an earlier visitor.

Define maps on pairs of matrices in $`a,b`$ order:
``` math
\begin{split}
 D_i(X)&=[P_i,[P_i,X]],\\
 L_a(X_a,X_b)&=(-\{P_a,X_a\}/2,\ KX_aK^*),\\
 M_a&=4L_a-(D_a\oplus D_b)/2 .
 \end{split}
```
The nine site multipliers are $`6,0,-3/2`$ with multiplicities $`1,4,4`$. Their first three moments are $`0,5,45/2`$. The unread map $`N_a`$ and the probability $`d_a`$ of a last visitor leaving its uniform mode satisfy
``` math
\begin{align*}
 N_a(t,h)&=I+5x(t)^2h^2 M_a(t)+O(h^3),\\
 d_a(t,h;X)&=5x(t)^2h^2\big[5\operatorname{tr}(P_a X_a)+\operatorname{tr}(P_b X_b)\big]+O(h^3).
\end{align*}
```
Indeed the first-order stay amplitudes carry weights $`-1,+1`$ on opposite and parallel left positions. The switch has weight 2 only on the opposite pair. A single spatial factor averages to zero, including in the derivative of the first generator. At second order the stay gives the double commutator, the squared switch the gain and loss in $`4L_a`$, and their cross terms have orthogonal outgoing charges. For the last test the first scattered amplitude is already orthogonal to the uniform mode. The two fives have different origins: spatial variance and $`1+2^2`$. Multiplying spatial means would miss both effects.

<span style="color: ink">**A useful algebraic separator.**</span> Despite the absence of a first-order mean,
``` math
L_a=-M_a(2M_a+I)(4M_a+31I)/420 .
```
In paired left coordinates the left diagonal blocks see the two-by-two matrix with columns $`(-4,4)^t,0`$. The two types of left-right coherences see $`-5/2,-1/2`$, and the right diagonal blocks see zero. Substitution proves the identity. This polynomial is a tool for linear spans, not a physical selective operation. At fixed distinct visits the mixed coefficients of successive durations give words in the $`M_a`$’s. After removing the nonzero factors, a linear functional vanishing on a chronological open simplex vanishes on the connected product of time intervals by analyticity of the reference. Repeated or reordered arguments are therefore allowed in the span calculation. No reversed physical flight or postselection is needed.

## Which target states can be identified?

Take the real table whose rows specify earlier visits and whose columns specify continuations including a last test. Rank means the largest rank of a finite subtable. For the experiment above,
``` math
\begin{array}{c|c|c|c}
\text{target}&\text{active sizes}&\text{probability rank }N&
       \text{continuous state dimension}\\ \hline
\text{one quark colour}&54+54&5832&5831\\
\text{lepton}&54+45&4941&4940
\end{array}
```
Two pasts have the same probabilities for every admitted future if and only if their two reduced matrices agree. The last column counts real coordinates of a continuous sufficient state at a fixed cut, including the target, with an arbitrary decoder. It is not a count of quantum levels or particles.

<span style="color: ink">**Proof of separation.**</span> We give the span argument first. The numerical ingredients and the passage to small positive launches are described below. Identify the dual by the trace pairing and complexify when taking matrix spans. The adjoint
``` math
L_a^*(Y_a,Y_b)=(-\{P_a,Y_a\}/2+K^*Y_bK,0)
```
has support on just one arm. The two terminal effects give the two individual left projections since the coefficient matrix with rows $`(5,1),(1,5)`$ has determinant 24. On a single arm we can apply $`A_P(X)=PX+XP`$, transfer the left block to the other arm, or compress by $`P`$, since $`(A_P^2-A_P)/2`$ is $`X\mapsto PXP`$.

Two properties of the moving reference will be used:

1.  On a common left space the four Hermitian matrices $`B_f,\dot B_f,B_g,\dot B_g`$, where $`B_i=T_iT_i^*`$, generate all 729 Hermitian directions by the odd brackets specified below at a generic time.

2.  On each arm the corners $`J_i(t)M_{27}J_i(t)^*`$ on any open interval span the full active matrix space.

Any invariant effect space containing a nonzero single-arm element is now full. Some left compression of that element is nonzero by the second property. At a nearby generic such time use either arm in common coordinates. A displacement by $`u`$ and recompression gives the sandwich by
``` math
C_i(u)=J_i(t)^*P_i(t+u)J_i(t)
       =I-u^2 B_i(t)-\tfrac12u^3\dot B_i(t)+O(u^4).
```
The right amplitude lost from the left begins with $`-iuT_i^*-iu^2\dot T_i^*/2`$, giving the formula. Thus the corner space is invariant under anticommutators with the four matrices. Bracketing two such maps gives $`[A_H,A_D]=\operatorname{ad}_{[H,D]}`$; bracketing the result with $`A_L`$ gives $`A_{[[H,D],L]}`$. The first property gives every Hermitian anticommutator. Since $`2HXH=A_H^2X-A_{H^2}X`$, rank-one $`H`$’s with nonzero quadratic evaluation give an open set of rank-one projections and hence the whole corner. Transfer to the other arm, invertible nearby overlaps and the second property finish the argument.

The annihilator of the past states is invariant under the adjoint words, by the same chronological argument. It cannot contain a nonzero single-arm element since the initial state has trace one. Thus both $`L_a^*`$’s annihilate it. Their off-diagonal equations give $`[Y_i,P_i(t)]=0`$, and their diagonal equations give a common corner $`J_i^*Y_iJ_i`$ for the two arms. That corner commutes with both $`C_i(u)`$, so it is scalar by the first property. Nearby ranges overlap invertibly, fixing the scalar across the interval. The ranges span, so only a common scalar remains, and normalization makes it zero. Thus both spans are full. Nondegeneracy of the trace pairing gives the ranks $`N=d_f^2+d_g^2`$. Taking limits of linear combinations cannot increase a universal finite rank bound. These are therefore ranks of probability tables, not merely of formal derivative lists.

<span style="color: ink">**Why nonlinear coding does not remove this many variables.**</span> Put $`\tau=\operatorname{tr}X_f+\operatorname{tr}X_g`$ as a functional on the real space of pairs, and $`W=\ker\tau`$. For clarity, the following Lie-algebra argument is about tangent fields, not reverse dissipative evolution. After complexification the only invariant dual subspaces for the $`M_a(t)`$’s are zero, the trace line and the whole dual: the preceding proof of the single-arm assertion did not require a particular initial effect. Hence $`W`$ is irreducible, with no invariant complementary line. The kernel of restriction of the generated Lie algebra to $`W`$ consists of maps $`w\tau`$ with $`w\in W`$. The possible $`w`$’s form an invariant subspace.

If that kernel were zero, the image on $`W`$ would be irreducible with a nonzero trace functional: a generator has trace $`-4m^2-5m(d_a-m)-m(d_b-m)`$, $`m=27`$, also on $`W`$. Such a complex matrix Lie algebra contains the identity. Here is a short justification. The radical $`J`$ of its trace pairing is an ideal. For $`A`$ in the bracket of $`J`$ with the algebra, let $`B`$ act by $`\bar\lambda`$ on each generalized $`A`$-eigenspace. The map $`\operatorname{ad}_B`$ is a polynomial in $`\operatorname{ad}_A`$: interpolate the conjugates of all eigenvalue differences with zero higher jets through the nilpotent orders. Thus $`B`$ normalizes the algebra. Cyclicity gives $`\operatorname{tr}AB=0`$, the sum of the squared eigenvalue moduli with multiplicity. The bracket ideal consists of nilpotents. By Engel’s theorem its common kernel is nonzero and by ideality it is invariant. Thus the bracket is zero, $`J`$ is scalar and pairing with itself makes it zero. The trace functional can now be represented by pairing with a unique element. Cyclicity makes this element central and irreducibility makes it a nonzero scalar.

An injective restriction would therefore give a central lift with image in $`W`$ and identity on $`W`$. Its kernel would be an invariant complementary line, impossible. All $`w\tau`$ occur, also over the reals by taking real parts. At trace one they are constant vector fields of every tangent direction.

Suppose $`k<N-1`$ variable earlier durations give a local embedded image of dimension $`k`$, starting with a point. Leave room for later visits. If every later field $`M_a(t)X`$ were tangent along that image, so would be its brackets, contradicting the constant fields just found on that later interval. Append one sufficiently short visit at a transverse point. Its duration derivative starts with $`10x^2hM_a(t)X`$, and the previous independent directions persist. Induction at positive durations gives an open subset in the trace-one hyperplane. A continuous encoding into fewer than $`N-1`$ real coordinates identifies antipodes on a small sphere by Borsuk–Ulam, which the spanning futures distinguish. Conversely the normalized pair itself attains the bound. There is no assertion of a useful precision or of global preparation of arbitrary matrices.

## How to verify the ranks on an actual launch

Let $`r,\ell>0`$ be the writer duration and load and put $`a_i=\operatorname{tr}(Y_iY_i^*)/3`$, $`z=a_u\ell r^2/\mu`$. Use Hermitian angular generators $`h,k`$, so $`\dot U=i[h,U]`$, $`\dot V=i[k,V]`$. In temporal gauge set writer time to $`rs`$, $`0\le s\le1`$, and regard $`z`$ as independent. The right matter amplitude is $`r`$ times a regular variable. The left change has a factor $`r^2`$. The force has one right factor and the velocity integral one time factor. Thus the rescaled equations are analytic at $`r=0`$, including the current constraint since the initial sheet is normal. The geometry there remains at the mark during the visit. For a test pair $`a,b`$ and incident sheet vector $`m=j,w`$, set
``` math
D=i([a,Q]+Z[a,P]+[b,Z]P).
```
Integrating the right amplitude $`-irsY_u^*\otimes T_R^*m`$ against the left coupling gives terminal angular impulse $`-z\,\Im\langle m,T_D T_R^*m\rangle/3`$ on this pair. Project to the unoccupied velocity by solving $`(\pi_X+\pi_Z)A=h+k`$, where $`\pi`$ projects off each centralizer in traceless Hermitians. Subtract $`(\pi_X A,\pi_Z A)`$. The velocities become $`(-vF,vF)`$, with
``` math
\begin{array}{c|c|c}
 &v&F\\ \hline
 j&-z/9&\tfrac12\begin{pmatrix}0&1&0\\1&0&-1\\0&-1&0\end{pmatrix}\\[3pt]
 w&5z/144&\begin{pmatrix}0&-2&1\\-2&0&1\\1&1&0\end{pmatrix}
\end{array}
```
by substitution. The projection is analytic near the mark since the common stabilizer there is central.

This permits a polynomial test at $`v=1`$ for each launch. Were a Taylor minor identically zero at small physical controls, it would vanish on $`0<z<a_u\ell_0 r^2/\mu`$ and hence in an open neighbourhood of $`r=z=0`$. Its first coefficients in $`r`$ at the mark are polynomials in $`z`$: rescaled coefficient equations at successive orders integrate polynomials in $`s,z`$ and the empty dynamics uses ordinary Taylor multiplication. Nonzero at one test velocity suffices, even if its sign is not physical. Finite intersections of the resulting open dense sets are still open dense. This device does not call for a large experimental load or a negative one.

<span style="color: ink">**Reproducible tests.**</span> The accompanying arithmetic  supplies the following witnesses. Evaluate the four matrices in the first property at the mark. Starting from $`B_f`$, commute up to four times by any of their six pair commutators. The resulting $`1+6+36+216+1296`$ rows of length 729 have rank 729 for both doublets and both launches modulo 18433. Complex conjugates are formed before specialization. For the second property split each family by singular values. A positive squared value $`b`$ gives an 18-space. By constant rescaling its free matrix has upper block $`b T_M`$ and lower block $`T_M^*`$; a zero gives only the left nine-space. Compute the free forward and inverse series through degree 12 by the differential equation. For each ordered pair of the three family directions multiply the inverse on a left matrix unit and the forward on its right. The coefficient columns for all 81 units span ranks $`324,162,81`$ according as zero, one or both members have zero squared value. This checks 36 ordered pairs per launch, using 61441 for the down eigenvalues and 18433 elsewhere. A minor nonzero at a split prime is nonzero in characteristic zero. These are lower certificates meeting dimension bounds, not estimates of singular-value gaps.

<span style="color: ink">**A finite-duration effect.**</span> We need two more ranks for identifying the links. The kernel vectors $`P_0(U)`$ must span the nine sheet directions. On the eight-dimensional traceless real space we need a symmetric trilinear form to be zero if it vanishes on $`(p,p,D)`$ for every $`D`$ and every $`p=P_0(U)-I/3`$ on the curve. There are 120 independent coefficients. Empty-time Taylor degrees 0 through 127 suffice. At the first launch the ranks are 9 and 120. At the second, the constant calculation at the chosen prime yields only 8 and 119. The next term is important.

For the $`w`$ test put $`c=z/3=48/5`$. Through first order the occupied generators are $`(h_0,k_0)s^2+r(h_1,k_1)s^5`$, with $`h_0=6(E_{01}+E_{10})`$, $`k_0=12(E_{00}-E_{11})/5`$. For $`Q,P,Z`$ take the variations $`i[h_0,Q]/3,i[h_0,P]/3,i[k_0,Z]/3`$; subscript 1 denotes this variation with test generators fixed. Integration gives
``` math
\operatorname{tr}(h_1a+k_1b)=-\frac{2c}5\Im
 \langle w,(T_{D_1}T_R^*+T_D T_{R_1}^*/4)w\rangle .
```
The quarter comes from integrating $`s^3`$ in the changing right amplitude. The potential is stationary at the mark. Project as above using the moving $`\pi_U,\pi_V`$, undo the common rotation by $`\exp(-irA_0/3)`$ with $`A_0=A|_{r=0}`$, and shift the empty Taylor origin back by $`r/3`$. The velocity has zero empty angular acceleration at the mark, so this removes the displacement through first order. The second horizontal generator is now
``` math
F+\frac{ir}{125}\begin{pmatrix}
 0&639&107\\-639&0&-532\\-107&532&0
 \end{pmatrix}+O(r^2).
```
Indeed differentiating $`\pi_U`$ gives $`[i\,\mathrm{ad}_{h_0},\pi_X]/3`$ and likewise for the other projection. For a Taylor test $`M_0+rM_1+\cdots`$, the rank of $`\left(\begin{smallmatrix}M_0&M_1\\0&M_0\end{smallmatrix}\right)`$ minus the rank of $`M_0`$ certifies pivots of order zero and one by eliminating a unit minor first. This gives 9 and 120 also at the second launch. The origin shift is a computation on one analytic curve, not a physical reversal.

# Do the two interactions have to use the same history?

A simultaneous change of axes is not a second geometry. A more serious alternative is to let the two interactions carry genuinely different histories, and let unknown family coefficients conceal the difference. On the preceding experiment there is a local answer.

<span style="color: ink">**Comparison class and conclusion.**</span> Keep the two active sizes in their charge order, the two settings, clock, silent intervals, gauge of the free equation, probability rule and form of the contact. Allow different nonzero strengths. Keep the Jordan multiplication, fixed link spectra and common left coordinates within each description, but allow arbitrary constant family matrices of the indicated ranks and three a priori independent smooth link paths:
``` math
R'=Q(U'_f)+V'_f P(U'_f),\qquad
 S'=-\bar\omega P_1(U'_g)-\omega P_2(U'_g).
```
Work sufficiently near the same ordered mark in the respective material frames, with no free grade-diagonal Hamiltonian. If all the last-visitor probabilities agree on the generic experiment of Section <a href="#sec:last-visitor" data-reference-type="ref" data-reference="sec:last-visitor">27</a>, then on a regular interval a *constant* unitary $`L`$ on the three axes satisfies
``` math
U'_f=U'_g=LUL^*,\qquad V'_f=LVL^* .
```
This is a statement about one doublet at a time. Nothing recovers an unused link. We give the proof because identifying a shape at each instant would not identify the history.

## From a probability table to the complex overlaps

Take mixed quadratic coefficients in independent visit lengths, including the last. The past columns span the stated real space and the continuation tests its entire dual, also if a silent open interval is reserved around the cut. In a second realization of the same size, exactly the same relations between columns must hold: use a nonsingular finite subtable and test each additional column against its rows. This gives an invertible real linear map $`\mathcal F`$ on Hermitian pairs; complexify it. The map preserves total trace, since the initial column has trace one and every nonempty generator word has trace zero. Inserting a visit in the reserved interval and using the spanning continuations gives
``` math
\mathcal F\, x(t)^2 M_a(t)=x'(t)^2 M'_a(t)\,\mathcal F .
```
The same map works throughout the interval, which is why we use silent frames. The most negative eigenvalue gives $`x'^2=x^2`$. The common kernel over $`t`$ of $`M_a(2M_a+I)`$ is precisely the whole $`b`$ block: on $`a`$ it forces zero left and mixed entries at every time, and the left ranges span. In the trial the $`b`$ block is in that kernel and has the full required dimension. Interchange $`a,b`$. Thus the comparison is blockwise and trace preserving on each block. The polynomial for $`L_a`$ recovers both the anticommutator on $`a`$ and its transfer into $`b`$. In particular $`\mathcal F`$ intertwines the corner compressions.

At one time identify both corners with $`M_{27}`$. Transfers make the restrictions of $`\mathcal F`$ the same map $`G`$. Compress the anticommutator at a nearby time to these corners. The expansion of $`C_i`$ and the odd brackets give
``` math
G A_H G^{-1}= A_{H'}\quad
                    \text{for every Hermitian }H .
```
Here $`H'`$ need not be known: evaluate the transformed map on the identity and halve. Since these maps are self-adjoint, $`G^*G`$ commutes with the anticommutators and hence also their brackets, the commutator actions of all traceless matrices. It commutes with all left and right multiplications and is scalar. Trace preservation makes $`G`$ unitary for the Hilbert–Schmidt pairing and unital. It preserves adjoints and the Jordan product. Such maps are conjugations, possibly after transpose. Indeed diagonal minimal projections go to orthogonal rank-one projections. Match their axes. Jordan multiplication by these projections puts the image of $`E_{ij}`$ in the span of $`E_{ij},E_{ji}`$; square zero and norm one leave one phased unit. Products along triples fix the orientation and compose the phases, which a diagonal change of axes removes.

This choice of transpose is common and locally constant. The restriction depends continuously on time and the two compact classes are disjoint. Conjugate the reference once if necessary on Hermitian inputs; write $`\sigma`$ for the corresponding choice of identity or entrywise conjugation on amplitudes. For the next paragraph absorb this choice and the implementing unitaries into the frames. Then for either arm
``` math
\mathcal F_i(J_t X J_t^*)=J'_t X J_t'^*,\qquad
 K_{st}=J_s^*J_t,\qquad K'_{st}=c_{st}K_{st},\quad |c_{st}|=1.
```
Indeed compressing twice identifies the maps $`X\mapsto KXK^*`$ and the overlaps are invertible locally. Their phases cannot be chosen independently. Apply the anticommutator at $`s`$ to a $`t`$-corner and compress to $`u`$. The two terms are
``` math
K_{us}K_{st}XK_{tu},\qquad K_{ut}XK_{ts}K_{su}.
```
Their phases are $`c_{us}c_{st}c_{tu}`$ and its conjugate. As maps these tensors are independent if $`K_{us}K_{st}`$ is not proportional to $`K_{ut}`$. This holds on a dense set: at $`u=t`$ the nonscalar quadratic term of $`C_i`$ already suffices, and the reference is analytic. Hence the phase product is one, including exceptional triples by the continuous ratio of the primed and original traces of $`P_uP_sP_t`$ near the diagonal. Rephase from one base time. Equality of the Gram matrices gives a constant unitary $`{\cal U}_i`$ of the active spaces carrying these ranges. Returning to the original frames,
``` math
J'_i(t) W_i(t)={\cal U}_i J_i(t)^\sigma .
```
Both sides use horizontal inclusions, $`J_i^*\dot J_i=0`$, by the off-diagonal free Hamiltonian. Differentiation therefore forces $`\dot W_i=0`$. The transfers identify the two conjugations, so use one constant $`W`$ up to scalar phases.

In particular $`W`$ matches the complex overlaps, not just their squared magnitudes. With $`C=\dot T_i T_i^*`$, the expansion of $`J_i(t)^*J_i(t+h)`$ is
``` math
I-h^2 B_i/2-h^3(C+2C^*)/6+o(h^3)
```
by differentiating the free inverse. The quadratic term and its derivative give $`B_i,\ C+C^*`$; the cubic gives $`C`$. All are identified up to $`W,\sigma`$. No third-order contact reading was used.

## Recovering the ordered links without supplying the mixing matrices

Write $`A_i=Y_iY_i^*`$, $`B=T_R T_R^*`$, $`G=T_S T_S^*`$ (reusing $`G`$ now for a sheet operator). The eigenvalues of $`G`$ are $`1,1/4,0`$ with multiplicities $`2,6,1`$, by taking pairwise averages of the eigenvalues of $`S`$ and squaring their moduli. Thus $`\operatorname{tr}A_g^k=\operatorname{tr}B_g^k/(2+6/4^k)`$, $`k=1,2,3`$, fixing the three roots by Newton’s identities. The actual roots are simple with no positive ratio four, as can also be checked at the split primes. For one positive family root join its two nonzero bands through time. They fill its nine-space since the missing line moves. The comparing nine-space is then also full and is identified by a constant unitary $`H`$, the restriction of $`W`$.

The missing line has unit vector $`P_0(U)`$. Neighbouring projections have positive mutual overlap, so a single phase on $`H`$ matches the projections themselves, allowing for $`\sigma`$. Their span gives preservation of adjoints, trace and identity. On traceless Hermitians subtract the original and transported symmetric cubic tensors obtained by polarizing $`\operatorname{tr}D^3`$. For $`p=P_0-I/3`$, one has $`p^2=p/3+2I/9`$; thus the difference vanishes on $`(p,p,D)`$ for every $`D`$. The rank 120 makes the difference zero. By the trace pairing $`H`$ preserves the Jordan product, so it has the same two types proved for a matrix corner above. In particular $`H T_M H^*=T_{H(M)}`$. Transpose in this statement is complex linear and distinct from $`\sigma`$.

The eigenvalue-one space of $`G`$ has precisely two trace-one rank-one projections, $`P_1,P_2`$. The two possible orders would give $`S'=H(S^\sigma)`$ or $`H((S^*)^\sigma)`$. The latter requires $`\dot T_S T_S^*=\dot T_S^* T_S`$ throughout. The squared Hilbert–Schmidt norm of the difference at the two velocity witnesses is $`15/8,21/2`$, respectively. Thus the cubic overlap fixes the order.

Compress $`B_f`$ and $`\dot T_f T_f^*`$ to the same positive $`g`$ family. The reference multiplier $`\operatorname{tr}(P_i^g A_f)>0`$ uses the family spectral projection $`P_i^g`$; its counterpart cannot vanish. Their ratio $`c^2>0`$ is constant. Thus
``` math
B'=c^2 H B^\sigma H^*,\qquad
 \dot T_{R'}T_{R'}^*=c^2 H(\dot T_R T_R^*)^\sigma H^* .
```
In fact $`R'=\lambda(t)H(R^\sigma)`$ with $`|\lambda|=c`$. To see this, write $`R=X_1+iX_2`$ in Hermitian parts, $`X_j=x_j+c_j I`$ with traceless $`x_j`$. In a Hermitian basis the square is $`T_{X_1}^2+T_{X_2}^2+i[T_{X_2},T_{X_1}]`$. Expand the real part in the basis of maps $`D\mapsto M D N`$ with each factor scalar or traceless. Its doubly traceless tensor is $`(x_1\otimes x_1+x_2\otimes x_2)/2`$. Nonnormality at the mark and nearby makes these vectors independent. Gram factorization fixes them up to $`O(2)`$. Subtract the two traceless squares from the real part and apply to $`I`$: the traceless component is $`2(c_1x_1+c_2x_2)`$. The nonzero commutator term reverses under reflection, leaving just the phase. Apply this argument to the pulled-back, rescaled comparison. The displayed derivative product gives $`\dot\lambda\bar\lambda H B^\sigma H^*=0`$.

Every ordered $`R`$ fixes its own $`P_1`$ axis. Write $`p=\operatorname{tr}R-1,\ b=\det R`$. The other roots satisfy $`z^2-pz+b=0`$. A constant such root requires $`\dot b^2-p\dot p\dot b+b\dot p^2=0`$, by differentiation and elimination. At the two witnesses this expression is $`-3,-72`$. Hence the only constant root is one and $`\lambda=1`$. Neither a family scale nor a phase speed has been inserted.

## Why complex conjugation is not an additional solution

At the mark $`B,G`$ are real in the matrix-unit frame. Their joint commutant is spanned by the identity and $`K(D)=E D^t E`$ for the permutation $`E`$ of axes 1 and 2. Both commute, and stacking the two commutator maps gives rank 79 on 81 columns already modulo 1009. A unital adjoint-preserving unitary in this span is $`I`$ or $`K`$, by its actions on the two parity spaces. The latter fixes $`R`$ and exchanges $`S,S^*`$. The direct comparison therefore uses $`I`$ at the mark and the conjugated one uses $`K`$. By compactness and disjointness of the two Jordan types, near the mark the direct case uses ordinary conjugation near the identity; the other uses conjugation after transpose and would make $`R'`$ unitarily similar to $`R^*`$.

Diagonalize each first link of the phase interaction in its own ordered frame near the mark. The relative second link satisfies
``` math
\operatorname{tr}R=2-V_{11},\qquad
       \det R=V_{00}+\overline{V_{11}},\qquad \operatorname{tr}V=0 .
```
The determinant follows by expanding the fixed column and using unitarity and unit determinant. Near $`Z`$ these diagonals determine $`V`$ up to diagonal conjugation: the derivative $`i(k_{j,j+1}-k_{j-1,j})`$ for a Hermitian generator $`k`$ has real rank four on the six-dimensional orbit, and the diagonal orbit has dimension two. Apply the inverse function theorem on a transverse slice. Similarity to $`R^*`$ would thus also imply similarity to $`\bar R`$, since $`Z`$ is real. But for $`\chi(R)=\det[R,R^*]`$ one has $`\chi(\bar R)=\chi(R)`$ and $`\chi(R^*)=-\chi(R)`$. The two launches give $`-3t^2+O(t^3)`$ and $`48t^2+O(t^3)`$ at the mark. These coefficients use both links through degree two; angular acceleration there is zero. Thus $`\chi`$ does not vanish identically on the generic reference interval.

Only $`H(D)=LDL^*`$ remains. The order of $`S`$ fixes $`U'_g`$. The derivative of $`(U,V)\mapsto R`$, namely $`D`$ in Section <a href="#sec:launch-certificate" data-reference-type="ref" data-reference="sec:launch-certificate">27.4</a>, has real rank 12 on the two six-dimensional orbits at the mark. Use an invertible output minor for local injectivity. Since conjugation respects the ordered product, $`U'_f=U'_g=LUL^*`$ and $`V'_f=LVL^*`$, as asserted. Reversing the product or dropping the free complex overlaps would not justify this conclusion.

<span style="color: ink">**Family information is not a mass prediction.**</span> After aligning the letters one may divide the traces of words in $`B_f,B_g`$ by their sheet traces in $`B,G`$. Use powers one through three of each, the four products of powers one and two, and $`fgf^2g^2`$. None of the eleven denominators vanishes near the mark; the last there is $`11041/2048`$. The two Vandermonde systems give the squared overlaps of all simple family axes, including the neutral zero. In the first family eigenbasis, with eigenvalues $`d_i`$ and $`A_g=D`$, the imaginary part of the last family trace is
``` math
(d_1-d_2)(d_2-d_3)(d_3-d_1)\Im(D_{12}D_{23}D_{31}).
```
The diagonals of $`D,D^2`$ give the three off-diagonal moduli and the determinant fixes the real part of this product. Two basis phases remove two arguments. This identifies the left family data of the reference up to common basis, not the right bases or an absolute experimental unit. Compare the distinct forward and input questions in .

## A smaller experiment with two contrasting signs

The sufficiency theorem uses many possible schedules. For a separate test of motion use just one fresh contact after a writer. Let $`e,u`$ start on the left, in the same choice of $`j,w`$ at entrance, with uniform independent families and the same nonzero spin contraction. At gap $`t`$ after release use contact duration $`h`$ and vary the free time $`\tau<t`$ between admission and contact. Write $`D_t(h,\tau)`$ for the spatial miss probability and $`q_t=1-D_t(h,\tau)/D_t(h,0)`$, with the same contact profile. The leading $`25x^2h^2`$ multiplies the product of the two left probabilities and cancels in the ratio. A common multiplicative efficiency also cancels, not an additive background. Put $`C_m(t)=\lim_{\tau\downarrow0}\lim_{h\downarrow0}q_t/\tau^2`$. In the ordered frame of $`U`$, with $`V`$ now its relative second link and $`a=a_e+a_u`$, one obtains
``` math
C_j=\frac a3(4+2\Re V_{22}),\qquad C_w=\frac a4(5-|V_{11}|^2).
```
Indeed the first free right amplitude gives $`C_m=a\|T_R^*m\|^2`$. Expand $`\operatorname{tr}R^*R`$ for the first, and use $`R E_{11}=E_{11}`$ for the second.

Allow $`\kappa\ge0`$, put $`\Omega^2=2\kappa/\mu`$ and $`s(t)=\sin(\Omega t)/\Omega`$ with value $`t`$ at zero frequency. Use the $`z`$ of Section <a href="#sec:launch-certificate" data-reference-type="ref" data-reference="sec:launch-certificate">27.4</a>. The writer rows and reader columns are in $`j,w`$ order:
``` math
\left(\frac{C_m(t)}{C_m^{\rm blank}}-1\right)
  = z^2s(t)^2
 \begin{pmatrix}1/324&-4/405\\25/3456&-5/576\end{pmatrix}
  +O(r^5).
```
To see why no term linear in load enters, transpose $`U`$ and conjugate $`V`$, conjugate the writer in singular family coordinates and flip its right grade. The Schrödinger equation is unchanged but the matter action changes sign. Reversing the formal load restores the full equations and constraint. Both initial conditions, the curvature norm, the horizontal removal and the readings are invariant. Thus the analytic readings are even in $`z`$. At fixed load it suffices to take the quadratic coefficient at $`r=0`$.

For that coefficient write $`L`$ for the relative second link, $`f`$ for its second horizontal generator and $`D`$ for the cyclic subdiagonal of $`L`$ including the corner. The curl potential is $`\kappa(3-\|D\|^2)/2`$. Variation gives
``` math
\dot L=2i[f,L],\quad 3\mu\dot f=-\kappa\,\Im_H[L,D^*],
 \qquad \Im_H A=(A-A^*)/(2i).
```
For $`L(y)=e^{2iyF}Ze^{-2iyF}`$ the angular gradient divided by $`\kappa`$ is $`6yF+O(y^3)`$: the cyclic subdiagonal of $`[F,Z]`$ vanishes and $`F+ZFZ^*+Z^*FZ=0`$ cancels the second-order skew part. Thus $`L(vs(t)),v\dot s(t)F`$ solve the initial-value equations through degree two in $`v`$ on bounded gaps. The two $`(L'_{11}(0),L''_{22}(0))`$ pairs are $`(-2i,1),(6i,24)`$. Substitution gives the matrix .

For two positive gaps with distinct $`s(t)^2`$ put $`\Delta_m=C_m(t_2)/C_m(t_1)-1`$. With consistent writer preparations the limiting ratios are
``` math
\lim_{r\downarrow0}\Delta_w/\Delta_j=
  \begin{cases}-16/5&\text{for writer }j,\\-6/5&\text{for writer }w.\end{cases}
```
There is a positive-duration version under uniform smoothness. Set $`G(y)=[2q_t(y,y)-q_t(2y,y)]/y^2`$. Since $`q_t`$ vanishes at $`\tau=0`$, the unwanted mixed quadratic $`h\tau`$ cancels. Then $`\sum_{k=1}^5(-1)^{k-1}{5\choose k}G(kr)`$ recovers $`C_m(t)+O(r^5)`$ by cancellation of powers one to four. The signal itself is order $`r^4`$. Existence of this limit makes no claim about noise, access to the two incident states or a feasible number of trials.

<span style="color: ink">**Physical meaning.**</span> A persistent geometry can be required by the complete set of future tests even when no visitor reports its internal result. Conversely a rule that keeps only total probability, a decoupled material connection, or a spatially constant contact does not supply these data. Choosing the physical measurements, proving that the interaction really reaches them, and distinguishing their ratios from competing models remain physical questions. Neither this finite history nor the arithmetic label alone supplies the global holomorphic object.

# What would complete the construction?

<span style="color: ink">**Two different tests of the same geometry.**</span> At equal rates the comparison of Section <a href="#sec:scale" data-reference-type="ref" data-reference="sec:scale">12</a> is positive, but its restriction to the doubly active sector vanishes.

The dynamical experiment in instead perturbs a stationary source in a real slice of this same coefficient algebra. Two doubly active directions can then exchange energy through a change of the Hessian at the displaced equilibrium. The leading fraction in one initially unforced direction is $`1/36`$ at its first maximum for matching nonzero metric derivatives, and zero for flat comparisons. There is no contradiction: one test compares fixed operators and the other probes their response to a displacement. The second requires a kinetic metric, an occupied source and a preparation. Neither test selects a gravitational action, a time unit or a dark matter abundance.

<span style="color: ink">**Three physical requirements.**</span>

The strongest shared results are identities with specified domains: the cyclic residue, the weak orbit, the finite response and the current count. Three further comparisons would turn them into a stronger physical statement.

1.  Check the hypotheses of Section <a href="#sec:marked-order" data-reference-type="ref" data-reference="sec:marked-order">3.2</a> for the intended global object. Where they apply, the unit is obstructed. A realization using multiples would need its own existence argument and its own descent to the required physical data.

2.  Specify the physical trace and connection transport. In the split comparison of Section 4, identify the classes whose dual pairings the transport must preserve. An ordinary positive-weight, source-free identification satisfying the compact surface hypotheses fails. A signed realization needs an independent derivation and a differential, not merely numerical, cancellation.

3.  Derive an evolution and state pairing from the same action. For Sections <a href="#sec:history-flux" data-reference-type="ref" data-reference="sec:history-flux">17</a>–<a href="#sec:history-reading" data-reference-type="ref" data-reference="sec:history-reading">18</a>, test whether its variations source the mixed storage term $`P_3 A_s P_6`$ and whether the output permits the off-diagonal comparison of the first two marks. Neither follows from the scalar first-count rate. For the comparison in Section <a href="#sec:projection" data-reference-type="ref" data-reference="sec:projection">15</a>, determine whether the relative return preserves both response functionals after all fields and compensating currents are varied. Test the normal equations on the full retained family, then test descent on its actual domain. Supply the interactions and sewn worldsheet amplitudes before using a protected character as evidence of a complete quantum theory.

These conditions explain why a successful downstream calculation can constrain the geometric source without proving global existence by reversal. In particular a common orbit identifies which fields one would like to retain. The response to a displacement away from that orbit determines whether retaining them is consistent.

# Evidence and reproducibility

The companion index identifies the working manuscripts, proof modules and calculation files. The curated results are referenced at revision `f141a20ea23c` of [mtt-results-repro](https://github.com/PeterNero/mtt-results-repro). The ten replays use the fixed input records and archived solver returns. Checking a file digest establishes identity, not correctness; the replays include direct algebraic reconstructions, numerical comparisons and checks of solver coverage. In particular the mirror exclusions rely on the solver, whereas the fixed-grid quartic bound uses interval estimates. The protected trace uses the later normalization check rather than the earlier failing control. The finite proof references do not certify every analytic or experimental assumption in this synthesis.

<div class="thebibliography">

99 P. Nero, *Auditing Heterotic Flux Compactifications*, working v10 (2026), marked unit and multiples. P. Nero, *Marked signed boundary calculations*, December 2026. Research archive: odd orbit, quadratic comparison, period order and odd middle tests. The evidence index specifies their different field and covering hypotheses. OpenAI, *Monodromy and algebraic relations among periods*, [11 December 2026 preprint](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf), period orbit bound. P. Nero, *Full Q79, joint calculation supplement*, 24 December 2026. The evidence index gives the grade, contrast and profile checks, the fermion return and the two time-ordered tests. P. Nero, *WeakReturn and NeutralMotion*, local Lean supplements (2026). Source modules and build receipts are separate from the published collection. P. Nero, *From Modal Triplet Theory to Noncommutative Geometry*, working v13 (2026), sector and charge tests. P. Nero, *Recursive Closure Consistency in Modal Triplet Theory*, working 0.10 (2026), order of visits and calibrated recovery.

P. Nero, *The ordered surface and the minimal common reading*, joint Full Q79 calculation supplement (2026). Framed member starting `9fbea0b77d84`; nine-flex certificate, ordered splitting, scalar obstruction and plane comparison. R. Miranda, *Triple covers in algebraic geometry*, Amer. J. Math. **107** (1985), 1123–1158, esp. sections 2.8.2 and 3. [Author’s copy](https://www.math.colostate.edu/~miranda/preprints/TripleCoversInAG.pdf).

P. Nero, *Auditing Heterotic Flux Compactifications on Iwasawa and Lens–Nil Geometries: Bundle Obstructions and a q=79 Fu–Yau Completion Contract*, v9 (2026). <https://doi.org/10.5281/zenodo.25501179>

P. Nero, *Modal Triplet Theory and the Hull–Strominger System: A Conditional Fixed-Point Correspondence and the q=79 Completion Boundary*, v4 (2026). <https://doi.org/10.5281/zenodo.25502453>

P. Nero, *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows: From Nonlinear Defects to Tangent Semigroups, with the Physical-Action Boundary*, v21 (2026). <https://doi.org/10.5281/zenodo.25507212>

P. Nero, *The Proto-Spinor: Conditional Spinorial Closure and the q79 Interface*, v13 (2026). <https://doi.org/10.5281/zenodo.25504559>

P. Nero, *From Modal Triplet Theory to Noncommutative Geometry: A Typed Almost-Commutative Encoding and Its Current Finite-Triple Frontier*, v11 (2026). <https://doi.org/10.5281/zenodo.25501294>

P. Nero, *From Modal Triplet Theory to a Standard-Model Sector Exact Finite Structure, Profile-Level Equivalence, and the No-Knob Boundary*, v9 (2026). <https://doi.org/10.5281/zenodo.25502391>

P. Nero, *The Spectral Action as a Conditional Shadow of Coherent Fixed-Point Geometry A source contract between Modal Triplet Theory and almost-commutative geometry*, v4 (2026). <https://doi.org/10.5281/zenodo.25504639>

P. Nero, *Closure Geometry and a Regime-Local Ten-Dimensional Action Ansatz*, v8 (2026). <https://doi.org/10.5281/zenodo.25500311>

P. Nero, *The Projection–Admissibility Principle Descent, Recovery, and Structural Constraints on Effective Description*, v4 (2026). <https://doi.org/10.5281/zenodo.25504457>

P. Nero, *Modal Triplet Theory: Perturbative Coherent-Sector Quantum Gravity and the Heterotic UV-Completion Boundary*, v9 (2026). <https://doi.org/10.5281/zenodo.25502622>

P. Nero, *Execution of Modal Triplet Theory I: Gauge, HYM, Threshold, and Axion Status after Profile-Standard SM Closure*, v5 (2026). <https://doi.org/10.5281/zenodo.25500403>, forward and inverse mass calculations.

P. Nero, *Recursive Closure Consistency in Modal Triplet Theory: A Characterization of the Log-Determinant Gap*, companion manuscript 0.4 (2026), Sec. 6. P. Nero, *Resonant Transfer in a Three-Sheet Closure Model*, 0.2 (2026). <https://doi.org/10.5281/zenodo.25507651>, Secs. 4–5.

D. Israël and M. Sarkis, *Dressed elliptic genus of heterotic compactifications with torsion and general bundles*, Sec. 4.2, [arXiv:1606.08982v3](https://arxiv.org/abs/1606.08982v3) (2016). P. Nero, *Full Q79 calculation records*, 12–19 December 2026. Relative-state panel, marked return, finite response, ten replays and protected trace supplement. Research archive, base `f00d81dbca5a` plus the private calculation supplements. The companion evidence index gives file names and distinguishes recomputed quantities from archived solver results. P. Nero, *Theta-Closure and Execution Program*, Lean sources, base `afabc1ba14d3` with the working sources identified in the index. In particular `SignedMembrane`, `GlobalExistence`, `AnomalySlice` and `MatchedDescent`. The transport supplement uses the split entry counts and the exact force identities. Its Lean reductions cover the dimension formulas, infinitesimal matrix tests, pairing implication, finite differential and compensating path. The sheaf calculations and the geometric identifications in Section 4 are written arguments. P. Nero, *A pair of honest instanton blocks realizing the signed Q79 class* and *Gauge algebra of the four-slot split instanton*, research notes in . See Secs. 1–7 of the signed instanton construction and Secs. 1–2 of the gauge calculation for the fixed Serre data, the exact sequences and the untwisted dimensions. The framed orbit is specified in . P. Nero, *Does the signed Q79 repair balance the internal metric?*, Secs. 3–6, and the paired-link, defect force and transport calculations in . The adjoining proof index identifies the analytic inputs and the formal checks separately. H. Grauert, *Ein Theorem der analytischen Garbentheorie und die Modulräume komplexer Strukturen*, Publ. Math. IHES **5** (1960), 5–64, [article and correction](https://numdam.org/item/PMIHES_1960__5__5_0/). P. Nero, *Modal Triplet Theory and Nonrelativistic Quantum Mechanics: A Coherent-Sector Reconstruction and the Born-Source Boundary*, v6 (2026). <https://doi.org/10.5281/zenodo.25502364>, selected binary recorder.

P. Busch and J. Singh, *Lüders theorem for unsharp quantum measurements*, Phys. Lett. A **249** (1998), 10–12, [arXiv:1304.0054](https://arxiv.org/abs/1304.0054). P. Nero, *Full Q79: recursive observations and the four-setting test*, 22–23 December 2026. Working calculation supplement and input inventory for the earlier calculation. Includes the finite operators, the charge and reuse identities, the controlled profile comparisons and the detector test. These earlier results are written arguments and exact algebra checks, not a Lean release. P. Nero, *The Book on Modal Triplet Theory*, v13 (2026), chapter *Why the Pattern One, Two, Three Appears*. P. Nero, *Does recursive reuse force one Higgs mass and one doublet?*, 22 December 2026, Secs. 1–2, and *Does the uniform shift survive as a physical field?*, 23 December 2026. Working calculations in the evidence index. P. Nero, *Recursive Closure Consistency in Modal Triplet Theory: Testing Recursive Reuse and the Origin of the Einstein-Hilbert Term*, 0.7 (2026). <https://doi.org/10.5281/zenodo.25507595>, Sec. 7.

M. Szücs and P. Ván, Thermodynamic compatibility, holographic property, and wave-function representation of generalized weakly nonlocal self-gravitating non-relativistic fluids, *Physics of Fluids* **38**, 118116 (2026), [journal article](https://doi.org/10.1063/5.0341757); [preprint](https://arxiv.org/abs/2504.07296), Eqs. (145), (167)–(171). P. Nero, *A fixed past and a moving state: a Full Q79 record test*, 23 December 2026, Secs. 1–3. P. Nero, *Does the Full Q79 action supply the weak exchange?*, 23 December 2026, Secs. 2–4, working calculation. P. Nero, *Can the physical action identify Q79’s three directions?*, 23 December 2026, local Lean supplement, `ActionSpace` and `Comparison`. The new scale and field calculations in this manuscript are separate written results. P. Nero, *The two-position response and the Q79 fixed-point projection*, local Lean proof supplement, 24 December 2026. The proof index identifies the sources for the two response matrices, the relative transport, the projection and the independent variation of the particle state. P. Nero, *Full Q79: can matter follow a geometry that recovers?*, Sections 1–5, and *Release*, Sections 3–5, private calculation supplement, 24 December 2026. The checks `gauge_profile_check.py` and `release_check.py` use the frozen matrices, not a new fit. The common-plane identity and reaction at the mark are checked in `bridge_check.py` using the operators of *Ordered momentum and the carried reference on Full Q79*. These additions are finite algebra and analytical arguments, not a new Lean audit. P. Nero, *Full Q79: repair order, transport of harmonic charge and repair transfer*, private exact matrix checks and written proofs, 24 December 2026. P. Nero, *Recursive Closure Consistency in Modal Triplet Theory*, draft 0.8, Sec. 9, comparison of frame transports. P. Nero, *The Proto-Spinor*, v14, active residual reconstruction in the 864-dimensional carrier. P. Nero, *Cohesive Closure Repair and Its Hodge, Kernel, and Projection Shadows*, v22, minimum cost of a past. P. Nero, *Measurement as Physical Disturbance, Outcome Completion, and Record Stabilization*, v9, separate readings. P. Nero, *From Modal Triplet Theory to a Standard-Model Sector Exact Finite Structure, Profile-Level Equivalence, and the No-Knob Boundary*, Zenodo, version 13 (2026). <https://doi.org/10.5281/zenodo.16950516> P. Nero, *Closure Geometry and a Regime-Local Ten-Dimensional Action Ansatz*, Zenodo, version 13 (2026). <https://doi.org/10.5281/zenodo.19535591> P. Nero, *From Modal Triplet Theory to Noncommutative Geometry: A Typed Almost-Commutative Encoding and Its Current Finite-Triple Frontier*, Zenodo, version 15 (2026). <https://doi.org/10.5281/zenodo.17162075> P. Nero, *Machine-Verified Foundations of Modal Triplet Theory: From Recursive Fixed Points to the Q79 Construction and Its Physical Completion Conditions*, Zenodo, version 0.6 (2026). <https://doi.org/10.5281/zenodo.25508032> P. Nero, *The Projection–Admissibility Principle Descent, Recovery, and Structural Constraints on Effective Description*, Zenodo, version 8 (2026). <https://doi.org/10.5281/zenodo.18255838> P. Nero, *Parameters, Source Provenance, and Structural Falsifiability in Modal Triplet Theory An Auditable Identifiability Ledger*, Zenodo, version 8 (2026). <https://doi.org/10.5281/zenodo.18255573> F. A. Pollock et al., *Non-Markovian quantum processes: complete framework and efficient characterization*, Phys. Rev. A 97, 012127 (2018). <https://doi.org/10.1103/PhysRevA.97.012127> D. Burgarth and K. Yuasa, *Identifiability of open quantum systems*, Phys. Rev. A 89, 030302(R) (2014). <https://doi.org/10.1103/PhysRevA.89.030302> P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>

</div>
