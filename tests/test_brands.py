"""Rebranded clouds need their own identity headers on every cloud request."""

import unittest

from tests._modules import load_module

brands = load_module("brands")
api = load_module("hikconnect_api")


class BrandHeaderTests(unittest.TestCase):
    def test_hik_connect_is_unchanged(self):
        for url in ("https://api.hik-connect.com", "https://apiieu.hik-connect.com"):
            self.assertEqual(brands.brand_headers(url), {"clientType": "55"})

    def test_lts_hosts(self):
        for url in ("https://api.ltspartnerconnect.com", "https://apiius.ltspartnerconnect.com/"):
            headers = brands.brand_headers(url)
            self.assertEqual((headers["clientType"], headers["customno"]), ("522", "3000022"))

    def test_lookalike_host_is_not_lts(self):
        self.assertEqual(
            brands.brand_headers("https://evil-ltspartnerconnect.com"), {"clientType": "55"}
        )

    def test_only_other_brands_are_rebranded(self):
        self.assertTrue(brands.is_rebranded("https://apiius.ltspartnerconnect.com"))
        self.assertFalse(brands.is_rebranded("https://api.hik-connect.com"))

    def test_client_sends_brand(self):
        lts = api.HikConnectClient("a", "p", "https://api.ltspartnerconnect.com/")
        self.assertEqual(lts._session.headers["customno"], "3000022")
        self.assertEqual(lts._session.headers["clientType"], "522")
        self.assertEqual(lts._client_type, "522")
        hik = api.HikConnectClient("a", "p")
        self.assertEqual(hik._session.headers["clientType"], "55")
        self.assertNotIn("customno", hik._session.headers)


if __name__ == "__main__":
    unittest.main()
