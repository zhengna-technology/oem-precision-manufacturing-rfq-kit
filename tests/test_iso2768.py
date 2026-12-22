import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cli"))
from iso2768_lookup import lookup_iso2768


class TestIso2768Lookup(unittest.TestCase):
    def test_medium_k_25mm(self) -> None:
        res = lookup_iso2768(25.0, "m", "K")
        self.assertEqual(res["callout"], "ISO 2768-mK")
        self.assertEqual(res["linear_deviation_mm"], 0.20)
        self.assertEqual(res["acceptable_range_mm"], [24.80, 25.20])
        self.assertEqual(res["external_radius_chamfer_mm"], 1.00)
        self.assertEqual(res["straightness_flatness_mm"], 0.10)
        self.assertEqual(res["perpendicularity_mm"], 0.40)
        self.assertEqual(res["symmetry_mm"], 0.60)
        self.assertEqual(res["circular_runout_mm"], 0.20)

    def test_fine_h_2mm_and_undefined_bands(self) -> None:
        res_v = lookup_iso2768(2.0, "v", "L")
        self.assertIsNone(res_v["linear_deviation_mm"])
        res_f_large = lookup_iso2768(2500.0, "f", "H")
        self.assertIsNone(res_f_large["linear_deviation_mm"])
        res_fh = lookup_iso2768(85.0, "f", "H")
        self.assertEqual(res_fh["linear_deviation_mm"], 0.15)
        self.assertEqual(res_fh["straightness_flatness_mm"], 0.10)

    def test_out_of_range_raises(self) -> None:
        with self.assertRaises(ValueError):
            lookup_iso2768(0.2, "m", "K")


if __name__ == "__main__":
    unittest.main()
