import importlib.util
import math
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / 'chapters/01-linear-algebra/code/vector_geometry.py'
spec = importlib.util.spec_from_file_location('vector_geometry', path)
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


class GeometryTests(unittest.TestCase):
    def test_norms(self):
        self.assertEqual(g.norms((3,4)), (7,5,4))

    def test_orthogonality(self):
        x, u = (2,-3), (1,1)
        p = g.projection(x,u)
        self.assertAlmostEqual(p[0], -.5)
        self.assertAlmostEqual(p[1], -.5)
        self.assertAlmostEqual(g.dot(tuple(a-b for a,b in zip(x,p)),u), 0)

    def test_idempotence_and_pythagoras(self):
        x, u = (2,-1,7), (4,3,2)
        p = g.projection(x,u)
        r = tuple(a-b for a,b in zip(x,p))
        for a,b in zip(p,g.projection(p,u)):
            self.assertAlmostEqual(a,b)
        self.assertAlmostEqual(g.dot(x,x),g.dot(p,p)+g.dot(r,r))

    def test_cosine(self):
        self.assertAlmostEqual(g.cosine((1,2),(2,4)),1)
        self.assertAlmostEqual(g.cosine((1,2),(-2,-4)),-1)
        self.assertAlmostEqual(g.cosine((1,0),(0,1)),0)

    def test_input_validation(self):
        for x,u in [((1,), (0,)), ((1,2),(1,)), ((math.inf,), (1,))]:
            with self.assertRaises(ValueError):
                g.projection(x,u)


if __name__ == '__main__':
    unittest.main()
