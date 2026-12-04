import importlib.util
import sys
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / 'chapters/09-machine-learning/code/weighted_ward.py'
spec = importlib.util.spec_from_file_location('weighted_ward', PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


class WardTests(unittest.TestCase):
    def test_population_changes_first_merge(self):
        centers = [(0,), (1,), (3,)]
        a, ac = mod.weighted_ward(centers, [1, 1, 1], 2)
        b, bc = mod.weighted_ward(centers, [100, 100, 1], 2)
        self.assertEqual([g.members for g in a], [(0, 1), (2,)])
        self.assertEqual([g.members for g in b], [(0,), (1, 2)])
        self.assertAlmostEqual(ac[0], 0.5)
        self.assertAlmostEqual(bc[0], 400 / 101)

    def test_sse_identity(self):
        left, right = [0., 2.], [3., 4., 8.]
        def sse(xs):
            mean = sum(xs) / len(xs)
            return sum((x - mean) ** 2 for x in xs)
        a, b = mod.Group(2, (1.,), (0,)), mod.Group(3, (5.,), (1,))
        self.assertAlmostEqual(mod.merge_cost(a, b), sse(left+right)-sse(left)-sse(right))

    def test_constant_population_scaling(self):
        centers = [(0,), (2,), (9,), (12,)]
        a, x = mod.weighted_ward(centers, [1]*4, 1)
        b, y = mod.weighted_ward(centers, [5]*4, 1)
        self.assertEqual(a[0].centroid, b[0].centroid)
        for u, v in zip(x, y):
            self.assertAlmostEqual(5*u, v)

    def test_invalid_inputs(self):
        for counts in ([0, 1], [1], [1.5, 1]):
            with self.assertRaises(ValueError):
                mod.weighted_ward([(0,), (1,)], counts, 1)


if __name__ == '__main__':
    unittest.main()
