import importlib.util
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / 'chapters/03-probability-statistics/code/bayes_base_rates.py'
spec = importlib.util.spec_from_file_location('bayes_base_rates', path)
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)


class BayesTests(unittest.TestCase):
    def test_frequency_example(self):
        self.assertAlmostEqual(b.posterior_defect(.1,.9,.95), 2/3)
        self.assertAlmostEqual(b.posterior_defect(.1,.9,.95,False), 10/865)
        for actual, expected in zip(b.expected_counts(1000,.1,.9,.95),(90,45,10,855)):
            self.assertAlmostEqual(actual, expected)

    def test_low_prevalence(self):
        self.assertAlmostEqual(b.posterior_defect(.01,.9,.95), 2/13)

    def test_uninformative_classifier(self):
        for p in (.03,.2,.9):
            self.assertAlmostEqual(b.posterior_defect(p,.5,.5),p)
            self.assertAlmostEqual(b.posterior_defect(p,.5,.5,False),p)

    def test_total_probability(self):
        p,s,t = .23,.84,.91
        flag = s*p+(1-t)*(1-p)
        self.assertAlmostEqual(flag*b.posterior_defect(p,s,t)+(1-flag)*b.posterior_defect(p,s,t,False),p)

    def test_validation(self):
        for inputs in [(-.1,.9,.9),(.1,2,.9),(.1,.9,float('nan')),(0,1,1)]:
            with self.assertRaises(ValueError):
                b.posterior_defect(*inputs)


if __name__ == '__main__':
    unittest.main()
