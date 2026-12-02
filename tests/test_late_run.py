import unittest
from datetime import date, datetime
from unittest.mock import Mock
from zoneinfo import ZoneInfo

from maintenance_report import energy_from_month_history, resolve_report_date

TZ = ZoneInfo("America/Bahia")


class LateRunTests(unittest.TestCase):
    def test_after_midnight_uses_previous_day(self):
        self.assertEqual(resolve_report_date(datetime(2026, 11, 25, 1, 28, tzinfo=TZ)), (date(2026, 11, 24), True))

    def test_next_morning_run_uses_previous_day(self):
        self.assertEqual(resolve_report_date(datetime(2026, 12, 1, 7, 5, tzinfo=TZ)), (date(2026, 11, 30), True))

    def test_evening_uses_today(self):
        self.assertEqual(resolve_report_date(datetime(2026, 11, 24, 18, 30, tzinfo=TZ)), (date(2026, 11, 24), False))

    def test_day_and_month_from_history(self):
        client = Mock()
        client.station_month.return_value = {"data": [
            {"date": "2026-11-01", "energy": 30.0, "energyStr": "kWh"},
            {"date": "2026-11-02", "energy": 40.5, "energyStr": "kWh"},
            {"date": "2026-11-03", "energy": 10.0, "energyStr": "kWh"},
        ]}
        self.assertEqual(energy_from_month_history(client, "1", date(2026, 11, 2)), (40.5, 70.5))

    def test_missing_day_raises_instead_of_saving_zero(self):
        client = Mock()
        client.station_month.return_value = {"data": []}
        with self.assertRaises(RuntimeError):
            energy_from_month_history(client, "1", date(2026, 11, 2))


if __name__ == "__main__":
    unittest.main()
