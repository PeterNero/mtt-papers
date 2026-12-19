# Proto-spinor v9 revision audit

## 19 December 2026

This working edition supersedes v8 in the manuscript repository. Published records are unchanged.

The trace data alone do not specify the orientation of the shift. Section 10.2 gives the inverse-shift response in the Fourier frame. The fixed center and the Dirac kernel are distinct. The moving-profile example derives the speed difference of −62/75 in a specified gradient model.

Evidence reviewed in the [joint revision record](../../editorial-reviews/2026-12-19/SUMMARY.md) includes full-q79-downstairs-verification-2026-12-18/RESPONSE.md, q79-step-descent-2026-12-19/README.md and lean-proofs/experiments/MatchedDescent.lean.

Profile motion requires a choice of state, metric and evolution parameter. The earlier audits below describe their respective editions.

# Proto-Spinor v7 Release Audit


## September 12, 2026 Contextual Revision (v8)

- Supersedes: current v7, incremented once. Prior revision notes and all released Zenodo identities are preserved. This is unreleased authoring work.
- Reason and resolution: 29 owner results are explained, including the entire exploratory Vue source, finite branching and response, continuum/Deligne conditional compilers, all family refinements, and complete-carrier free CAR/GNS equivalence.
- Current anchors: sec:finite-response; sec:continuum-compiler; sec:endpoint-descent; sec:root-continuation; sec:simulation; sec:consumer-geometry; sec:consumer-strain.
- Shared correction SPINOR.POLAR.METRIC.01: skew/symmetric component orthogonality holds in identity-normalized coordinates, but polar variations at a general positive U are Omega U and delta U and need not be ambient-Frobenius-orthogonal. The concrete diag(2,1,1) witness has pairing 1. The local 3+6 count and the strain-coordinate 1+2+3 projectors survive.
- Shared correction SPINOR.SCALAR.FIELD.01: a real rank-six strain carrier must be complexified, or a compatible real form chosen on the complex trace carrier, before asserting a linear isomorphism. This is not an added spacetime dimension.
- Consumer correction: a linear root-space embedding is excluded; the six-coordinate nonlinear strain shadow forgets triangle phase from a generically seven-dimensional quotient. Its reduced Green covariance is shorted only where invertible. Zero-edge normal cost is degree one, not an ordinary boundary Hessian; a rank-six or local C4 contract forces the regular stratum.
- Retained: established finite/profile SM and canonical operational QM, hidden projective/existential HYM, finite/local q79 results, and ordinary physical measurement. No physical status was promoted from packet flags.
- Open: selected visible-hidden common-chamber endpoint and literal metrics, reduced Green and domains, physical symmetry/action/compactification, strict value sources and SI normalization where applicable. The fixed-point analytic hypotheses are not supplied by finite arithmetic.
- Validation and source provenance: final source hashes, per-result assessments, full reading coverage, bounded checks, builds and page-by-page PDF inspection are recorded in editorial-reviews/2026-09-12/spinor.json. Local build logs and rendered QA are under this paper's tmp directory. Global catalog, Kernel and release integration are parent-owned.

## v7 publication delta

- **Supersedes:** v6.
- **Reason:** loop memory, double covering, finite q79 return, and physical
  fermions needed to be separated into four readable layers.
- **Resolution:** add the rotation-lift picture and explicit finite-return
  calculation without changing theorem status.
- **Retained:** every v6 shared-line and SpinC-return result.
- **Remaining:** global Spin, nonflat FM/HYM, continuum intertwining, and
  Lorentzian particle dynamics.

**Date:** 2026-07-22  
**Selected source:** `The_Proto_Spinor__Conditional_Spinorial_Closure_and_q79_Interface_v6/main.tex`  
**Supersedes:** Proto-Spinor v5

## Current status

Version 6 upgrades the q79 proto-spinor interface from a local binary-dihedral
lift to an exact flat differential-line and finite SpinC-Fourier return
theorem. The strict global Spin obstruction, physical nonflat FM/HYM lift,
world-in-world continuum intertwiner and Lorentzian particle theory remain
open and are not inferred from the finite result.

## Changes in this version

1. Added the universal `Z64` line and exact determinant/CLN/root-plane/Hessian
   pullback theorem.
2. Derived the common BHT-Hori operator `J_FM`, including
   `J_FM^T J_FM=I` and `J_FM^2=-I`.
3. Added the rank-two complex polarizations `(I minus/plus i J_FM)/2`.
4. Proved the `S3 -> Z64` quarter-root no-go and moved the lift to the correct
   binary sheet group `Dic3`.
5. Added the exactly two conjugate phase-root maps, producing
   `(plus/minus i J_FM)^2=I` with no fitted selector.
6. Added the Boothby-Wang interpretation of Lens and Nil as parallel, not
   nested, circle-bundle geometries.

## Evidence used

- `Q79_UNIVERSAL_SHARED_DIFFERENTIAL_LINE_AND_FINITE_OPERATOR_INTERTWINER_v1.md`
- `Q79_BHT_HORI_CLIFFORD_POLARIZATION_AND_DOUBLE_RETURN_v1.md`
- `Q79_BINARY_SHEET_FM_SHARED_ROOT_AND_SPINC_RETURN_v1.md`
- their executable JSON certificates and builders

## Nonpromotion guards

- SpinC cancellation is not a strict global Spin lift.
- The two conjugate `plus/minus i` lifts are orientations of one determinant
  structure, not proof of two observable universes.
- Double return is a finite representation theorem, not periodic physical
  time, flat spacetime, or zero gravity.
- The physical continuum HYM connection and Hessian still require a separate
  same-source comparison.

## Expository revision, 2026-07-28

The v6 theorem set and nonpromotion guards are unchanged. The paper now opens
with a four-layer reading guide separating the local comparison field,
conditional spin lift, selected q79 finite carrier, and downstream physical
fermion theory. A continuous `2 pi`/`4 pi` frame-lift explanation makes the
double-cover theorem concrete without importing a Dirac action or particle
ontology.

The exact finite return is explained directly from
`J_FM^2 = -I` and the conjugate `+i/-i` roots. Further discussion clarifies
that the rank `1+2+3` entries are algebraic carrier roles rather than particle
assignments, and that SpinC phase compensation does not close the independent
global Spin obstruction. No open continuum or Lorentzian gate was promoted.
