import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "human-joint-deformation" / "scripts"))
import joint_probe as jp


class ProbeTests(unittest.TestCase):
    points = [(0, 0, 0), (2, 0, 0), (2, 1, 0), (0, 1, 0)]
    faces = [(0, 1, 2, 3)]

    def test_planar_and_reversed(self):
        for face in [self.faces[0], self.faces[0][::-1]]:
            self.assertEqual(jp.face_metrics(self.points, [face])[0],
                             {"degenerate": False, "folded": False, "edge_ratio": 2.0})

    def test_fold_is_scale_independent(self):
        for size in (0.001, 1, 1000):
            points = [(0, 0, 0), (2*size, 0, 0), (0.4*size, 0.2*size, 0), (0, size, 0)]
            self.assertTrue(jp.face_metrics(points, self.faces)[0]["folded"])

    def test_intermediate_buckle_and_return(self):
        def flag(x, y):
            points = list(self.points)
            points[2] = (x, y, 0)
            return jp.face_metrics(points, self.faces)[0]["folded"]
        self.assertEqual([flag(*p) for p in [(2, 1), (0.4, 0.2), (1.8, 0.8), (2, 1)]],
                         [False, True, False, False])

    def test_region_and_face_ids(self):
        faces = [(0, 1, 2), (0, 2, 3)]
        self.assertEqual(list(jp.face_metrics(self.points, faces, [3])), [1])
        self.assertFalse(jp.face_metrics(self.points, faces)[0]["degenerate"])

    def test_collapsed_edge(self):
        result = jp.face_metrics(self.points, [(0, 1, 1, 2)])[0]
        self.assertTrue(result["degenerate"])
        self.assertIsNone(result["edge_ratio"])

    def test_invalid_input(self):
        with self.assertRaises(IndexError):
            jp.face_metrics(self.points, [(-1, 1, 2)])
        with self.assertRaises(ValueError):
            jp.face_metrics([(0, 0, float("nan"))] + self.points[1:], self.faces)
        with self.assertRaises(ValueError):
            jp.bone_deviation(self.points, self.points[1:])

    def test_corresponding_points(self):
        distances = jp.bone_deviation([(0, 0, 0)]*10, [(i, 0, 0) for i in range(10)])
        self.assertEqual(distances, {"count": 10, "median": 4.5, "p90": 8.0})


if __name__ == "__main__":
    unittest.main()
