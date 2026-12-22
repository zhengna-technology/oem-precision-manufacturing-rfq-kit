import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cli"))
from stamping_tonnage import estimate_stamping_tonnage
from strip_utilization import estimate_strip_utilization


class TestStampingTools(unittest.TestCase):
    def test_stamping_tonnage_sus304(self) -> None:
        # 240 mm * 1.5 mm * 480 MPa = 172,800 N = 172.8 kN ~ 17.62 T
        res = estimate_stamping_tonnage("SUS304", cut_perimeter_mm=240.0, thickness_mm=1.5)
        self.assertEqual(res["cutting_force_kn"], 172.8)
        self.assertAlmostEqual(res["cutting_force_metric_tons"], 17.62, places=2)
        self.assertEqual(res["recommended_press_tonnage_metric_tons"], 24.7)
        self.assertIn("25T", res["recommended_press_tier"])

    def test_stamping_tonnage_heavy_630t(self) -> None:
        res = estimate_stamping_tonnage("Q235_A36", cut_perimeter_mm=2200.0, thickness_mm=5.0)
        self.assertGreater(res["recommended_press_tonnage_metric_tons"], 450.0)
        self.assertIn("500T - 630T", res["recommended_press_tier"])

    def test_strip_utilization_copper_2out(self) -> None:
        # 2 parts of 1500 mm^2 each inside 90 mm * 50 mm = 4500 mm^2 -> 2250 gross/part -> 66.67%
        res = estimate_strip_utilization(
            part_area_mm2=1500.0,
            strip_width_mm=90.0,
            pitch_mm=50.0,
            thickness_mm=2.0,
            alloy_code="COPPER_C11000",
            parts_per_pitch=2,
        )
        self.assertAlmostEqual(res["material_utilization_pct"], 66.67, places=2)
        self.assertAlmostEqual(res["skeleton_scrap_pct"], 33.33, places=2)
        self.assertAlmostEqual(res["net_mass_kg_per_1000"], 26.88, places=2)
        self.assertAlmostEqual(res["gross_mass_kg_per_1000"], 40.32, places=2)

    def test_invalid_strip_area_raises(self) -> None:
        with self.assertRaises(ValueError):
            estimate_strip_utilization(5000.0, 50.0, 50.0, 1.0)


if __name__ == "__main__":
    unittest.main()
