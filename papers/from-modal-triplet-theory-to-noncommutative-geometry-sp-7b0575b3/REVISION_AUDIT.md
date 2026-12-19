# Noncommutative geometry v7 revision audit

## 19 December 2026

This working edition supersedes v6 in the manuscript repository. Published records are unchanged.

The coefficient field in the finite one-form calculation was implicit. Section 5 proves the real span, its enlargement and the common weak seed orbit in link coordinates. The Standard Model paper remains the owner of the finite inner-fluctuation application. No physical elimination is inferred from orthogonality.

Evidence reviewed in the [joint revision record](../../editorial-reviews/2026-12-19/SUMMARY.md) includes q79-a51-origin-2026-12-19/README.md §2 and lean-proofs/MTTDownstairs/InnerForms.lean.

The orbit calculation does not determine the evolution of fields outside the doublet. The earlier audits below describe their respective editions.

# MTT to Noncommutative Geometry v6 Revision Audit

Date: 2026-07-29

Status: Version 6 reproducibility successor; released Versions 4 and 5 preserved

## Current version delta

Version 6 is a bounded reproducibility revision. It preserves every
scientific statement, theorem tier, numerical value, and open boundary from
Version 5. It adds stable managed evidence blocks to the TeX and Markdown,
maps exactly the six result rows declared in `metadata.json`, and pins those
rows to curated-results commit
`31247ebb5c22f3fbb5443024365433c6ee0bff4a`.

The six mappings are tier-sensitive:

- exact: `native_gauge_group`, `neutral_summand_hypercharge`,
  `su3_finite_gauge_spectrum`, and `typed_family_representation`;
- profile replay: `finite_inner_fluctuation` and `physical_df_96`.

The repository citation is provenance, not a promotion of the two profile
packets or a claim that the open continuum and source-value layers have
closed.

## Retained Version 5 scientific delta

Version 5 retains v4's replacement of the original first-principles claim by
a typed almost-commutative profile encoding. It adds the A57--A62
gauge-fixed fluctuation chain: the one-loop coefficient vector is derived
from the selected representation, and all ten matter, scalar, and gauge/ghost
internal spectrum rows are exact finite calculations with zero added
continuous parameters. Their common normalized nonzero spectral shape proves
that they cannot by themselves provide the missing nonuniversal gauge
thresholds. Physical Wick selection, source-derived finite Dirac values,
continuum q79 realization, physical threshold operators, and nonperturbative
quantum transport remain open.

## Source and disposition

- Superseded source:
  released corrected version 4 in this paper directory and on Zenodo
- Superseded `main.tex` SHA-256:
  `91b68b1e7ca2d96fe2cf602804b28a29f34b78dbe2842fbcca3af20af43d765e`
- Successor:
  `papers/from-modal-triplet-theory-to-noncommutative-geometry-sp-7b0575b3/main.tex`
- Disposition:
  retain as a typed almost-commutative encoding; withdraw the first-principles
  derivation and unique-normalization claims.

## Controlling current authorities

The current-status decisions use the curated authority rows, not historical
corpus wording:

| Authority | SHA-256 | Use in v5 |
|---|---|---|
| A10 | `78be7385c3acfb484f31db7fad08a525bced4b86eb0df63c4622a772e730571e` | Master correction specification |
| A44 | `2a3a4345f1ddc4fe2d1a8ad838abdb02c832701fae02fed57c7b8f2902fab721` | Qutrit/SM algebra no-go and conditional corner bridge |
| A45 | `23ff816d6b04789f479dca6c8bf70f790832c7ef1cbb995115ff458d0388f633` | Family/gauge-factor correction and selected rank flag |
| A46 | `7413bbfac4fd741ab024a056d31f21a3faa6a959101253e8f41df8afd4358226` | Three-family chiral representation and anomaly table |
| A47 | `21934c068f22a25419b09627a5512aa563556bbf8d95eb23e9d6885c01658de1` | Native gauge group and global Z6 quotient |
| A48 | `75412a0ee97081196e2cd3b331fdf53a2346c6bd96bb2d209e357abbbd01d054` | Explicit finite bimodule |
| A49 | `221241fe49f9390ad1be6d75320a0c6cbe565914860b2e723a5e0e09a04c1e59` | Profile finite Dirac operator and three-summand no-go |
| A50 | `327fa5b3468908fef396f4d76dc3e0d98f993d570510d08765dc1bb157be2fd1` | Neutral completion and anomaly-free shared circle |
| A51 | `423e3ae86dd8b5abee19e38d53f0bb003fb53fc0e5adc872076cab546934e893` | Finite one-forms, one-Higgs projector, and profile traces |
| A52 | `cd5c4a0af557470a6687a71241228432e4c9d94b216c69a37aec6fbf6823f99e` | Product-triple scope, normalization no-go, and moment ambiguity |
| A57 | `afc69de818c28f081dda4c50bbceeabbbdc7d55877f5ebeebd50c7b41df013f9` | Gauge-fixed complex and exact one-loop coefficient vector |
| A58 | `3f604237002b7bdd5170c91a051b6d17967527caddb903c18d1671b87fb07db1` | Eight of ten exact spectrum rows and nonabelian candidate audit |
| A59 | `dc5ab20f4b50fb74dabff1980b89e328e147cef9881f22b938aa6827da4584d9` | Retired SU2/SU3 binding routes |
| A60 | `bd535afed61ff81de289106a3286c3fbbd20e0f50499334bfc2e564fa772c913` | Exact BRST cancellation and remaining-source lock |
| A61 | `04ac6a5c04995f272fdae9447771fd86d7958e859861e433f38ef426c676d545` | Exact finite SU2 row and retirement of the repaired matrix lane |
| A62 | `e88231924a052c5aab281fcea7cf879aa5e8672a169c62c12d4017734d41c13c` | Exact ten-spectrum closure and universal-shape limitation |

## Evaluation of the three recorded corrections

### 1. The Standard Model finite algebra was assumed

The correction remains applicable, but current results permit a stronger
replacement.

- v3 began with `C + H + M3(C)` and called the result an MTT derivation.
- A44 proves that the selected qutrit algebra `M3(C)^3` is not isomorphic to
  that algebra by real dimension and center dimension.
- A45 proves that the `C^3` factor is the family/character factor, not the
  three gauge-rank lanes.
- A46-A50 then construct the separate gauge representation, native group,
  finite bimodule, necessary neutral summand, orientation/intersection data,
  and unique anomaly-free hypercharge line.

Version 5 therefore states an executed finite profile construction rather
than either an assumed algebra or a direct renaming of the qutrit algebra.

### 2. The Wick dictionary was absent

The correction remains fully applicable.

Version 5:

- declares the product spectral triple to be Euclidean;
- lists the minimum Lorentzian-to-Euclidean data needed for a physical Wick
  contract;
- states that the compact shared phase circle is not physical time; and
- cites the primary NCG literature on Wick rotation and fermion doubling.

No MTT theorem currently supplies this physical Wick contract.

### 3. Spectral-action assumptions were conflated with fixed-point projection

The correction remains applicable.

Version 5 retains the reducing-projector theorem. A fixed-point projector preserves
an existing real even spectral triple only when it reduces the algebra
representation and Dirac operator, commutes with the real structure and
grading, remains faithful, and separately preserves the finite orientation
and pairing data. This proves exactly what projection can do without claiming
that projection constructs the spectral input.

## Additional current-result corrections

Version 5 includes the following changes required by the current results:

1. Records the A49 no-go for the uncompleted three-summand finite triple.
2. Uses the selected additional neutral complex summand from A50.
3. Records that raw A51 inner fluctuations contain three Higgs doublets.
4. Uses the selected rank-four projector for the one-Higgs profile sector.
5. Labels the finite Dirac entries and Yukawa traces as profile replay.
6. Records the A52 no-go for universal gauge normalization on the selected
   pure-SM running branch.
7. Records the exact scaling degeneracy of the cutoff scale and moments.
8. Replaces FRG/pAQFT/QG "matching" by a typed compatibility statement.
9. Adds explicit curated result identifiers and repository provenance.
10. Derives the exact one-loop coefficient vector from the selected
    representation and gauge-fixed complex.
11. Records all ten exact finite matter, scalar, and gauge/ghost spectrum
    rows.
12. Retires the failed SU2 raw-Fourier and repaired Heisenberg color-source
    routes rather than treating them as physical thresholds.
13. Records the exact universal-shape limitation: the normalized finite rows
    cannot supply nonuniversal gauge thresholds.

## Retained theorem content

The following content survives:

- the standard product-triple theorem after its Euclidean and finite inputs
  are supplied;
- compact resolvent and bounded commutators under the standard product
  hypotheses;
- the standard spectral-action heat-kernel expansion;
- generation of gauge and scalar operator content by inner fluctuations; and
- compatibility of the selected finite profile triple with that standard NCG
  machinery.

## Remaining boundary

The successor does not claim:

- a physical nonpullback q79 HYM realization;
- a connection/Hessian-preserving continuum intertwiner;
- an MTT derivation of Lorentzian spacetime or Wick rotation;
- source-derived finite Dirac/Yukawa values;
- source-derived overlap kinetic metric or proper-time measure;
- a sector-dependent physical continuum threshold operator;
- unique spectral cutoff moments;
- no-knob Standard Model values; or
- a renormalized nonperturbative quantum field theory.

These boundaries agree with the current B.GEO.01, B.OP.01, B.ACTION.01,
B.QFT.02, B.SM.01, and B.SM.02 frontier.

## Release Requirements

- The abstract contains scientific content only.
- The unnumbered Version 6 Revision Note contains Supersedes, Reason,
  Resolution, Retained content, and Open boundary.
- The A57--A62 results are summarized and attributed rather than duplicated
  as new theorem bodies.
- The six metadata result mappings occur in managed TeX and Markdown
  evidence blocks and preserve their exact/profile tiers.
- The TeX, PDF, Markdown transcription, metadata, and source-tree hashes must
  be refreshed and visually checked before the release is frozen.
