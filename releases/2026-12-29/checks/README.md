# Full Q79: calculations used by manuscript 11 and its companions

These are small, stand-alone arithmetic tests on the **fixed full**
construction, q = 79, F orientation, m = 1. No network, further profile
fit, or earlier working directory is needed. Use Python 3.11 or later with
SymPy and run from this directory, with assertions enabled:

```text
python -B heat.py
python -B returns.py
python -B motion.py
python -B cycle.py
```

- **heat.py**: the two separate inputs are the weak-scale SMDR comparison
  and rounded sector moment summaries at M_Z. Checks the explicit
  constant-heat and one-loop inequalities of [the SM paper](../084/main.pdf)
  and the field-domain comparison in [Closure Geometry](../017/main.pdf).
  This is not a new running-coupling fit or a reconstruction of masses.
- **returns.py**: tests the ordinary signed shift, elastic two-contact
  arithmetic, cyclic space and separated frequencies using the printed
  enclosures. The bounds on the family singular values are inputs. It does
  not derive physical wave packets, a detector or an interaction rate.
- **motion.py**: checks the marked short products, their four relative
  derivatives, pairings with the dual witnesses, consistency of the
  equality systems, independent force rows and the opposite relative
  phase calculation. See [Full Q79](../056/main.pdf). The calculation
  neither requires nor proves the physical selection of this moving
  domain, comparison or action.
- **cycle.py**: checks the three angular comparisons of [Recursive Closure
  Consistency](../102/main.pdf), the ordinary moment determinant of Full
  Q79, and the rank-two constrained homogeneous example and competing
  mixture of [the dark-sector diagnostic](../001/main.pdf). It does not
  compute an observed cosmological parameter or a dynamical decay rate.

The examples reproduce finite steps in the written arguments. They are
not the full Lean corpus, the entire analytic proof of an interacting
theory, or an archive of original particle data. The [Lean companion](../145/main.pdf)
distinguishes calculated input identities from formal consequences. The
[typed roadmap](../071/main.pdf) distinguishes the levels of interpretation.
