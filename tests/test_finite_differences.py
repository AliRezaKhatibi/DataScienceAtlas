import importlib.util
import unittest
from pathlib import Path

spec=importlib.util.spec_from_file_location('finite_differences',Path(__file__).resolve().parents[1]/'chapters/02-calculus-analysis/code/finite_differences.py')
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class DerivativeTests(unittest.TestCase):
    def test_exact_cubic_example(self):
        for h in (.1,.01,.001):
            self.assertAlmostEqual(m.forward(lambda x:x**3,1,h),3+3*h+h*h)
            self.assertAlmostEqual(m.centered(lambda x:x**3,1,h),3+h*h)

    def test_quadratic(self):
        for x in (-2,0,3):
            self.assertAlmostEqual(m.centered(lambda t:t*t,x,.01),2*x)

    def test_order(self):
        errors=[abs(m.centered(lambda x:x**3,1,h)-3) for h in (.1,.01)]
        self.assertAlmostEqual(errors[0]/errors[1],100,places=5)

    def test_invalid_steps(self):
        for h in (0,-1,float('nan'),1e-300):
            with self.assertRaises(ValueError):
                m.centered(lambda x:x,1,h)

    def test_nondifferentiability_example(self):
        self.assertEqual(m.centered(abs,0,.1),0)
        self.assertEqual(m.forward(abs,0,.1),1)


if __name__=='__main__':
    unittest.main()
