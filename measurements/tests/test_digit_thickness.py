import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from digit_thickness import compare


class DigitTests(unittest.TestCase):
    rest = [((0, 1, z), (0, -1, z)) for z in range(5)]

    def test_slide_does_not_mask_collapse(self):
        posed = self.rest.copy()
        posed[2] = ((0, .5, 3), (0, -.5, 1))
        result = compare(self.rest, posed)
        self.assertEqual(result["thinnest"], dict(index=2, rest=2, posed=1, ratio=.5))
        self.assertEqual([s["ratio"] for s in result["sections"]], [1, .5, 1])

    def test_rotated_translated_and_reversed_pairs(self):
        posed = [((z+3, 2, -1), (z+3, 2, 1)) for z in range(5)]
        self.assertEqual(compare(self.rest, posed)["thinnest"]["ratio"], 1)

    def test_zero_in_pose(self):
        posed = self.rest.copy()
        posed[3] = ((0, 0, 3), (0, 0, 3))
        self.assertEqual(compare(self.rest, posed)["thinnest"]["ratio"], 0)
        with self.assertRaises(ValueError):
            compare(posed, self.rest)

    def test_invalid_sections(self):
        for a, b in [(self.rest, self.rest[1:]), (self.rest[:2], self.rest[:2]),
                     (self.rest, [self.rest[0]] * 5),
                     (self.rest, [((0, float("nan"), 0), (0, 0, 0))] + self.rest[1:])]:
            with self.assertRaises(ValueError):
                compare(a, b)


if __name__ == "__main__":
    unittest.main()
