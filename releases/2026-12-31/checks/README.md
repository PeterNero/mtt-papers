# Full Q79: checks for the particle and return tests

These four bounded programs accompany the 31 December 2026 manuscripts.
They use the selected Full Q79 member (orientation F, q = 79, m = 1).
They do not construct new model data or call an optimizer.
Keep all four files together. Run with assertions enabled.

```sh
python -m pip install numpy==2.4.4 python-flint==0.9.0 sympy==1.14.0
python -B flavour.py
python -B charge.py
python -B terminal.py
python -B timing.py
```

The reference run used CPython 3.14.2. The checks use real balls,
integer and symbolic arithmetic, and reductions of specified exact
matrices. Each command must exit with status zero. To also compare the
residues to the archived family files, use an unmodified checkout of
[mtt-results-repro at f141a20e](https://github.com/PeterNero/mtt-results-repro/tree/f141a20ea23c5c3ff19cc2161c0e226e29ade8a7).
Preserve the committed bytes (no automatic line-ending conversion).
The argument is the repository root, not its release directory.

```sh
python -B timing.py --results /path/to/mtt-results-repro
```

The optional mode checks the SHA-256 values of four inputs under
`release/results` (`q79_superconnection_02c1_c5`, `physical_df_96`,
`charged_yukawa_higgs_profile` and `neutral_two_primitive_profile`).
It also checks the frequency separation and fixed-pulse bounds.

## What to compare

- [Standard Model v13](../084/main.pdf): `flavour.py` solves the implicit
  first-angle equation before comparing to the targets. It checks both
  phase conventions, the input box and an adverse perturbation. The
  separate distances are not a joint likelihood. The family basis,
  corrections and charged magnitudes are inputs.
- [Execution I](../041/main.pdf), [the spectral action](../124/main.pdf)
  and [Theta Closure I](../125/main.pdf): `charge.py` checks the
  centre, finite anomaly sums, carrier and rank count, the trace
  identities, four commutator tests, a two-family-matrix calculation
  and a common heat-time bound. It imports the residues in `terminal.py`.
- [Full Q79 12](../056/main.pdf): `terminal.py` checks the two distinct
  launches, odd bracket ranks 729, moving-axis and symmetric-cubic
  ranks and the corner spans giving 5,832 and 4,941. The marked
  launch needs the first duration correction: the cubic rank goes
  from 119 to 120. A nonzero reduced minor gives a lower bound over
  the exact field. The passage to admissible schedules and the inverse
  argument are given in the paper, not by counting columns.
- [Full Q79 12](../056/main.pdf) and [Cohesive Closure Repair](../025/main.pdf):
  `timing.py` verifies the ordered link, current, moment and material
  rate calculations and the limiting gap ratios -16/5 and -6/5.
  These are ratios of changes, not absolute probabilities. The
  preparation, contact law, limits and nonzero denominator matter.

No experiment, physical apparatus, absolute mass scale, global
trivialization or continuum solution is inferred by these scripts.
For the distinction between an arithmetic test, a formal implication
and a physical input see the [verification companion](../145/main.pdf).
