import importlib.util
import math
import unittest
from pathlib import Path

spec=importlib.util.spec_from_file_location('bisection',Path(__file__).resolve().parents[1]/'chapters/05-numerical-analysis/code/bisection.py')
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class BisectionTests(unittest.TestCase):
    def test_sqrt_accuracy(self):
        r=m.bisection(lambda x:x*x-2,1,2,1e-6)
        self.assertTrue(r.converged)
        self.assertLessEqual(abs(r.root-math.sqrt(2)),1e-6)
        self.assertLessEqual(r.lower,math.sqrt(2))
        self.assertGreaterEqual(r.upper,math.sqrt(2))
        self.assertEqual(r.halvings,19)

    def test_endpoint_and_midpoint(self):
        self.assertEqual(m.bisection(lambda x:x,0,2).root,0)
        self.assertEqual(m.bisection(lambda x:x-1,0,2).root,1)

    def test_iteration_limit(self):
        self.assertFalse(m.bisection(lambda x:x*x-2,1,2,1e-12,2).converged)

    def test_sign_underflow(self):
        r=m.bisection(lambda x:1e-200*x,-1,1)
        self.assertEqual(r.root,0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            m.bisection(lambda x:x*x, -1,1)
        with self.assertRaises(ValueError):
            m.bisection(lambda x:float('nan'),-1,1)


if __name__ == '__main__':
    unittest.main()
