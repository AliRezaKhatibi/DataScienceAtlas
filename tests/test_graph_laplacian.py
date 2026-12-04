import importlib.util
import unittest
from pathlib import Path

spec=importlib.util.spec_from_file_location('graph_laplacian',Path(__file__).resolve().parents[1]/'chapters/12-graph-science/code/graph_laplacian.py')
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class GraphTests(unittest.TestCase):
    def test_degree_and_symmetry(self):
        L=m.laplacian(8,m.example())
        self.assertEqual([L[i][i] for i in range(8)],[2,2,2,2.25,2.25,2,2,2])
        self.assertEqual([sum(row) for row in L],[0]*8)
        self.assertTrue(all(L[i][j]==L[j][i] for i in range(8) for j in range(8)))

    def test_quadratic_identity(self):
        x=[0,1,-2,3,2,-1,5,4]
        L=m.laplacian(8,m.example())
        q=sum(x[i]*L[i][j]*x[j] for i in range(8) for j in range(8))
        self.assertAlmostEqual(q,m.energy(8,m.example(),x))
        self.assertGreaterEqual(q,0)

    def test_cut_and_nullspace(self):
        indicator=[1,1,1,1,0,0,0,0]
        self.assertEqual(m.energy(8,m.example(),indicator),.25)
        self.assertEqual(m.energy(8,m.example()[:-1],indicator),0)
        self.assertEqual(m.energy(8,m.example(),[4]*8),0)

    def test_isolated_node(self):
        self.assertEqual(m.laplacian(9,m.example())[-1],[0]*9)

    def test_edge_validation(self):
        for e in [[(0,0,1)],[(0,1,-1)],[(0,1,1),(1,0,2)]]:
            with self.assertRaises(ValueError):
                m.laplacian(2,e)


if __name__=='__main__':
    unittest.main()
