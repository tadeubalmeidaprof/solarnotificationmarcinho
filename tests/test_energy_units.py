import unittest

from solisdaily import build_message
from utils import energy_kwh


class EnergyUnitTests(unittest.TestCase):
    def test_mwh_is_converted(self):
        self.assertEqual(energy_kwh({"monthEnergy": 1.11, "monthEnergyStr": "MWh"}, "monthEnergy"), 1110.0)

    def test_kwh_and_missing_unit(self):
        self.assertEqual(energy_kwh({"dayEnergy": "44.2", "dayEnergyStr": "kWh"}, "dayEnergy"), 44.2)
        self.assertEqual(energy_kwh({"dayEnergy": 44.2}, "dayEnergy"), 44.2)

    def test_gwh_and_missing_value(self):
        self.assertEqual(energy_kwh({"allEnergy": 0.05, "allEnergyStr": "GWh"}, "allEnergy"), 50000.0)
        self.assertIsNone(energy_kwh({}, "monthEnergy"))

    def test_unknown_unit_raises(self):
        with self.assertRaises(ValueError):
            energy_kwh({"monthEnergy": 1, "monthEnergyStr": "kJ"}, "monthEnergy")

    def test_daily_message_shows_month_in_kwh(self):
        station = {"dayEnergy": 44.2, "dayEnergyStr": "kWh", "monthEnergy": 1.11, "monthEnergyStr": "MWh"}
        message = build_message(station, "29/11/2026 às 18:32")
        self.assertIn("Geração no mês: 1110.00 kWh", message)


if __name__ == "__main__":
    unittest.main()
