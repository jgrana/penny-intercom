"""Storage health and capacity from the cloud's status strings."""

import unittest

from tests._modules import load_module

api = load_module("hikconnect_api")
UNREPORTED = ",".join(["-1"] * 16)


class DiskOkTests(unittest.TestCase):
    def test_unreported_health_falls_back_to_status(self):
        # Indoor station with an SD card (real values, Dec 2026).
        self.assertTrue(api._disk_ok(UNREPORTED, "0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0", 1))

    def test_explicit_health_wins(self):
        self.assertTrue(api._disk_ok("0,-1", "3,0", 1))
        self.assertFalse(api._disk_ok("2,-1", "0,0", 1))

    def test_bad_status_on_a_present_disk(self):
        self.assertFalse(api._disk_ok(UNREPORTED, "0,1,0", 2))
        self.assertTrue(api._disk_ok(UNREPORTED, "0,0,1", 2))  # slot 3 isn't fitted

    def test_nothing_reported(self):
        self.assertIsNone(api._disk_ok(UNREPORTED, None, 1))
        self.assertIsNone(api._disk_ok(None, "", 1))


class DiskCapacityTests(unittest.TestCase):
    def test_sd_card_in_gb(self):
        self.assertEqual(api._disk_capacity_gb("32," + UNREPORTED, 1), 32)

    def test_recorder_in_mb(self):
        self.assertEqual(api._disk_capacity_gb("5723166,0,-1,-1", 2), 5589)

    def test_unreported(self):
        self.assertIsNone(api._disk_capacity_gb(UNREPORTED, 1))


if __name__ == "__main__":
    unittest.main()
