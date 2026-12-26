import unittest

from lamda.client import Device


class DeviceServerAddressTest(unittest.TestCase):
    def test_ipv4_host(self):
        self.assertEqual(Device("127.0.0.1").server, "127.0.0.1:65000")

    def test_hostname(self):
        self.assertEqual(Device("localhost", port=1234).server, "localhost:1234")

    def test_ipv6_host_is_bracketed(self):
        self.assertEqual(Device("::1").server, "[::1]:65000")
        self.assertEqual(Device("fe80::1%wlan0", port=1234).server, "[fe80::1%wlan0]:1234")

    def test_bracketed_ipv6_host_is_kept(self):
        self.assertEqual(Device("[::1]").server, "[::1]:65000")


if __name__ == "__main__":
    unittest.main()
