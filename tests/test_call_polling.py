"""Only intercoms are polled for call status.

The cloud takes about 12 s to answer a call-status request for a device that
takes no calls (a building recorder), and the poll asks devices one by one, so
polling it delayed every ring by up to that long.
"""

import unittest

from tests._modules import load_module

api = load_module("hikconnect_api")


class CallDevicesTests(unittest.TestCase):
    def test_only_devices_with_locks(self):
        station = api.HikDevice("Q1", "Front door", "192.168.0.187", "indoor", locks={1: 1})
        recorder = api.HikDevice("F1", "Cameras", "10.1.10.90", "nvr")
        self.assertEqual(api.call_devices([recorder, station]), [station])

    def test_none_when_no_intercom(self):
        self.assertEqual(api.call_devices([api.HikDevice("F1", "Cameras", None, "nvr")]), [])


if __name__ == "__main__":
    unittest.main()
