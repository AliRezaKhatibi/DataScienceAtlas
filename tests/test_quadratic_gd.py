import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('quadratic_gd',Path(__file__).resolve().parents[1]/'chapters/04-optimization/code/quadratic_gd.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class GradientTests(unittest.TestCase):
    def test_exact_error_formula(self):
        for eta in [.1,.25,.4,.5,.6]:
            for k,x in enumerate(m.trajectory(6,2,4,eta,6)):
                self.assertAlmostEqual(x-2,4*(1-4*eta)**k)

    def test_stability(self):
        for eta in [.1,.4]:
            self.assertLess(abs(m.trajectory(6,2,4,eta,15)[-1]-2),.01)
        self.assertEqual(m.trajectory(6,2,4,.25,1)[-1],2)
        self.assertGreater(abs(m.trajectory(6,2,4,.6,10)[-1]-2),4)

    def test_boundary(self):
        self.assertEqual(m.trajectory(6,2,4,.5,4),[6,-2,6,-2,6])

    def test_validation(self):
        for c,eta in [(0,.1),(1,0),(float('nan'),.2)]:
            with self.assertRaises(ValueError):
                m.multiplier(c,eta)


if __name__ == '__main__':
    unittest.main()
