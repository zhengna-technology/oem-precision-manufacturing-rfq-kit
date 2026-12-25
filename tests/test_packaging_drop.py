import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cli"))
from packaging_drop_test import estimate_export_packaging_test


class TestPackagingDropTest(unittest.TestCase):
    def test_light_carton_76cm(self):
        res = estimate_export_packaging_test(gross_weight_kg=7.5, stack_tiers=5, environment_factor=1.35)
        self.assertEqual(res["drop_height_cm"], 76.2)
        self.assertEqual(res["drop_height_in"], 30)
        self.assertAlmostEqual(res["static_compression_load_kg"], 40.5, places=1)
        self.assertEqual(len(res["ten_point_sequence"]), 10)

    def test_medium_carton_60cm(self):
        res = estimate_export_packaging_test(gross_weight_kg=12.0, stack_tiers=4, environment_factor=1.10)
        self.assertEqual(res["drop_height_cm"], 60.9)
        self.assertAlmostEqual(res["static_compression_load_kg"], 39.6, places=1)

    def test_heavy_carton_20cm(self):
        res = estimate_export_packaging_test(gross_weight_kg=40.0, stack_tiers=3, environment_factor=1.25)
        self.assertEqual(res["drop_height_cm"], 20.3)

    def test_out_of_range_weight(self):
        with self.assertRaises(ValueError):
            estimate_export_packaging_test(gross_weight_kg=0.1)


if __name__ == "__main__":
    unittest.main()
