import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from lib_geo import Transform2D


class FirstFlowTests(unittest.TestCase):
    def test_known_local_transform_and_inverse(self):
        from math import pi
        change = Transform2D("sensor", "rig", pi / 2, 10, 20)
        result = change.apply((2, 3), source="sensor")
        self.assertAlmostEqual(result[0], 7)
        self.assertAlmostEqual(result[1], 22)
        point = change.inverse().apply(result, source="rig")
        self.assertAlmostEqual(point[0], 2)
        self.assertAlmostEqual(point[1], 3)

    def test_invalid_point_and_source(self):
        change = Transform2D("sensor", "rig", 0, 0, 0)
        with self.assertRaises(ValueError):
            change.apply((1, 2), source="rig")
        with self.assertRaises(ValueError):
            change.apply((float("nan"), 2), source="sensor")
        with self.assertRaises(ValueError):
            Transform2D("same", "same", 0, 0, 0)
