"""Small regression witnesses for the September editorial corrections."""
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SM = "modal-triplet-theory-from-mtt-to-standard-model-a-rigor-923ad6b1"
COH = "cohesive-closure-repair-and-its-hodge-kernel-and-projection-shadows"


class EditorialImportTests(unittest.TestCase):
    def test_metadata_abstract_is_plain_text_and_release_unchanged(self):
        meta = json.loads((ROOT / "papers" / SM / "metadata.json").read_text())
        self.assertNotIn("\\", meta["abstract"])
        self.assertEqual(meta["current_version"], "v6")
        self.assertEqual(meta["latest_zenodo_release"]["version"], "v3")
        self.assertEqual(meta["latest_zenodo_release"]["doi"],
                         "10.5281/zenodo.21720135")
        for paper in (
            "constructive-mtt-quantum-gravity-ii-brst-lifting-gauge-e3cb613b",
            "modal-triplet-theory-mtt-as-a-selection-principle-for-h-56b22927",
        ):
            current = json.loads((ROOT / "papers" / paper / "metadata.json").read_text())
            self.assertEqual(current["current_version"], "v3")
            self.assertEqual(current["latest_zenodo_release"]["version"], "v2")
            self.assertEqual(current["version_relation"], "current_source_newer_than_release")
            self.assertEqual(current["release_state"], "current_revised_tex")

    def test_q79_working_editions_preserve_published_versions(self):
        for paper, working, released in (
            ("from-modal-triplet-theory-to-noncommutative-geometry-sp-7b0575b3", "v7", "v6"),
            ("the-proto-spinor-conditional-spinorial-closure-and-the-973217d8", "v9", "v7"),
            ("modal-triplet-theory-from-mtt-to-standard-model-a-rigor-923ad6b1", "v6", "v3"),
            ("the-spectral-action-as-a-shadow-of-coherent-fixed-point-c1df8987", "v3", "v2"),
        ):
            with self.subTest(paper=paper):
                folder = ROOT / "papers" / paper
                meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
                self.assertEqual(meta["current_version"], working)
                self.assertEqual(meta["latest_zenodo_release"]["version"], released)
                self.assertEqual(meta["version_relation"], "current_source_newer_than_release")
                self.assertEqual(meta["release_state"], "current_revised_tex")
                tex = (folder / "main.tex").read_text(encoding="utf-8")
                self.assertIn("Version " + working[1:], tex.split(r"\begin{document}")[0])

    def test_explicit_incidence_correction(self):
        ranks = [3, 8, 8, 80, 3]
        incidence = [[1, 1, 0, 0, 1], [1, 0, 1, 0, 1],
                     [1, 0, 0, 1, 1], [1, 0, 0, 0, 1],
                     [1, 1, 1, 1, 1], [1, 0, 0, 0, 1]]

        def count(rows):
            blocks = [(i, j) for i in range(5) for j in range(5)
                      if any(row[i] and row[j] for row in rows)]
            return len(blocks), sum(ranks[i] * ranks[j] for i, j in blocks)

        self.assertEqual(count(incidence), (25, 10404))
        self.assertEqual(count(incidence[:4] + incidence[5:]), (19, 7716))
        self.assertEqual(10404 - 7716, 2688)
        self.assertEqual(30**2 + 8 * 9**2, 1548)

    def test_isometric_pullback_does_not_imply_reduction(self):
        # J'=(1,1), T=(1,0)^t, U=1 and J=1: the chain row holds.
        Jprime = (1, 1)
        T = (1, 0)
        self.assertEqual(sum(a * b for a, b in zip(Jprime, T)), 1)
        Hprime = [[a * b for b in Jprime] for a in Jprime]
        HprimeT = tuple(sum(row[j] * T[j] for j in range(2))
                       for row in Hprime)
        self.assertEqual(sum(T[i] * HprimeT[i] for i in range(2)), 1)
        self.assertNotEqual(HprimeT, T)
        tex = (ROOT / "papers" / COH / "main.tex").read_text()
        self.assertIn(r"J'^\dagger U=TJ^\dagger", tex)
        self.assertIn("rather than an onto equivalence", tex)

    def test_zero_residual_does_not_control_ambient_projector(self):
        H, Hprime = (0, 1), (0, 1, 0)
        self.assertEqual(Hprime[:2], H)
        retained = tuple(int(x == 0) for x in H) + (0,)
        ambient = tuple(int(x == 0) for x in Hprime)
        self.assertEqual(max(abs(a - b) for a, b in zip(ambient, retained)), 1)
        self.assertEqual(min(x for x in Hprime if x > 0), 1)
        tex = (ROOT / "papers" / COH / "main.tex").read_text()
        self.assertIn("Retained projectors are not the whole ambient projector", tex)
        self.assertIn(r"\Pi'=T\Pi T^\dagger+\Pi'_\perp", tex)
        self.assertIn("common rectifiable", tex)

    def test_small_perturbation_does_not_preserve_literal_kernel(self):
        from fractions import Fraction
        A, B = (0, 1), (Fraction(1, 1000), 1)
        self.assertEqual(max(abs(a - b) for a, b in zip(A, B)), Fraction(1, 1000))
        self.assertEqual(sum(x == 0 for x in A), 1)
        self.assertEqual(sum(x == 0 for x in B), 0)
        self.assertEqual(sum(x < Fraction(1, 2) for x in A),
                         sum(x < Fraction(1, 2) for x in B))


if __name__ == "__main__":
    unittest.main()
