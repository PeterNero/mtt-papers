---
abstract: |
  We ask which Standard Model properties follow from the finite construction of Modal Triplet Theory and which remain data. Given the completed incidence, we obtain the faithful gauge quotient $`(\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1))/\mathbb{Z}_6`$, the charge ratios and the anomaly tests. The supplied three-family operator has rank 92 on 96 slots. We then solve the selected quark-mixing equations without using the three target angles as arguments. The first equation is a contraction in a specified family convention. With the admitted charged magnitudes both phase choices tested reproduce the three sines to within 0.000236 of their separate archived error scales. The bare geometric phase itself lies outside the specified comparison rectangle in two conventions. This is a profile test, not a held-out likelihood. We distinguish identifying family coefficients by future observations from selecting their values in the action. The formal reconstruction uses matching fields, action and free contractions. A common positive trace fails the stated scalar normalization tests. The twelve adopted obligations allow calibrated inputs; their completion is not a parameter-free derivation of the observed Standard Model.
current_version: "v13"
date: 31 December 2026
generated_from_main_tex_sha256: 309d573c8de3b652ded60ec6afaa8ed15d0622f75d8711c618644f6867ef5bf6
paper_id: modal-triplet-theory-from-mtt-to-standard-model-a-rigor-923ad6b1
release_state: edition
title: "From Modal Triplet Theory to a Standard-Model Sector Exact Finite Structure, Profile-Level Equivalence, and the No-Knob Boundary"
author:
- Peter Nero
---

# Revision note: Version 13

**Supersedes.** Version 12.

**Reason.** An angle read from an input matrix need not be a forward calculation of that angle.

**Resolution.** Solve the three selected equations in a fixed family frame. Test the phase, the effect of relabelling and the hypothesis of selection by a scalar trace.

**Retained content.** The fixed Full Q79 construction, declared inputs, representation and conditional reconstruction are unchanged.

**Remaining boundary.** The selection of the charged magnitudes, phase and physical action remains separate from the inverse experiment.

# What Question Is Actually Answered?

There are several inequivalent meanings of “derive the Standard Model.” A construction may recover the SM gauge representation but not its couplings. It may reproduce a measured parameter point without predicting that point. It may build a finite Dirac operator but still borrow the quantum field theory used to interpret it. Confusing these tasks makes a calculation look stronger than it is and also hides genuine progress.

The current MTT result answers the following precise question:

> Can one selected finite MTT branch carry the exact SM representation and finite-geometric operator structure, and can that branch be mapped to the renormalized SM at a declared measured parameter point with executable precision transport?

The finite representation admits the comparison below. For the observables we specify the additional dictionary used in the released parity convention. Deriving its inputs from the geometry remains open.

## Four status tiers

<div class="definition">

**Definition 1** (Structural, profile, equivalence, and prediction tiers). For this paper the following terms have fixed meanings.

1.  A *structural exact* result uses discrete or symbolic source data and verifies the stated algebraic identity without observed SM values.

2.  A *profile* result executes a mathematically definite operator after a declared set of measured or calibrated entries has been supplied.

3.  *Embedded renormalized-SM equivalence* means that the selected branch is identified with the same renormalized SM action, parameter point, scheme, and observable functor. It is an existence and consistency statement at that point.

4.  A *strict no-knob prediction* requires the numerical values to be emitted by a selected upstream MTT source before comparison with the observations used to test them.

</div>

The status words are part of the mathematics. A profile theorem does not become a prediction because its matrix calculation is exact after the entries are inserted. Conversely, use of a profile does not invalidate an exact theorem about the representation, anomaly lattice, or operator identities surrounding it.

# The Two Finite Matrices Have Different Jobs

Two matrix sizes recur in the calculation program. They should not be conflated.

## The $`27\times27`$ qutrit–Weyl realization

Let $`X,Z\in\operatorname{End}(\mathbb{C}^3)`$ be the qutrit shift and clock operators,
``` math
\begin{equation}
ZX=\omega XZ,\qquad X^3=Z^3=I,\qquad
\omega=\exp(2\pi i/3).
\end{equation}
```
The nine Weyl operators $`W_{ab}=Z^aX^b`$, $`a,b\in\mathbb{Z}_3`$, form an orthogonal basis of $`\operatorname{HS}(\mathbb{C}^3)`$. The selected finite carrier is
``` math
\begin{equation}
\mathcal{H}_Q=\mathbb{C}^3_{\mathrm{class}}\otimes\operatorname{HS}(\mathbb{C}^3_{\mathrm{qutrit}}),
\qquad \dim_{\mathbb{C}}\mathcal{H}_Q=3\cdot9=27,
\end{equation}
```
with ordered basis $`|c,a,b\rangle`$. Write $`W_p=Z^a X^b`$ for $`p=(a,b)`$. The identity $`ZX=\omega XZ`$ gives
``` math
W_{ab}W_{uv}=\omega^{-ub}W_{a+u,b+v},\qquad
  \operatorname{Tr}(W_p^\dagger W_{p'})=3\delta_{pp'} .
```
Indeed the trace requires equal shifts. The remaining sum of three phases vanishes unless the clocks agree. This gives a basis by dimension. In these coordinates the two left actions are
``` math
L_X|c,a,b\rangle=\omega^{-a}|c,a,b+1\rangle,\qquad
 L_Z|c,a,b\rangle=|c,a+1,b\rangle .
```
Each has exactly one entry of modulus one in each column and each row, so both are unitary of rank 27. Substitution gives $`L_ZL_X=\omega L_XL_Z`$ exactly. The released floating calculation reports a residual below $`3\times10^{-15}`$.

There are two different algebra dimensions. Every word in the common actions reduces to a scalar multiple of $`L_Z^a L_X^b`$. Acting on a single $`|c,0,0\rangle`$ proves independence of these nine operators. To reach dimension 27 one includes the three class projectors $`P_c`$. The operators $`P_c L_Z^aL_X^b`$ are independent by testing each $`|c,0,0\rangle`$ separately. They span the block algebra because the class projectors commute with the common actions. None of these counts uses a particle mass or assigns the 27 entries to particles.

## The $`96\times96`$ finite Dirac operator

The second matrix acts on the completed finite fermion Hilbert space. There are sixteen left-handed Weyl slots per family when a neutral singlet is included, forty-eight slots for three families, and the real finite geometry includes the conjugate sector, giving dimension $`96`$. The finite Dirac operator $`D_F`$ connects left and right representation slots and carries the Yukawa and neutral-mass blocks.

Thus the dimensions answer different questions:

<div class="center">

<div class="tabularx">

0.94@L0.17Y Y@ Object & What indexes its basis & What it establishes
$`27\times27`$ & Three discrete classes times nine qutrit–Weyl operators & A faithful finite left-action realization of the selected Weyl carrier
$`96\times96`$ & Three-family particle and conjugate finite-fermion slots & The finite Dirac, grading, reality, order-zero, and order-one calculations at the declared profile

</div>

</div>

Neither dimension is the dimension of spacetime, and neither is a conventional SM requirement. They are dimensions of two MTT finite carriers.

# Exact Gauge and Chiral Structure

## Native bundle automorphisms

The selected rank-one, rank-two, and determinant-trivial rank-three carrier tensors have native automorphism groups
``` math
\begin{equation}
\mathrm{U}(1),\qquad \operatorname{USp}(2)=\mathrm{SU}(2),\qquad \mathrm{SU}(3),
\end{equation}
```
respectively. On the selected chiral representation, the central element
``` math
\begin{equation}
(\omega_3,-1,e^{i\pi/3})
\end{equation}
```
acts trivially and generates a six-element kernel. The faithful image of this particular field representation is therefore
``` math
\begin{equation}
G_{\mathrm{SM}}=\frac{\mathrm{SU}(3)_C\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y}{\mathbb{Z}_6}.
\end{equation}
```
This is an exact statement about the selected representation. It should not be confused with an experimental determination of the complete global line-operator spectrum: local SM fields alone can be compatible with several quotients, as emphasized in the standard analysis of global SM gauge structure .

## Three-family chiral carrier

Using left-handed Weyl notation, one family is
``` math
\begin{equation}
\mathcal{H}_{16}=Q\oplus u^c\oplus d^c\oplus L\oplus e^c\oplus N^c,
\qquad
\mathcal{H}_{\mathrm{ch}}=\mathbb{C}^3_{\mathrm{family}}\otimes\mathcal{H}_{16}.
\end{equation}
```
The gauge action is family diagonal,
``` math
\begin{equation}
\rho_{\mathrm{ch}}(g)=I_3\otimes\rho_{16}(g),
\end{equation}
```
and the six rows are
``` math
\begin{equation}
\begin{aligned}
Q&:(\mathbf3,\mathbf2)_{1/6},&
u^c&:(\bar{\mathbf3},\mathbf1)_{-2/3},&
d^c&:(\bar{\mathbf3},\mathbf1)_{1/3},\\
L&:(\mathbf1,\mathbf2)_{-1/2},&
e^c&:(\mathbf1,\mathbf1)_{1},&
N^c&:(\mathbf1,\mathbf1)_{0}.
\end{aligned}
\end{equation}
```
The Higgs row $`(\mathbf1,\mathbf2)_{1/2}`$ is scalar and contributes no chiral gauge anomaly.

## Anomaly audit

The cancellation can be seen without a numerical fit. Per family,
``` math
\begin{align}
\mathrm{SU}(3)^3 &: 2-1-1=0,\\
\mathrm{SU}(3)^2\mathrm{U}(1)_Y &: 2\left(\frac12\right)\frac16
 +\left(\frac12\right)\left(-\frac23\right)
 +\left(\frac12\right)\frac13=0,\\
\mathrm{SU}(2)^2\mathrm{U}(1)_Y &: 3\left(\frac12\right)\frac16
 +\left(\frac12\right)\left(-\frac12\right)=0,\\
\mathrm{grav}^2\mathrm{U}(1)_Y &: 6\frac16+3\left(-\frac23\right)
 +3\frac13+2\left(-\frac12\right)+1=0,\\
\mathrm{U}(1)_Y^3 &: 6\left(\frac16\right)^3+3\left(-\frac23\right)^3
 +3\left(\frac13\right)^3+2\left(-\frac12\right)^3+1=0.
\end{align}
```
There are four $`\mathrm{SU}(2)`$ doublets per family after color multiplicity and hence twelve for three families, so the global Witten anomaly is absent . The released representation packet evaluates the same coefficients on the same forty-eight-state carrier, rather than combining anomaly statements from unrelated conventions.

<div class="proposition">

**Proposition 2** (Exact finite gauge-content result). *Fix the Hermitian line, weak alternating form, colour volume and six representation rows above. The action on three identical families has kernel $`\mathbb{Z}_6`$ and descends faithfully to $`G_{\mathrm{SM}}`$. Its linear and cubic chiral traces vanish, and it has twelve weak doublets. Within the three-phase lattice below, primitivity and positive quark charge select a unique solution to the anomaly equations.*

</div>

<div class="proof">

*Proof.* A unitary weak matrix $`W`$ preserves the alternating matrix $`J`$ exactly when $`\det W=1`$, since $`WJW^t=(\det W)J`$. Preserving a nonzero colour volume likewise imposes $`\det C=1`$. Write $`z`$ for the unit phase in integer units $`6Y`$. The particle matrices on the three charged singlets are $`z^4 C,z^{-2}C,z^{-6}`$. Entrywise conjugation is multiplicative and involutive. The six left-handed blocks are therefore
``` math
z(C\otimes W),\quad z^{-4}\bar C,\quad z^2\bar C,\quad
  z^{-3}W,\quad z^6,\quad 1 .
```
An identity action forces $`z^6=1`$ from the charged lepton, $`C=z^2 I_3`$ from the down singlet and $`W=z^3 I_2`$ from the lepton doublet. Substitution gives identity on every block. The six choices are distinct by their phase and repeating a family leaves this test unchanged.

At the identity the determinant conditions give traceless derivatives $`X,Y`$ of $`C,W`$. Unitarity gives $`\bar X=-X^t`$. If $`z'=t`$ the quark generator is $`X\otimes I+I\otimes Y+tI`$, and the two conjugate colour generators are $`-X^t-4tI`$ and $`-X^t+2tI`$. The remaining generators are $`Y-3tI,6t,0`$. The displayed cancellations apply to this same action. For example, expanding the cube also uses $`\operatorname{Tr}(Y^3)=0`$ for traceless two-by-two $`Y`$. Polarization gives the symmetric trilinear test. Three copies multiply the traces by three and give $`3(3+1)=12`$ weak doublets.

The three integer phases $`(a,m,v)`$ assign $`(-m,m-a,a+m,-a,2a,a-v)`$. The weak and gravitational equations give $`a=-3m=v`$, and both remaining coefficients then vanish. Primitivity and $`-m>0`$ give $`(3,-1,3)`$. Outside this lattice one may add any integer multiple of $`(1,-1,-1,-3,3,3)`$ to the selected charge vector and still pass the four Abelian tests by expansion. Thus the result uses the specified phase action. It settles the displayed tests, leaving possible additional anomaly-line conditions on other backgrounds to a separate analysis. ◻

</div>

## What the finite gauge spectra add

Representation content and a kinetic operator answer different questions. The released gauge-spectrum packets supply the latter on the nine-state finite base $`\mathbb F_3^2`$, with eigenvalues $`0,g,2g`$ of multiplicities $`1,4,4`$ and $`g\simeq4.386490844928604`$ in the packet’s selected units. Tensoring the base operator with the adjoint, and using the selected unitary transport $`U`$ for the weak sector, gives
``` math
\begin{equation}
\Delta_2^{\rm fin}=U(\Delta_{\mathbb F_3^2}\otimes I_3)U^{-1},\qquad
\Delta_3^{\rm fin}=\Delta_{\mathbb F_3^2}\otimes I_8.
\end{equation}
```
The weak multiplicities are $`(3,12,12)`$ and the color multiplicities are $`(8,32,32)`$. For color the admitted background is central and hence acts trivially in the adjoint. These are finite-dimensional exactness statements, not zero-error truncations of an arbitrary continuum HYM operator. In particular, $`U`$ is an operator in the transport-closed quotient; raw multiplication in a twenty-seven-mode Fourier truncation is not its substitute.

The two packets complete the ten finite spectral rows. Their common base contribution gives a common scale shift in the normalized logarithmic calculation. It does not fix a general heat integral. In the 27-mode convention the Higgs replaces two family zero modes by unit modes. Writing $`T_F,T_H`$ for the family and Higgs heat traces, and $`+`$ for restriction to the positive spectrum, gives
``` math
\Delta\log\det{}'=2\log 1=0,\qquad
 T_H(t)-T_F(t)=2(e^{-t}-1),\qquad T_H^+(t)-T_F^+(t)=2e^{-t}.
```
With the one-loop weights the extra scalar contribution has direction $`h=(1/10,1/6,0)`$. A universal term plus a multiple of $`h`$ obeys $`5(K_1-K_3)=3(K_2-K_3)`$, contrary to the profile below. This tests that particular prescription, not every possible threshold operator. The combined gauge/ghost indices are $`-22/3`$ and $`-11`$; multiplying an additional continuum ghost determinant into those already combined indices would double count without a new factorization theorem. The later positive-density construction below adds genuinely different operator information rather than reopening these spectral rows .

# Finite Geometry and the Higgs Module

## A no-go result and its minimal completion

For a KO-dimension-six finite geometry, the original three-summand algebra $`\mathbb{C}\oplus\mathbb H\oplus M_3(\mathbb{C})`$ has two problems when the selected neutral singlet is included. The $`N_R:\mathbb{C}\!\to\!\mathbb{C}`$ self-edge obstructs orientability, in agreement with the known right-handed-neutrino issue , and the one-family intersection form
``` math
\begin{equation}
\begin{pmatrix}
0&2&2\\[-1mm]
-2&0&-2\\[-1mm]
-2&2&0
\end{pmatrix}
\end{equation}
```
is antisymmetric of odd size and has determinant zero.

For the admitted neutral slot $`1_M=N^c`$ one may introduce an independent complex summand acting by all of
``` math
\begin{equation}
\mathbb{C}_N=\operatorname{End}_{\mathbb{C}}(1_M),\qquad
\mathcal{A}_F'=\mathbb{C}\oplus\mathbb H\oplus M_3(\mathbb{C})\oplus\mathbb{C}_N.
\end{equation}
```
Moving the neutral edge to the distinct $`\mathbb{C}_N`$ sheet is an extension choice. Its action on the line must be complex scalar and the full action faithful. The line alone does not force the new central idempotent. In the completed representation the Hochschild zero-cycle uses *complex* coefficients. Restricting its coefficients to the reals fails already on the two conjugate charged singlets. The intersection form has determinant $`4`$ per family and $`3^4\cdot4=324`$ on three repeated families. It is nondegenerate over the rationals and fails the integral unimodularity test. This extension adds no particle slot or adjustable continuous coefficient.

The distinct complex sheets do not create a second physical circle. If their Abelian phases are $`(\alpha,\mu,\nu)`$, the independent linear anomaly equations are
``` math
\begin{equation}
\alpha+3\mu=0,\qquad \alpha-\nu=0.
\end{equation}
```
Their primitive integer null vector is $`(3,-1,3)`$, which yields
``` math
\begin{equation}
6Y=(1,-4,2,-3,6,0)
\end{equation}
```
on $`(Q,u^c,d^c,L,e^c,N^c)`$. The cubic anomaly vanishes on the same line; an independent neutral phase is anomalous. This is the finite-geometric realization of one shared anomaly-free hypercharge circle.

## The one-Higgs projection

The complete one-form calculation executes all $`26^2=676`$ real-algebra basis pairs in
``` math
\begin{equation}
\Omega^1_{D_F}(\mathcal{A}_F')=\operatorname{span}_{\mathbb C}\{\rho(a)[D_F,\rho(b)]\},
\qquad A_{\mathrm{real}}=A+J_FAJ_F^{-1}.
\end{equation}
```
Here $`A`$ is Hermitian. The complex span admits both $`F+F^*`$ and $`i(F-F^*)`$ for $`F=\rho(a)[D_F,\rho(b)]`$. The companion paper on noncommutative geometry derives the two counts in its section on finite one-forms. The real generators alone give eight real scalar directions. The enlarged calculation gives twelve, arranged in three doublets. The selected q79/proto-spinor alignment rule is
``` math
\begin{equation}
H_{\mathrm{up}}=H_{\nu}=H,\qquad
H_{\mathrm{down}}=H_e=-\varepsilon\overline H.
\end{equation}
```
When executed on the actual one-form space, its image has real rank four and removes eight real scalar directions in the enlarged space. The stored inclusion residual is $`6.15\times10^{-15}`$. With the right-to-left Yukawa convention the up column $`H`$ has hypercharge $`-1/2`$. Its conjugate $`TH`$ is the usual hypercharge $`+1/2`$ doublet.

To see which preparations this rule admits, write the three total link columns as $`(U,D,N)`$, with $`D`$ shared by down quarks and charged leptons, and set $`Th=-\varepsilon\bar h`$. The common weak rotations of the seed $`(e_1,e_2,e_1)`$ span the aligned space $`(h,Th,h)`$ over the reals. Now multiply all three columns by the same complex number $`z`$. For $`h\ne0`$ the rescaled triple is aligned precisely when
``` math
zTh=T(zh)=\bar zTh,\qquad\text{equivalently}\qquad
 \operatorname{Im} z=0 .
```
A common complex rescaling of the columns differs from hypercharge, which acts with the conjugate phase on the middle column. At a real crossing with $`\operatorname{Im}\dot z\ne0`$ the derivative of $`D-TU`$ is $`2i\,\operatorname{Im}(\dot z)Th`$. Such a path leaves even the real eight-dimensional space. This is a test of possible link motion, without assuming that the physical action generates the path.

An invariant preparation also has a limited implication. In the moving-profile example of the companion proto-spinor paper (the subsection on the common space of dimension 864), zero angle stays at zero. Allowing other angles gives different initial speeds at the same aligned reading. A closed evolution on projected fields would require every preparation of a given field to give the same projected velocity. The rank count alone supplies neither that property nor a choice of vacuum or mass scale.

The finite gauge traces are
``` math
\begin{equation}
k_Y:k_2:k_3=10:6:6,
\end{equation}
```
which become $`6:6:6`$ after the conventional $`5/3`$ hypercharge normalization. This supplies a finite normalization relation. It does not determine the observed gauge couplings without a four-dimensional Dirac geometry, cutoff moments, canonical field normalization, a matching scale, and renormalization-group transport. Those distinctions are standard in the spectral action framework .

## Selected density, relative shape and the remaining amplitude

The later Route-A source supplies response operators $`I+Z`$ and $`I+X`$. Their Gram map $`G(M)=MM^\dagger`$ gives positive, basis-covariant densities
``` math
\begin{equation}
\begin{aligned}
\Phi_u=\Phi_e&=G(I+Z),&\Phi_d=\Phi_N&=G(I+X),\\
\Phi_Q=\Phi_L&=G(I+Z)+G(I+X).
\end{aligned}
\end{equation}
```
Both right-hand densities have spectrum $`(1,1,4)`$ and trace six; the left trace is twelve. Together with the admitted heat-shadow and finite-action rules, this yields the relative gauge-action shape
``` math
\begin{equation}
\widehat K=K/K_2=(1.9568437044693519,\ 1,\ 0.3098373950028702).
\end{equation}
```
This is a source-owned result at the declared corpus-action tier. It is not a derivation of the proper-time/action premise from primitive MTT. Nor should these density-weighted coefficients be confused with the unweighted traces $`10:6:6`$ above.

#### What two ratios say about the repair time.

Keep the selected Gram traces and sector costs fixed. Denote the lepton doublet cost by $`L`$, the additional color cost by $`C`$, and their sum by $`E_c`$. The positive representative assigns $`(E_c,E_c,E_c,L,0,L)`$ to $`(Q,u,d,L_{\rm doublet},e,N)`$. For the selected branch, the tower and chord calculation gives
``` math
\begin{aligned}
 G&=\tfrac1{16}\operatorname{Tr}(L_{64}^{-1})=\tfrac{52885889}{2104433760},
 &T&=\tfrac14\log\!\left(4\sin^2(79\pi/448)\right),\\
 d_q&=\tfrac67 TG, & C&=\tfrac{14}3+d_q,\qquad
 L=3+T+\tfrac34d_q .
 \end{aligned}
```
Here $`L_{64}`$ is the composition tower operator, not the lepton cost. Its sixteen eigenvalues are the sums of $`4^j-1`$ over the parts $`j`$ of each ordered composition of five. Splitting any part of size at least two lowers the sum, so its minimum is $`15`$. The selected ground attenuation $`1/448`$ therefore gives $`\tau=\log(448)/15`$ for a single heat time and $`\tau E_c=3.130964890031462`$ .

To test uniqueness, allow a common probability measure $`\mu`$ on nonnegative times. Put $`f(s)=\int e^{-st}\,d\mu(t)`$, $`x=f(E_c)`$ and $`y=f(L)`$. The sector traces are $`(12x,6x,6x,12y,6,6y)`$. Contracting with the representation indices, before any common rescaling, yields
``` math
K_1=(108x+54y+54)/5,\qquad K_2=54x+18y,\qquad K_3=54x.
```
Thus two combinations recover the two moments:
``` math
A=1+\frac{5K_1-3K_2}{K_3}=\frac1x,\qquad
 R=3\left(\frac{K_2}{K_3}-1\right)=\frac yx.
```
The first combination also cancels a multiple of $`h`$. The joint test uses the displayed contraction without such an additional term.

Set $`p=C/E_c`$. Since $`0<p<1`$, strict concavity gives $`y=\mathbb E[(e^{-E_ct})^{1-p}]\le x^{1-p}`$. Hence
``` math
J:=\log R-p\log A\le0 .
```
Equality holds exactly when $`\mu`$ is concentrated at one time. Then $`\log A/E_c=\log R/C=\tau`$ under the stated ground condition. For the archived central profile $`J\simeq1.52\times10^{-6}`$, slightly positive. Its propagated standard error at fixed costs is about $`0.00606`$ . The comparison does not resolve the difference between one time and a narrow distribution.

There is also a test independent of the measured ratios. Suppose adding the same $`s>0`$ to all costs leaves $`A`$ unchanged. Renormalizing by the new singlet weight gives $`f(E_c+s)=f(E_c)f(s)`$. For independent draws $`t,t'`$ this means
``` math
\mathbb E\big[(e^{-E_ct}-e^{-E_ct'})(e^{-st}-e^{-st'})\big]=0.
```
The integrand is positive whenever $`t\ne t'`$, so the measure must be concentrated at one time. The converse follows by factoring out $`e^{-s\tau}`$. This would select a single time if the physical action independently required shift invariance. Inferring invariance from a single exponential and then using it to select that exponential would be circular.

#### Absolute normalization.

Neither ratio detects the total mass removed in normalizing $`\mu`$. In the normalized convention the coupling map is
``` math
\begin{equation}
g_i^{-2}=c\widehat K_i,\qquad c=6f_0,
\qquad g_1=\sqrt{5/3}\,g_Y.
\end{equation}
```
Here $`f_0`$ denotes the common spectral-action amplitude in that convention. Supplying only $`g_2=0.6475986707537685`$ fixes $`c=2.3844493555491852`$ and gives
``` math
\begin{equation}
g_1=0.46294338085858994,\qquad g_3=1.1634267159672989.
\end{equation}
```
At the frozen SMDR scheme and scale, the correlated two-coordinate statistic is $`\chi^2=5.725295700053512\times10^{-6}`$. This is a close compatibility check, not held-out evidence: the comparison profile was known while the shape construction was developed. A frozen no-retuning ratio test is available for future independent data.

The unresolved amplitude is exactly one dimensional within this map. Replacing $`c`$ by $`a c`$, $`a>0`$, sends every $`g_i`$ to $`a^{-1/2}g_i`$ and leaves all ratios unchanged. Normalizing a Born probability or a filter measure does not select this action amplitude. In particular, $`P_{\rm EW}=0.0685013467625`$ is a different typed quantity and cannot replace $`c`$ in the kinetic term. A zero-anchor extension must supply a common-convention modal action, twistor-action amplitude, or spectral-action measure that fixes $`c`$ independently. The three normalization packets establish these imports and the scope of the scale obstruction .

# Where the Numerical Values Enter

The renormalized SM action can be written schematically as
``` math
\begin{equation}
S_{\mathrm{SM}}[\mathbf p(\mu);\mathfrak s]
=\int \!d^4x\,\bigl(\mathcal{L}_{\mathrm{gauge}}+\mathcal{L}_{\mathrm{fermion}}
+\mathcal{L}_{\mathrm{Higgs}}+\mathcal{L}_{\mathrm{Yukawa}}+\mathcal{L}_{\theta}\bigr),
\end{equation}
```
where $`\mathbf p(\mu)`$ is the renormalized parameter vector and $`\mathfrak s`$ records the scheme, scale, loop order, and matching conventions. Structural reconstruction fixes which terms and representations are allowed. Numerical equivalence additionally needs $`\mathbf p(\mu)`$ and $`\mathfrak s`$.

## Charged flavor and the finite Dirac operator

The released profile packet supplies $`Y_u,Y_d,Y_e`$ and $`\lambda_H`$ at a common declared scale. Inserted into $`D_F`$, these matrices pass self-adjointness, grading, reality, order-zero, and order-one checks. The profile traces are
``` math
\begin{equation}
a=\operatorname{Tr}(Y^\dagger Y)=3.15667873398489,
\qquad
b=\operatorname{Tr}[(Y^\dagger Y)^2]=3.31696406124945,
\end{equation}
```
with color multiplicities included. The displays are rounded. The moments computed from the decimal singular values lie within $`2\times
10^{-14}`$ of these entries.

For the Dirac-only operator the rank can be checked without a singular value tolerance. Each off-diagonal Hermitian pair doubles the rank of its link. The real conjugate copy doubles it again. With three colors,
``` math
\operatorname{rank}D_F=4\{3(r_u+r_d)+r_\nu+r_e\}
   =4\{3(3+3)+2+3\}=92 .
```
Here the neutral singular values contain two strictly positive entries and one zero. The four zero modes count the repeated chiral and conjugate slots. The archived `matrix_rank` value 94 in `physical_df_96` cannot be the exact rank of this operator, which is divisible by four for every choice of the links. We retain the source file for comparison and use the exact count here.

The CKM packet contains three selected profile rows and a declared uncertainty comparison. Its largest displacement from the comparison profile is $`2.36\times10^{-4}`$ standard deviations after rounding. This uses three diagonal errors. It gives no joint CKM likelihood. The obsolete requirement of exact equality to a moving experimental central estimator has been retired. This is a numerically certified profile result; it does not turn all flavor values into upstream algebraic constants.

## Neutral profile

The original neutral execution used two measured mass-squared splittings and a declared zero lightest mass. The later U5 import reparameterizes those two coordinates as one central holonomy $`\phi`$ and one atmospheric mass-squared scale. It is a structural refinement, not a reduction from two empirical inputs to one .

For $`\zeta_3=e^{2\pi i/3}`$, the retained holonomy is
``` math
\begin{equation}
H_\nu(\phi)=e^{i\phi}\operatorname{diag}(1,\zeta_3,\zeta_3^2).
\end{equation}
```
If the neutral action preserves this holonomy, a Majorana entry can survive $`H_\nu^T M_MH_\nu=M_M`$ only when the corresponding eigenvalue product is one. Thus all Majorana entries vanish away from the self-conjugate values $`\phi=0,\pi/3`$ modulo the shape period. The accepted profile $`\phi=0.02619638630300379`$ avoids those values and lies in the normal-ordering chamber $`0<|\phi|<\pi/6`$ of the selected neutral spectrum. Its conjugate $`-\phi`$ has the same sorted masses, with the low-family labels exchanged.

The completed finite representation has a separate, stronger restriction on direct particle–conjugate links. Its first-order identity excludes them already, as proved in the companion noncommutative geometry paper. The holonomy argument supplies a distinct test on the neutral family space. Normal ordering uses the chosen shape chamber. They are no longer additional arbitrary ontology choices inside that profile. The nil minimal-trace boundary $`m_{\rm lightest}=0`$, the holonomy value, the absolute scale and the right-handed basis convention remain declared inputs or source conditions. The resulting thirty-six mass, Yukawa and matrix rows are closed at the one-holonomy/one-scale tier. Selecting those inputs from the physical source remains open.

## Electroweak normalization and Higgs row

The adopted baseline counts one shared physical primitive, denoted $`P_{\mathrm{EW}}`$. Given that primitive, the strict electroweak source row and the direct $`K_{\mathrm{threshold}}.\Omega_H.\lambda`$ row are exact in the released ledger. No separate Higgs-specific continuous parameter is added by that construction. Deriving $`P_{\mathrm{EW}}`$ itself from selected source geometry is the stronger zero-primitive problem.

## Multi-loop precision transport

The precision workspace transports fifteen declared source coordinates through SMDR v1.3 to an eight-coordinate output with a positive-definite $`8\times8`$ covariance. SMDR is an established multi-loop implementation of the $`\overline{\mathrm{MS}}`$ SM, including running and threshold matching . In MTT the result proves that the selected profile can be carried consistently through a modern common scheme. It is not an independent prediction when the same measured source coordinates are used to construct the input point. The current accepted workspace uses a declared diagonal source covariance; a complete official joint input likelihood is a stricter upgrade.

For an independent check let $`Z=10^{29}\Sigma`$ for the eight-output covariance $`\Sigma`$ in the precision workspace, with decimal entries interpreted as rationals. Starting with $`Z`$ and $`p=1`$, take each pivot $`u`$ in turn, retain its row in $`U`$, and replace the remaining submatrix entries by $`(u Z_{ij}-Z_{ik}Z_{kj})/p`$ before setting $`p=u`$. With $`r`$ the least common multiple of the eight products $`pu`$ prior to replacement, the integer certificate is
``` math
U^T\operatorname{diag}\bigl(r/(pu)\bigr)U=r Z_{\rm initial}.
```
All eight diagonals of $`U`$ are nonzero and the eight weights positive. The identity holds entry by entry in integer arithmetic. Dividing by $`r\,10^{29}`$ proves positivity over the reals on all nonzero test vectors. This checks the recorded output matrix independently of the choice of input covariance.

# Can one heat trace also fix the weak scale?

The reconstruction just given and the following test answer different questions. A common measured electroweak primitive can be used consistently in several rows. That does not make it the normalization of the positive functional used for the gauge term. Here we try that extra identification and derive a test in which its unknown amplitude cancels. The family directions and the F branch of Full Q79 are held fixed. The calculation does not use a fitted threshold.

## The direct test on 96 states

Take the constant heat coefficient on a flat Euclidean comparison patch. Use a parallel, positive, field-independent family insertion in the bosonic trace. It commutes with the gauge action, not necessarily with the odd link. Include colour, weak and conjugate copies. In the order $`Q_L,u_R,d_R,L_L,e_R,N_R`$ take weights
``` math
(xQ,xR,xS,yQ,R,yS),\quad R=I+3E_{00},\quad
 S=I+\mathbf1\mathbf1^*,\quad Q=R+S,\quad x,y>0,
```
where $`\mathbf1=(1,1,1)^t`$. This is a particular realization of the gauge shape, not an inference about all weights from three gauge readings. Write $`A,B`$ for the weighted traces of $`P^2,P^4`$ divided by $`x`$, with $`P`$ the odd fermion link in a unit doublet direction. Use a canonical doublet with potential $`\lambda(H^\dagger H)^2`$, top singular value $`y_t`$, not $`y_t/\sqrt{2}`$, and a colour generator with fundamental norm squared $`1/2`$.

Let $`c>0`$ include $`x`$ and the common heat prefactor. The spin traces of the squared derivative and potential give $`2cA`$ and $`2cB`$. For colour the weighted multiplicity is $`2(2\operatorname{tr}Q+\operatorname{tr}R+\operatorname{tr}S)/2=36`$. The spin factor per unordered curvature plane is $`2-2/3=4/3`$. Hence matching a single canonically normalized field, at one scale, gives
``` math
48c=\frac{1}{2g_3^2},\qquad 2cA=1,\qquad
 2cB=\lambda,\qquad A=48g_3^2,\quad B=48g_3^2\lambda .
```
The family weight of the top singular pair is at least $`2\cdot3(2+1)=18`$. Indeed $`Q\ge 2I`$ and $`R\ge I`$. Take diagonal expectations of the positive insertion in a singular basis; this argument also works at a degeneracy. With $`t=y_t^2`$ and total weight $`W_0`$ divided by $`x`$, positivity for every real $`s`$ gives
``` math
B-2sA+s^2W_0\ge18(t-s)^2,\qquad
 \boxed{\lambda g_3^2\ge 3y_t^4/8}\quad(s=0).
```
Thus the direct identification fails throughout $`0<g_3\le1.20,\ y_t\ge.90,\ \lambda\le.14`$: the product is at most $`0.2016`$, whereas its required minimum is $`0.2460375`$.

For scale, compare two distinct input sets. The SMDR 1.3 replay in the convention of at $`172.5590883453979`$ GeV has
``` math
(y_t,g_3,\lambda)=(0.9318566041,1.163427409,0.126289214).
```
It requires at least $`0.208905097`$ from colour alone. The older $`173.34`$ GeV example with $`(0.93690,1.1666,0.12604)`$ gives $`0.212305028`$. The two rows are separate diagnostics. Neither transports the archived $`M_Z`$ matrices to a new scale or treats a calibration as a prediction.

## Tracing before reading out a particle

Could the upper sheet multiplicity cure this problem? On the nine-dimensional coefficient space with Hilbert–Schmidt metric use $`T_M(v)=(Mv+vM)/2`$ and
``` math
M_p=I-E_{00}+E_{10}+E_{02},\qquad
 M_s=\operatorname{diag}(0,-\bar\omega,-\omega),\quad
 \omega=e^{2\pi i/3}.
```
Test separable links $`T_i\otimes Y_f`$, with the phase arm $`p`$ for up and charged lepton, the shift arm $`s`$ for down and Dirac neutrino and orthogonal weak columns. Take the identity insertion on the coefficient factor and divide its trace by nine. The upper trace is on 864 dimensions. The fermion vertex is read through kinetic isometries, so $`t\le L u`$, with $`u=\|Y_u\|_{\rm op}^2`$ and $`L=\|T_p\|_{\rm op}^2`$. An unnormalized embedding $`J`$ with induced kinetic metric becomes $`J(J^*J)^{-1/2}`$, not a gain.

For $`G_i=T_iT_i^*`$, let $`\alpha_i=\operatorname{tr}G_i/9`$ and $`\beta_i=\operatorname{tr}G_i^2/9`$. Multiplication gives
``` math
(\alpha_p,\beta_p)=(8/9,23/18),\qquad
 (\alpha_s,\beta_s)=(7/18,19/72).
```
The characteristic polynomial of $`G_p`$ is
``` math
\frac{z}{1024}(16z^3-32z^2+12z-1)
 (64z^5-384z^4+864z^3-892z^2+409z-64).
```
Its largest root lies between $`1.9313090556`$ and $`1.9313090557`$ (by real root isolation). A family singular value squared $`v`$ with weight $`w`$ contributes $`m z,m z^2`$ to $`A,B`$, respectively, where $`m=w\alpha_i^2/\beta_i,\ z=\beta_i v/\alpha_i`$. Write $`a=K_1/K_2,\ b=K_3/K_2`$ and $`d=1/x=1+(5a-3)/b,\ r=y/x=3(1/b-1)`$ for the adopted relative shape. With $`a=1.9568437044693519,\ b=0.3098373950028702`$ this gives
``` math
W_p=108+24r+12d,\quad W_s=108+36r,\quad
 M=\tfrac{128}{207}W_p+\tfrac{98}{171}W_s<540 .
```
Reserve weight 18 for the top channel. Its effective mass is $`256/23`$, its two moments $`16u,23u^2`$. Put $`N=M-256/23`$. The remaining sum of squares obeys
``` math
B-23u^2-2s(A-16u)+s^2N\ge0 \qquad(s\in\mathbb R).
```
At $`s=\lambda/2`$, $`B=\lambda A`$ implies
``` math
\lambda\ge\frac{46t}{L(16+\sqrt{23M})}.
```
With colour fixed, minimizing the residual square instead gives
``` math
\lambda\ge\frac{23u^2+(A-16u)^2/N}{A},\qquad A=48g_3^2 .
```
The right hand side is increasing above $`16A/(23M)`$, below the allowed minimum $`u=t/L`$ here. At the SMDR point the first floor is $`0.16286544`$ (truncated), the second $`0.16952727`$ (rounded). Relaxing separability away from a reducing top channel still leaves the first test with $`M`$ replaced by $`W_p+W_s-18+256/23<900`$; even using 900 gives $`0.12936709`$ there. This last test does not cover mixing that destroys that upper channel.

#### What a kinetic-only repair would cost.

Keep the colour and quartic rows and vary only the heat contribution to the final kinetic coefficient. For $`\delta=1-A_{\rm heat}/A`$ the same residual inequality now gives
``` math
\delta\ \ge\ 1-\frac{16u+\sqrt{N(A\lambda-23u^2)}}{A}.
```
A negative radicand is infeasible. The numerator decreases for $`u\ge t/L`$ on the feasible interval, as is checked by squaring $`16\sqrt{N(A\lambda-23u^2)}<23Nu`$ at its left end. At least $`22.461976`$ percent of the *final* kinetic term is missing in this one-change test. This is neither a universal percentage nor a new parameter. For example a normal block with cross entry $`b_0+q c_0`$, gap $`d_0>0`$, kinetic coefficient $`k>0`$ and squared momentum $`q`$ changes the inverse propagator by
``` math
-\frac{(b_0+q c_0)^2}{d_0+q k}
 =-d_0 h^2+q(kh^2-2c_0h)-\frac{q^2(c_0-kh)^2}{d_0+qk},
 \qquad h=b_0/d_0 .
```
Gradient mixing alone starts at $`q^2`$. For a positive gapped complement, a lift changing the linear term also softens the static term. Requiring no static change without compensation rules it out. A gapless sector or an independently derived threshold needs a new test.

## Can shifting the matching scale evade the test?

Consider a more specific continuation with one active doublet, Dirac singlets, no thresholds and no finite matching correction. The equations below use $`\ell=\log(\mu/\mu_0)`$, not $`\log(\mu^2/\mu_0^2)`$; compare . Here $`g_1^2=5g_Y^2/3`$, $`\mu_0`$ is the SMDR point above, $`a\in[1.95684,1.95685]`$ and $`b>0.309`$ with the adopted shape. The boundary rectangle is an outward enlargement of the replay, not a confidence region:
``` math
\begin{array}{c|ccccc}
       &g_Y&g_2&g_3&y_t&\lambda\\\hline
 \text{lower}&.358348&.647368&1.131&.9168&.1243\\
 \text{upper}&.358841&.647830&1.196&.9469&.1282
 \end{array}
```
Use an upper bound .029 for each remaining singular value. For unlisted light coordinates, including Dirac neutrinos, this is a hypothesis. The gauge residual $`R=g_1^{-2}-ag_2^{-2}`$ satisfies
``` math
|R(0)|<.0098,\qquad
 R(\ell)=R(0)-\frac{41/10+19a/6}{8\pi^2}\ell.
```
The slope magnitude exceeds .13. Any matching scale must therefore satisfy $`|\ell|<.076`$, independently of the amplitude or quartic.

Use the one-loop slopes $`-b_i/(8\pi^2)`$ for the inverse squares of the three couplings, with $`b_i=(41/10,-19/6,-7)`$. On $`|\ell|\le.1`$ this gives
``` math
.45<g_1<.48,\quad .35<g_Y<.37,\quad .64<g_2<.66,\quad 1.12<g_3<1.21 .
```
Let $`H_i`$ be the Yukawa Gram on the common doublet side, $`A_y=\sum_i d_i\operatorname{tr}H_i,\ B_y=\sum_i d_i\operatorname{tr}H_i^2`$, where $`d_i=3`$ for quarks and 1 otherwise. For the partner $`i'`$ the generator on that side is
``` math
16\pi^2 G_i=\tfrac32(H_i-H_{i'})+
 (A_y-c_{i1}g_1^2-\tfrac94 g_2^2-8{\bf1}_{q}g_3^2)I,
```
with $`c_{i1}=(17/20,1/4,9/4,9/20)`$ for up, down, charged lepton and neutrino. Here $`{\bf1}_q`$ indicates a quark. In the trial box $`y_t<.96`$, others below .03 and $`.11<\lambda<.14`$, the two positive Grams differ by at most $`.96^2`$ in operator norm. Using $`A_y\le3(.96)^2+21(.03)^2`$ and the analogous fourth powers for $`B_y`$ gives $`\|G_i\|<.095`$. Comparison of the fundamental matrix and its inverse bounds the multiplicative singular-value change between $`1-.0095`$ and $`1/(1-.0095)`$. Also
``` math
16\pi^2\lambda'=24\lambda^2+(4A_y-9g_2^2-3g_Y^2)\lambda-2B_y+
 \tfrac38[2g_2^4+(g_2^2+g_Y^2)^2]
```
gives $`|\lambda'|<.06`$. All coordinates thus stay strictly inside the trial box up to any proposed first exit in either direction. In particular $`t>.81`$. The direct colour bound still requires $`\lambda>.168`$, and the separable upper bound requires $`\lambda>.150`$. No scale in this continuation supplies the match.

#### What a more general 96-state weight would require.

Absorb $`2c`$ into the normalized insertion $`\mathcal W`$. Suppose only that it is positive and
``` math
\operatorname{Tr}\mathcal W P^2=1,\quad
 \operatorname{Tr}\mathcal W P^4=\lambda,\quad
 \operatorname{Tr}\mathcal W T_{ia}^*T_{ia}=3/(4g_i^2)
```
for each normalized gauge generator. Write $`\Pi`$ for the right neutral singlets including conjugates. By slotwise Casimirs $`I-\Pi\le(5/3)C_1+(4/3)C_2+(3/4)C_3`$ where $`C_i=\sum_aT_{ia}^*T_{ia}`$. Consequently $`C=\operatorname{Tr}\mathcal W(I-\Pi)\le
5/(4g_1^2)+3/g_2^2+9/(2g_3^2)<18`$. The common doublet has $`[\Pi,P^2]=0`$; off the top singular pair the squared values are at most $`d_\ell=.0009`$. On $`I-\Pi`$, $`P^4\ge t(P^2-d_\ell I)`$. On the neutral arm, $`0\le P\Pi P\le d_\ell(I-\Pi)`$. Thus
``` math
\begin{split}
 K_N&=\operatorname{Tr}\mathcal W\Pi P^2
       \ge 1-\lambda/t-d_\ell C>.81096,\\
 K_L&=\operatorname{Tr}\mathcal W P\Pi P<.0162 .
 \end{split}
```
In particular a weight balanced across that link fails. These numbers are contributions to a bosonic trace, not population probabilities. The fitted gauge ratios neither imply the forbidden balance nor predict an imbalance. The electroweak primitive remains an input. A positive test of a different physical proposal now requires its kinetic metric, its fermion vertex and its quartic in the same scheme, not just a correction to one of them.

# Can the quark angles be calculated without supplying the angles?

There are two ways to get a very small residual for a mixing angle. One is to read a number from the matrices used to construct the comparison. The other is to remove the angle from the input list and solve for it. We do the latter within a specified family convention. This tests self-consistency. Since the choices were made with the comparison profile available, it is not a blind prediction.

## Which particle properties are fixed?

The calculation above has three different levels of input. Given the incidence, the completed neutral action and the weak and colour forms, the independent phase constraints $`\alpha+3\mu=0,\ \alpha-\nu=0`$ leave a primitive direction $`(3,-1,3)`$, with sign fixed by the quark convention. The six rows $`Q,u^c,d^c,L,e^c,N^c`$ have $`6Y=(1,-4,2,-3,6,0)`$. For example, the multiplicity-weighted cubic sum is $`6-192+24-54+216=0`$. These charges and the faithful quotient do not depend on the nine charged magnitudes. Three copies give twelve weak doublets, 48 left-handed Weyl components and 96 slots with conjugates. The smooth index calculation with the stipulated third Chern number six is a consistency check on three copies, not a second selection of that integer .

The rank test uses more input: $`4[3(3+3)+3+2]=92`$ uses the two charged quark ranks, the charged lepton rank and the rank-two neutral choice. Varying a positive charged singular value slightly does not change any of these counts. It does change the corresponding propagator. Finally, the four real components of the aligned scalar are the image of the specified map, not all the fluctuations. Counting them does not impose that map in the action. These distinctions matter even if a future experiment can recover the individual particle coefficients.

## The diagonal correction evaluated at its own solution

Use positive ordered singular values in $`Y_u=\operatorname{diag}(u,c,t)`$ and $`Y_d=V\operatorname{diag}(d,s,b)`$. Let $`x,y,z`$ denote the sines of the 12, 13 and 23 mixing angles, $`c_v=\sqrt{1-v^2}`$, and $`\delta`$ the phase in the standard convention . We keep precisely the three selected correction rules of , entry `ckm_prediction_profile`. Put $`\theta=2\pi\,79/448`$ and $`k_{ij}=1+W_{ij}/448`$, where
``` math
W_{12}=\frac{4+5\sin\theta}{6},\qquad
 W_{13}=\frac{5\cdot79+21}{18},\qquad
 W_{23}=\frac{\sqrt3+3\cdot79|\cos\theta|/2}{8}.
```
The first diagonal ratio contains $`V`$ itself: $`|(Y_d)_{11}/(Y_d)_{22}|=(d/s)|V_{ud}/V_{cs}|`$. With $`V_{ud}=c_xc_y`$ and $`V_{cs}=c_xc_z-xyz e^{i\delta}`$ one must solve
``` math
\begin{align*}
 y&=k_{13}\sqrt{u/t}, & z&=k_{23}\sqrt{u/c}, & X&=k_{12}\sqrt{d/s},\\
 x&=F(x), & F(x)&=X\sqrt{\frac{c_y}{|c_z-yz(x/c_x)e^{i\delta}|}} .
\end{align*}
```
Replacing $`x`$ on the right by a measured sine would not answer the question. Nor is the bare ratio $`X=0.224910649410\ldots`$ the stated rule.

For the input ranges tested below, $`X<0.228,\ y<0.004,\ z<0.043,\ |\sin\delta|>0.85`$, all three magnitudes positive. Distance from $`c_z`$ to the line of phase $`\delta`$ bounds the denominator below by $`c_z|\sin\delta|`$. Thus every solution lies in $`(0,1/4)`$; at $`x=1`$ the original numerator vanishes. On the quarter interval the denominator exceeds $`0.998`$. Differentiating the modulus gives
``` math
|F'(x)|\leq \frac{F(x)yz}{2(0.998)(1-x^2)^{3/2}}
 < \frac1{40000}.
```
The contraction gives a unique solution. Twelve successive interval images of the whole quarter interval enclose it. The table gives rounded sines, not experimental accuracies.

<div class="center">

| Reading                  |             12 |             13 |             23 |
|:-------------------------|---------------:|---------------:|---------------:|
| Frozen comparison        | 0.225010000000 | 0.003731962315 | 0.041819967083 |
| Direct diagonal          | 0.225009980990 | 0.003731986900 | 0.041819976102 |
| Solved, retained phase   | 0.225009981033 | 0.003731986900 | 0.041819976102 |
| Solved, phase $`\theta`$ | 0.225010122666 | 0.003731986900 | 0.041819976102 |

</div>

For either solved row the largest displacement in units of the three separate archived errors is below $`0.000236`$. To see the input dependence, use independent relative radii $`10^{-5}`$ about
``` math
\begin{align*}
(u,c,t)&=(1.2915\,10^{-5},0.00761148,1.02543),\\
(d,s,b)&=(2.80876\,10^{-5},0.000558764,0.0251523)
\end{align*}
```
and allow every phase from $`60^\circ`$ to $`70^\circ`$. All three displacements remain below $`0.01`$ in the same units. By contrast, increasing $`d`$ and decreasing $`s`$ by one percent each at phase $`\theta`$ takes the first above $`3.32`$. These are sensitivity tests, not propagated errors on measured quark masses. The code in supplies the numerical inputs, interval calculation and three separate denominators.

The convention is essential. Swapping the first two right columns of $`Y_d`$ preserves $`Y_dY_d^*`$ but replaces the modulus ratio by $`(s/d)|V_{us}/V_{cd}|`$. The resulting raw first sine is about $`4.48`$, outside its allowed range. One must first choose the stated representative, or formulate a rule directly on invariants. This test does not change the stored matrices.

## The phase is a separate test

The three angles alone do not measure the complex orientation. The bare angle $`\theta`$ is $`63.482142857^\circ`$. The leading comparison uses the argument of $`R=\bar\rho+i\bar\eta`$ and gives $`65.695886486^\circ`$. With the same $`\lambda=0.22501,\ A=0.826`$ and $`w=A\lambda^2`$, the exact conversion  is
``` math
s_{13}e^{i\delta}
 =w\lambda\sqrt{\frac{1-w^2}{1-\lambda^2}}\,
                       \frac{R}{1-w^2R}.
```
It yields $`65.731198579^\circ`$ at $`R=0.1591+0.3523i`$. On the archived rectangle the leading angle is at least $`\arctan(0.3452/0.1685)=63.98194046\ldots^\circ`$; the exact conversion can only increase it there. The bare angle is outside that rectangle in both conventions. A rectangle is not a joint confidence region. Neither a joint likelihood nor a new experimental exclusion is inferred.

## Why invertibility does not explain the masses

One can test a stronger interpretation without fitting another coefficient. Consider the aligned constant scalar with fixed radius and no other family force. Rotate one link on the left, $`Y_f\mapsto UY_f`$. Orthogonality of the two weak directions separates the two left squares; the right square stays fixed. Up to constants the varying part of a heat trace is $`\operatorname{tr}[W_L U g(Y_fY_f^*)U^*]`$, where $`g`$ includes the coefficient trace. For $`W_L=I`$ the orientation is invisible. For the tested left weight proportional to $`2I+3E_{00}+\mathbf{1}\mathbf{1}^*`$, with $`\mathbf{1}`$ the all-ones column, stationarity under all such variations requires $`[g(Y_fY_f^*),W_L]=0`$. A strictly decreasing heat function separates distinct eigenvalues, so this would also require $`[Y_fY_f^*,W_L]=0`$. Already the diagonal up square fails: its first two distinct entries meet a nonzero off-diagonal of the weight. This excludes choosing the whole profile by that variation alone. It is not a claim that the original action varies the matrices freely.

The converse question is operational. Under the ordered finite experiment of , an entire collection of terminal probabilities can distinguish family coefficients up to the stated frame and calibration freedoms. That identifies parameters of an enacted interaction. It does not choose their numerical values before the experiment. In particular the forward comparison here removes three angular arguments from a calculation, not nine charged magnitudes or the independent phase from the input ledger.

There is a separate constraint on interpretations of the insertion. The near equality of the two inferred heat times earlier in this paper is a comparison of bosonic gauge ratios. Requiring the same insertion to be a conserved particle density adds an odd commutator equation. The charged-link test of fails for that identification, and bounds the effect of a common distribution of times. Neither requires a change to the gauge comparison itself. For the weighted family variation in all four sectors see .

# The Reconstruction Theorem

<div class="definition">

**Definition 3** (Selected SM reconstruction record). A selected reconstruction record is
``` math
\begin{equation}
\mathfrak R_{\mathrm{SM}}=
(\mathcal{H}_Q,L_X,L_Z;G_{\mathrm{SM}},\mathcal{H}_{\mathrm{ch}};
\mathcal{A}_F',\mathcal{H}_F,D_F,J_F,\Gamma_F;P_H;
\mathbf p,\mathfrak s,\mathcal{O}_{\mathrm{ren}}),
\end{equation}
```
where the semicolon-separated blocks are, respectively, the discrete finite carrier, gauge and chiral data, finite real-even geometry, one-Higgs projector, and renormalized profile plus observable functor.

</div>

<div class="definition">

**Definition 4** (Embedded renormalized-SM equivalence). An MTT branch has embedded renormalized-SM equivalence when there is a typed identification from its selected coherent sector to a standard SM presentation that intertwines the gauge action and finite fermion operator, sends the selected action to $`S_{\mathrm{SM}}[\mathbf p(\mu);\mathfrak s]`$, and gives the same declared perturbative observable functor $`\mathcal{O}_{\mathrm{ren}}`$ with the same input provenance and uncertainties.

</div>

<div class="theorem">

**Theorem 5** (Current released reconstruction). *Fix the six chiral rows, the distinct neutral sheet with complex orientation coefficients and the stated alignment. Admit the recorded profile with its one shared electroweak primitive and measured inputs.*

1.  *The class-resolved Weyl algebra has dimension 27. The native gauge action has kernel $`\mathbb{Z}_6`$ and passes the displayed anomaly tests. The selected scalar space has real dimension four.*

2.  *The Dirac-only profile has dimension 96 and rank 92. The archived CKM scores are below $`0.000236`$ in absolute value and the printed eight-output covariance is positive definite. The declared audit accepts twelve distinct obligations out of twelve.*

3.  *For embedded equivalence, supply a typed field identification intertwining gauge and Dirac actions at the same parameters, provenance, uncertainties and scheme. Suppose it maps each of the five action terms, including counterterms, and the declared insertions to their SM counterparts. Use the same ordered perturbative prescription on both sides, with normalized free contractions agreeing on a spanning set. Then the total actions agree under this identification and all normalized perturbative readings agree coefficient by coefficient. The conclusion passes through common processing of these readings.*

</div>

<div class="proof">

*Proof.* The first part combines the product and trace identities above with the six-row charge calculation and the rank-four alignment of the enlarged one-form space. The second uses the rank formula and the integer factorization. The largest of the three diagonal CKM scores is $`0.00023564680386214127`$. Counting the distinct identifiers and their decision flags in `final_12_of_12_audit` gives the reported tally.

For the third part let $`T`$ be the unital field algebra identification, allowing an ordered product. Extend $`T`$ coefficientwise to formal series in $`x`$. It sends the sum of the five transported terms to the corresponding sum. With the free part included in the normalized contraction $`w`$, write the perturbation as $`xs(x)`$. For an ordered product of insertions $`o(x)`$ define
``` math
[x^n]B_w(s,o)=
   \sum_{j=0}^n\frac{w\bigl([x^n]\{o(-xs)^j\}\bigr)}{j!},
 \qquad
 C_w(s,o)=B_w(s,o)B_w(s,1)^{-1}.
```
The denominator has constant term one, so multiplication by it determines the answer uniquely. Linearity gives $`vT=w`$ on the whole algebra from the spanning test. Since $`T`$ preserves order, products and coefficient extraction, each term of $`B_v(Ts,To)`$ is the corresponding term of $`B_w(s,o)`$. Apply this also at $`o=1`$ and divide. The argument works at every common input and for every finite list of insertions. Identical processing therefore gives identical readings at the chosen order. ◻

</div>

The contraction hypothesis is testable. For constant insertions the zeroth coefficient of $`C_w`$ is $`w(o)`$. Thus equality for all such insertions already requires equality of free contractions. For example the two coordinate readings on $`\mathbb{C}\oplus\mathbb{C}`$ are normalized and agree on every diagonal input. They disagree on $`(1,0)`$ even at order zero. A list of accepted checks alone cannot supply the entire dictionary. The release admits the common quantization and recovery rules as parity inputs. This leaves their geometric derivation, a unique physical profile and nonperturbative existence open.

# Why the Structural Data Do Not Yet Select All Values

<div class="theorem">

**Theorem 6** (Family-intertwiner nonselection). *The family-diagonal gauge representation $`\rho_{\mathrm{ch}}=I_3\otimes\rho_{16}`$ does not uniquely determine the charged Yukawa matrices or their singular values and mixings.*

</div>

<div class="proof">

*Proof.* The gauge action is trivial on the family factor. Consequently, every family transformation $`U\in\mathrm{U}(3)`$ commutes with it. Gauge-invariant Yukawa maps between the allowed left and right representation slots may therefore carry arbitrary family matrices $`Y_u,Y_d,Y_e\in M_3(\mathbb{C})`$, subject only to the chosen reality and Higgs-conjugation conventions. Changing their singular values changes masses while preserving the gauge representation and anomaly equations. Changing their relative left singular vectors changes CKM mixing while preserving the same structural data. Hence a further selected source functional is necessary. ◻

</div>

The theorem pinpoints the remaining task. More algebraic execution of the same representation cannot, by itself, determine the missing numbers. One needs a map from selected geometry and action data to the family coefficients, together with an exactness or uncertainty certificate and a held-out comparison.

## Parameter ledger

<div class="center">

<div class="tabularx">

0.96@L0.23L0.18Y@ Layer & Current status & Parameter meaning
Finite carrier, gauge group, anomalies, algebra completion, Higgs projector & Structural exact & Zero continuous fit parameters are introduced by these finite executions.
Shared $`P_{\mathrm{EW}}`$ & One admitted physical primitive & Counted once across electroweak and direct Higgs/threshold rows; its zero-primitive source remains open.
Charged Yukawa and Higgs values & Profile replay & Measured/common-scale coordinates are accepted downstream; their exact matrix evaluation is not source prediction.
CKM & Certified prediction profile & Three selected rows with uncertainty comparison; a complete no-knob flavor source theorem is stronger.
Neutrino sector & One-holonomy/one-scale profile & Dirac character and normal ordering follow within the retained profile; its holonomy, scale and nil boundary remain source conditions.
Precision outputs & Multi-loop profile transport & Fifteen declared source coordinates are transported to eight outputs; source correlations and held-out prediction are separate tests.
Strong CP and branch choice & Conditional imports & The two-point conditional measure is fixed; global uniqueness and the selected nonperturbative axion-quality payload remain open.

</div>

</div>

The rows overlap and must not be arithmetically summed as independent knobs. The later deduplicated ledger does give an effective count at the adopted standard :
``` math
\begin{equation}
\underbrace{1}_{\text{gauge anchor}}+
\underbrace{9}_{\text{charged magnitudes}}+
\underbrace{1}_{\text{CKM phase}}+
\underbrace{1}_{\text{EW scale}}+
\underbrace{1}_{P_{\rm EW}}=13.
\end{equation}
```
QCD theta is excluded from this count. Relative to the previous eighteen-coordinate non-neutrino profile, the common gauge shape replaces two relative coupling coordinates and the three accepted CKM-angle prediction profiles replace three more. The CKM phase is *not* removed: the q79 phase comparison has a $`2.213743629348511`$ degree residual and remains a contact/postcheck, separate from the much closer three-angle comparison above.

The minimal neutral extension adds three mixing angles, one Dirac CP phase, one holonomy shape and one mass scale, giving nineteen coordinates in total. This is an effective model-coordinate reduction at a specified profile standard, not five independently confirmed predictions and not a no-input parameter count. The SMDR fifteen-source vector is a transport input chart, not another fifteen independent fundamental parameters to add to this ledger. “One shared primitive” refers to the upstream electroweak/Higgs object, not to the total freedom of observed particle physics.

## The conditional branch measure

The U9 import considers the selected two-point antiunitary orbit $`\{q79/F/m1,q369/F^*/m2\}`$. Antiunitary invariance and normalization force equal weights $`1/2`$. Conditioning on the independently specified retarded singleton then gives probability one for q79; the advanced condition gives its conjugate . This introduces no new continuous parameter. The shared compact phase circle is not identified with Lorentzian time by that conditioning.

This small probability space must not be substituted for the space of every admissible MTT carrier. The full carrier domain, quotient, measurable structure, selected measure or coercive action, and existence/support result remain to be constructed. U5 and U9 are therefore closed at their adopted profile/conditional-orbit tiers while remaining open as strict source/global statements. The later adopted upgrade tally is four closed, four partial and one dependency-blocked; the stricter tally remains two, six and one.

## Strong CP: the current and the quality question

The $`E_6`$ branching $`27=16_1\oplus10_{-2}\oplus1_4`$ gives a useful negative check. With $`\mathcal A_3=\sum 2T(R)Q_\psi`$ including multiplicities, three light matter families contribute $`+12`$, while the colored partners contribute $`-12`$. The complete representation has zero anomaly. Discarding the partners does not by itself select a surviving anomalous Peccei–Quinn current; threshold anomaly matching must be accounted for .

The independent candidate is the model-independent Green–Schwarz axion, the periodic scalar dual of the spacetime two-form. In the source normalization it is $`\theta_{\rm MI}=2\pi\int_{X_6}B_6`$, with period $`2\pi`$, and $`a_{\rm MI}=f_{\rm MI}\theta_{\rm MI}`$. It is not the flat order-three internal gerbe. The conditional reduction gives the primitive color term $`-\theta_{\rm MI}k_3c_2(F_c)`$ with $`k_3=1`$, and hence domain-wall number one for this primitive single-axion coupling. Its kinetic normalization still depends on the ten-dimensional action, volume and coupling. Neither the anomaly index nor the reduction formula selects a physical axion scale by itself.

There is now a nonlinear sufficient quality test, not just an appeal to a small extra potential. Write
``` math
\begin{equation}
V(\theta)=\chi_{\rm QCD}[1-\cos(\theta+\bar\theta)]
-\sum_j\Lambda_j^4\cos(n_j\theta+\delta_j).
\end{equation}
```
Set $`M_0=\sum_j\Lambda_j^4`$ and $`M_k=\sum_j|n_j|^k\Lambda_j^4`$ for $`k=1,2`$. Assume the periodic perturbation is twice differentiable, the displayed sums converge, $`\chi_{\rm QCD}>0`$ and $`0<\epsilon<\pi/2`$. The imported criterion is
``` math
\begin{equation}
\begin{aligned}
M_1&<\chi_{\rm QCD}\sin\epsilon,&
M_2&<\chi_{\rm QCD}\cos\epsilon,\\
2M_0&<\chi_{\rm QCD}(1+\cos\epsilon).
\end{aligned}
\end{equation}
```
It places the unique global minimum modulo $`2\pi`$ within $`\epsilon`$ of the CP-conserving point. The bounds control the derivative, curvature and competing far minimum respectively; they do not assume a linearized small-angle solution. The missing physical input is the same-source non-QCD harmonic/amplitude table, including hidden-gauge and wrapped-brane contributions. A topological anomaly calculation cannot bound those amplitudes.

The multi-axion import supplies a complementary route. For the admitted principal $`T^2`$ bundle over K3 with real Chern-class span of rank $`r=1`$ or $`2`$, the pre-lifting count is $`b_2(X_6)=22-r`$, so there are at least twenty model-dependent candidates in addition to the universal mode. This is not a count of light physical axions. For $`N`$ surviving real directions, non-QCD charge matrix $`K_{\rm nq}`$ and QCD row $`k_{\rm QCD}`$, a direction blind to the former but not the latter exists precisely when
``` math
\begin{equation}
\operatorname{rank}K_{\rm nq}<N,\qquad
\operatorname{rank}\begin{pmatrix}K_{\rm nq}\\ k_{\rm QCD}\end{pmatrix}
>\operatorname{rank}K_{\rm nq}.
\end{equation}
```
The illustrative hidden-flat case cannot be silently imposed on the selected nonflat hidden HYM bundle. The actual coupling lattice, gauged/lifted quotient and instanton zero modes still have to be emitted together. These results make the strong-CP target precise, but do not close it .

## What the geometric support witnesses do establish

The reconstruction also uses scoped tests of the mathematical machinery. The finite $`\mathbb F_3^2`$ Cech witness gives eighty-one cocycle entries with vanishing curvature and the selected central phase. Separately, the rank-two scalar HYM calculation is a contraction in a zero-mean Wiener ball on $`T^4`$: at radius $`r=0.01`$, $`Y=0.005476265398865539`$ and $`Z(r)=0.3850761192575742`$ satisfy $`Y+Z(r)r=0.00932702659144128<r`$ and $`Z(r)<1`$. Gaussian Fourier tails and an explicit roundoff envelope are included. The result gives existence and uniqueness in that ball, with the stated transition-law patching .

These are genuine finite-cocycle and rank-two analytic witnesses. They do not evaluate the full analytic Deligne obstruction of a varying q79 spectral cover, prove global uniqueness outside the Wiener ball, or supply the physical rank-three visible bundle and its same-source rank-nine partner. Their construction details belong to the geometry/Flux source; here they explain why a successful support calculation and an open physical endpoint can coexist without contradiction.

## From finite matrices to an analytic physical family

There is a positive result between the finite reconstruction and the remaining interacting-QFT problem. Given a smooth physical elliptic family on a common Sobolev domain, a self-adjoint Hessian realization, and an isolated spectral window on a regular chart, the Dirac/Hessian family, its Riesz projector, Kato transport and analytic determinant line are canonical constructions. They add no further physical parameter once those data have been selected. The conditional construction and its finite nonselection witness are treated in the quantum-mechanics owner paper ; the frozen certificate is `q79_family_source_cutset` in Ref. . This is a useful dependency reduction, not a new assumption that every finite matrix has a unique physical continuum realization.

The reason for the distinction is simple. A finite projection forgets directions of a smooth connection. Changing a forgotten direction can change the full Dirac operator without changing any retained source row. HYM, Bianchi, action and naturality conditions must therefore select the common lift; they cannot be recovered from the $`27`$- or $`96`$-dimensional matrices alone. The later hidden-bundle existence results remain valid at their own tier, but do not by themselves supply this whole common family. Once it is supplied, three separate full-domain tasks still remain: a local chiral-measure current, gluing across crossings and disconnected sectors, and cutoff-uniform locality and fixed-coupling control. A determinant line is not that measure, and a gapped-chart projector is not an extension through a spectral crossing. Thus the analytic construction need not be reinvented, while the physical source and interacting-continuum obligations must not be silently discarded.

# Which states can carry the weak current?

Mass ratios alone do not identify a weak multiplet. In a fixed colour, let $`U_u,U_d`$ be the two left mass rotations. For the minimal current, $`V=U_u^\dagger U_d`$ is unitary. Each row has squared norm one after removing the common coupling and spacetime matrix element. This is a test of the representation, not a fit to measured branching fractions.

Consider the alternative of selecting three massive poles per charged species from the full Q79 response. In the fixed Fourier frame put
``` math
R=I-E_{00}+E_{10}+E_{02},\quad
 S=\operatorname{diag}(0,-\bar\omega,-\omega),\quad
 \omega=e^{2\pi i/3},\qquad T_M v=(Mv+vM)/2 .
```
Test the separable links $`a_f T_M\otimes Y_f`$, with phase $`R`$ for $`u,e`$ and shift $`S`$ for $`d,\nu_D`$. The $`a_f>0`$ are arbitrary for this exclusion only. The archived matrices give consecutive charged singular-value ratios above 16; every positive internal multiplier is between $`0.34`$ and $`1.4`$. Thus two states from one family cannot supply two of the required masses. Matching all three ratios requires one pole per family with the same multiplier in each family of a species. A vertex $`T'_M\otimes Y_f`$ then cannot give a transition between different singular families. The internal pair transitions act at fixed family, not between generations.

Write $`A=T_RT_R^\dagger`$ and $`B=T_ST_S^\dagger`$. An up state has a unit sheet vector $`r_\alpha`$ on an eigenline of $`A`$; each down state has a unit vector $`s_j`$ in one of the massive eigenspaces of $`B`$. Their projections $`D_1,D_{1/4}`$ select the last two diagonal entries and the six off-diagonal entries, respectively. Since the generator acts as the identity on the sheet,
``` math
\sum_j |V_{ij}|^2|\langle s_j,r_\alpha\rangle|^2
 \leq\max_{\beta\ {\rm allowed}}\|D_\beta r_\alpha\|^2 .
```
For centre-visible massive states on both legs the right hand side is less than $`0.363501`$; only $`\beta=1`$ participates. Even allowing centre-invisible massive states on either leg gives less than $`0.969643`$. These are bounds on squared strengths. The rest of the full current acts outside the proposed triple. Changing the common gauge coupling cannot repair this relative deficit against the neutral generator.

For reproducibility use $`p(x)=\det(xI-A)`$ and evaluate $`\operatorname{Tr}(D_\beta\operatorname{adj}(xI-A))/p'(x)`$ at each simple positive root. The same test with projection onto $`I/\sqrt3`$ determines visibility. The calculation supplement *Full Q79: can matter follow a geometry that recovers?*, Sections 1–3, gives rational bounds, the test with general invariant family mixing, and the five frozen input hashes. Its `gauge_profile_check.py` uses the original charged and neutral matrices. No generation is deleted from the profile. The exclusion concerns a proposed choice of external states with canonical kinetic normalization; it does not exclude a dynamical transfer with additional derived currents.

## What remains after ordinary propagation?

The calculation above concerns external states. A different question is whether two opposite weak insertions on one particle line can diagnose an additional propagating degree of freedom. First compute what the ordinary family space already supplies.

Take a constant aligned Higgs with the stated profile normalization. For incoming species $`f`$ and its weak partner $`f'`$, set $`m=Y_f`$, $`n=Y_{f'}`$ in the same family frame. At positive Euclidean squared parameters $`x,z`$, strip the common spin and vertex factors. The external singlet feeds the weak component through $`m`$; the two weak matrix units exchange the slots and then restore them. The family operator is
``` math
L_f(x)=m(xI+m^*m)^{-1},\qquad
 K_f(x,z)=L_f(x)^*(zI+nn^*)^{-1}L_f(x).
```
There is no extra mixing matrix to insert in this frame. In particular no weak charge has been assigned to a right singlet. Since the middle inverse is positive definite, $`\ker K_f=\ker m`$. A null direction of the *partner* need not suppress this response. The inherited neutral null column is exactly zero in the incoming neutral channel.

<div class="center">

| Ordered return         | Rank for $`x,z>0`$ | $`\operatorname{Tr}K_f(1,2)`$ |
|:-----------------------|:------------------:|:-----------------------------:|
| $`d\to u\to d`$        |         3          |  $`2.074068927894\,10^{-4}`$  |
| $`\nu_D\to e\to\nu_D`$ |         2          | $`4.268651104060\,10^{-26}`$  |
| $`u\to d\to u`$        |         3          |  $`1.249107544459\,10^{-1}`$  |
| $`e\to\nu_D\to e`$     |         3          |  $`5.157806516230\,10^{-5}`$  |

</div>

These are per-colour traces on the particle sector for a unit reference scalar. The neutral-return calculation of 24 December 2026 uses the printed complex decimals as rationals. The sample sets neither a physical energy nor a matching of units with the larger coefficient calculation.

Subtract the ordered product through the *entire* retained intermediate space, including singlets. At tree level in the minimal 96-state product with a linear current this exhausts the amplitude. The residual is zero, although all four rows above are nonzero. A nonzero complement in the bare enlarged calculation of *The Q79 Construction in Modal Triplet Theory*, manuscript 10, is a different experiment. Off-shell poles need not survive amputation. In particular the shift singlet kernel is killed by the weak insertion at its bare massless pole. A lost fraction of a bare current cannot be reinstated as extra strength on top of a unitary light current. A comparison beyond this control must supply any induced contacts, other spatial channels, or changes to the kinetic operator before performing the subtraction.

<!-- BEGIN MTT MANAGED COMPUTATIONAL EVIDENCE -->
# Reproducibility and Result Ownership

The earlier profile and operator packets listed below are curated at commit `f141a20ea23c` of the public [MTT results repository](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7). The repository binds each result identifier to an authority row, source artifact, hash, and verification tier. The most relevant entries are:

- **Discrete carrier.** `qutrit_weyl_27_matrix` is the exact sparse $`27\times27`$ Weyl left action.

- **Gauge and matter.** `typed_family_representation` and `native_gauge_group` are the exact chiral, anomaly, native-group, and $`\mathbb{Z}_6`$-kernel packets.

- **Finite geometry.** `physical_df_96`, `neutral_summand_hypercharge`, and `finite_inner_fluctuation` contain the profile $`D_F`$, the exact native no-go and minimal completion, the shared hypercharge line, the full one-form execution, and the selected one-Higgs projector.

- **Flavor and Higgs profiles.** `charged_yukawa_higgs_profile` is the charged/Higgs replay;
  `neutral_two_primitive_profile` is the neutral replay; and `ckm_prediction_profile` is the numerical prediction-profile certificate.

- **Electroweak rows.** `strict_pew_row` and `direct_k_higgs_row` are exact at the adopted shared primitive tier.

- **Precision transport.** `precision_15_source_transport` is the SMDR source packet;
  `precision_8x8_workspace` is the corresponding output profile packet.

- **Global scope.** `final_12_of_12_audit` closes declared-standard embedded equivalence; `strict_upgrade_ledger` records the stronger open no-knob and foundational program.

- **Gauge spectra and action.**
  `su2_finite_gauge_spectrum`, `su3_finite_gauge_spectrum`,
  `sm_gauge_density_source_promotion`, `sm_gauge_common_scheme_map`, and `sm_gauge_scale_orbit_nogo` separate finite spectra, density-weighted shape and the common kinetic anchor.

- **Refined bookkeeping.**
  `sm_minimal_parameter_ledger`, `sm_neutral_u5_tier_decision`, and `sm_branch_u9_conditional_measure` state the effective counts and adopted neutral/branch closures; the historical strict ledger is not relabeled by them.

- **Strong-CP reductions.** `e6_qpsi_qcd_anomaly`, `sm_axion_gs_reduction`, `sm_axion_quality_bound`, and `sm_multiaxion_superset` supply the current, coupling and quality criteria, not the missing physical instanton amplitudes.

- **Geometric support.** `literal_cech_witness` and `hym_wiener_contraction` are the finite-cocycle and certified rank-two witnesses, not the visible rank-three endpoint.

Reproduction should start from those released artifacts, not from historical status sentences in the development corpus. The current authority ledger is deliberately stronger than search order: an old file containing “open” or “closed” does not override the selected row and hash.
<!-- END MTT MANAGED COMPUTATIONAL EVIDENCE -->

# Relation to Standard Approaches

The ordinary renormalized SM specifies the field representations and treats its masses, mixings, couplings, Higgs parameters, and CP data as measured renormalized coordinates. The present MTT program adds an explicit finite carrier and a selected structural route to the same representation. That is a meaningful reduction of structural arbitrariness, especially for the anomaly-free shared circle, finite-algebra completion, and one-Higgs submodule. The effective thirteen/nineteen coordinate ledger additionally records a declared profile reduction. Independent prospective validation of those reductions, and selection of the remaining empirical values, are stronger questions.

Almost-commutative spectral geometry is the closest established mathematical comparison. It also encodes the SM representation and Higgs field through a finite algebra and Dirac operator, and the spectral action produces the corresponding bosonic operator content . The MTT calculation differs by adding the $`27`$-dimensional Weyl carrier, q79/proto-spinor source constraints, and a tiered same-source program. At present it shares the familiar limitation that finite Dirac entries and absolute action normalization require additional input or selection.

The SMDR calculation is not an alternative fundamental theory. It is the precision engine used to transport a declared renormalized SM point. Its inclusion greatly improves consistency and reproducibility, but does not convert an input point into a prediction.

# Remaining Theorems and Falsifiers

The remaining frontier is short enough to state without reopening solved finite rows.

1.  **Zero-primitive electroweak source (B.SM.01).** Emit $`P_{\mathrm{EW}}`$ from the selected source geometry and action normalization without using its observed target.

2.  **No-knob SM values and precision (B.SM.02).** Emit the gauge, charged-flavor, CKM/PMNS, Higgs, and threshold values from that same source; transport them with a complete uncertainty and covariance record; and compare held-out observables.

3.  **Selected upper action (B.ACTION.01).** Construct one upper differential/action whose automorphisms, zero modes, and transferred products reproduce the accepted lower operators.

4.  **Interacting quantum completion (B.QFT.02).** Supply the geometry-selected nonperturbative gauge–BRST completion or controlled regulator limit and its physical state.

5.  **Strict neutral, strong-CP, and global branch sources.** Select the neutral holonomy, scale and nil boundary independently; fill the nonperturbative axion-quality and coupling-lattice payload; and define the global carrier space and selection measure. Do not reopen the holonomy-preserving Dirac/ordering result or the finite conditional branch measure.

The program is falsifiable at several levels. A failed exact replay of the released finite packets would invalidate the corresponding structural claim. A proof that the selected projector is not compatible with the full upper action would invalidate the one-Higgs source interpretation. A future source emitter that uses measured targets in its construction would remain a replay, not a prediction. Finally, a held-out parameter or observable outside the certified uncertainty region would refute that proposed no-knob source law without undoing the exact representation theory.

# Conclusion

The discrete carrier, anomaly tests and one-doublet projection give finite checks on the selected representation. The supplied profile then fixes a Dirac operator of rank 92. The archived precision and flavor comparisons have the scope of their input uncertainties. Embedded equivalence holds under the field and quantization identifications stated in the theorem. Their independent derivation would strengthen that comparison.

The later imports replace a generic parameter warning by an explicit thirteen-coordinate non-neutrino and nineteen-coordinate minimal-neutral ledger, excluding QCD theta. They also close the declared neutral and two-branch conditional problems and identify exact tests for the strong-CP mechanism. Their assumptions explain both the progress and why a selected universe with independently predicted values is still a stronger target.

The remaining scientific leap is not to recompute those matrices again. It is to construct the same-source value functional and upper action that select the admitted profile before empirical comparison. That boundary is now explicit, testable, and narrow enough to guide the next work.

<div class="thebibliography">

10

A. H. Chamseddine and A. Connes, “The Spectral Action Principle,” *Commun. Math. Phys.* **186** (1997) 731–750, [arXiv:hep-th/9606001](https://arxiv.org/abs/hep-th/9606001).

C. A. Stephan, “Almost-Commutative Geometry, Massive Neutrinos and the Orientability Axiom in KO-Dimension 6,” *J. Phys. A* **40** (2007) 9941–9956, [arXiv:hep-th/0610097](https://arxiv.org/abs/hep-th/0610097).

D. Tong, “Line Operators in the Standard Model,” *JHEP* **07** (2017) 104, [arXiv:1705.01853](https://arxiv.org/abs/1705.01853).

E. Witten, “An $`SU(2)`$ Anomaly,” *Phys. Lett. B* **117** (1982) 324–328.

S. P. Martin and D. G. Robertson, “Standard Model Parameters in the Tadpole-Free Pure $`\overline{\mathrm{MS}}`$ Scheme,” *Phys. Rev. D* **100** (2019) 073004, [arXiv:1907.02500](https://arxiv.org/abs/1907.02500).

P. Nero, “MTT Results Reproducibility Capsule,” commit `f141a20ea23c`, <https://github.com/PeterNero/mtt-results-repro>.

P. Nero, selected finite weak/color gauge-spectrum certificates, frozen in Ref. , entries `su2_finite_gauge_spectrum` and `su3_finite_gauge_spectrum`.

P. Nero, selected positive-density promotion, common-scheme coupling map and scale-orbit obstruction, frozen in Ref. , entries `sm_gauge_density_source_promotion`, `sm_gauge_common_scheme_map`, `sm_gauge_scale_orbit_nogo`.

P. Nero, *One repair time or many? A gauge-ratio test on Full Q79*, 19 December 2026, accompanying calculation note and `verify_clock.py`. The note gives the sector contraction, the covariance calculation and the source identifiers A53 and A68–A90.

P. Nero, post-A89 minimal parameter ledger, frozen in Ref. , entry `sm_minimal_parameter_ledger`.

P. Nero, neutral U5 tier decision and conditional U9 measure, frozen in Ref. , entries `sm_neutral_u5_tier_decision` and `sm_branch_u9_conditional_measure`.

P. Nero, $`E_6`$ current audit and conditional Green–Schwarz axion/quality reductions, frozen in Ref. , entries `e6_qpsi_qcd_anomaly`, `sm_axion_gs_reduction`, `sm_axion_quality_bound`, and `sm_multiaxion_superset`.

P. Nero, finite Cech witness and certified rank-two HYM contraction, frozen in Ref. , entries `literal_cech_witness` and `hym_wiener_contraction`; interpreted in the Flux compactification audit.

P. Nero, *Modal Triplet Theory and Nonrelativistic Quantum Mechanics: A Coherent-Sector Reconstruction and the Born-Source Boundary*, current canonical manuscript, [MTT papers repository](https://github.com/PeterNero/mtt-papers/tree/main/papers/modal-triplet-theory-from-mtt-to-quantum-mechanics); release family [doi:10.5281/zenodo.17074246](https://doi.org/10.5281/zenodo.17074246).

D. Buttazzo et al., *Investigating the near-criticality of the Higgs boson*, JHEP 12, 089 (2013). <https://doi.org/10.1007/JHEP12(2013)089> S. Antusch et al., *Running neutrino mass parameters in see-saw scenarios*, JHEP 03, 024 (2005). <https://doi.org/10.1088/1126-6708/2005/03/024> P. Nero, *The Q79 Construction in Modal Triplet Theory: A Common Geometric Construction, Exact Finite Realizations and Physical Completion Conditions*, Zenodo, version 12 (2026). <https://doi.org/10.5281/zenodo.25507468> P. Nero, *Execution of Modal Triplet Theory I: Gauge, HYM, Threshold, and Axion Status after Profile-Standard SM Closure*, Zenodo, version 8 (2026). <https://doi.org/10.5281/zenodo.18262313> P. Nero, *Theta Closure in Modal Triplet Theory I: Gauge-Profile Targets from Multi-Loop Common-Scheme Transport*, Zenodo, version 7 (2026). <https://doi.org/10.5281/zenodo.18255244> P. Nero, *The Spectral Action as a Conditional Shadow of Coherent Fixed-Point Geometry A source contract between Modal Triplet Theory and almost-commutative geometry*, Zenodo, version 7 (2026). <https://doi.org/10.5281/zenodo.18261749> A. Ceccucci, Z. Ligeti and Y. Sakai, *CKM Quark-Mixing Matrix*, Particle Data Group, 2025 update, Eqs. 12.3–12.4. <https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf> P. Nero, *Full Q79: checks for the particle and return tests*, Accompanying calculation sources (31 December 2026). <https://github.com/PeterNero/mtt-papers/tree/main/releases/2026-12-31/checks>

</div>
