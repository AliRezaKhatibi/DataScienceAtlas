import importlib.util
import unittest
from pathlib import Path

spec=importlib.util.spec_from_file_location('walk_forward',Path(__file__).resolve().parents[1]/'chapters/13-time-series/code/walk_forward.py')
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class WalkForwardTests(unittest.TestCase):
    def test_exact_folds(self):
        self.assertEqual(m.splits(12,4,2,1,2),[(0,4,5,7),(0,6,7,9),(0,8,9,11)])

    def test_rolling(self):
        self.assertEqual(m.splits(12,4,2,1,2,3),[(1,4,5,7),(3,6,7,9),(5,8,9,11)])

    def test_baseline(self):
        self.assertEqual(m.persistence_mae(range(12),m.splits(12,4,2,1,2)),2.5)
        self.assertEqual(m.persistence_mae([4]*12,m.splits(12,4,2,1,2)),0)

    def test_no_future_dependence(self):
        fold=m.splits(6,3,2,1)[0]
        self.assertEqual(m.persistence_mae([0,1,2,99,4,5],[fold]),2.5)

    def test_validation(self):
        with self.assertRaises(ValueError):
            m.splits(12,3,2,-1)
        with self.assertRaises(ValueError):
            m.persistence_mae([1,2,3],[(0,2,1,3)])
        with self.assertRaises(ValueError):
            m.persistence_mae([1,2,3],[])


if __name__=='__main__':
    unittest.main()
