import unittest
import cosine as m

class T(unittest.TestCase):
    def test_same(self):
        self.assertAlmostEqual(m.cosine([1.0, 0.0], [2.0, 0.0]), 1.0)

    def test_orthogonal(self):
        self.assertAlmostEqual(m.cosine([1.0, 0.0], [0.0, 1.0]), 0.0)

    def test_zero(self):
        with self.assertRaises(ValueError):
            m.cosine([0.0, 0.0], [1.0, 0.0])


    def test_distance(self):
        self.assertAlmostEqual(m.cosine_distance([1.0, 0.0], [0.0, 1.0]), 1.0)

if __name__ == "__main__":
    unittest.main()
