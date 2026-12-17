import unittest

import app as app_module
from shortener import URLShortener, encode_base62


class TestEncodeBase62(unittest.TestCase):

    def test_known_values(self):
        self.assertEqual(encode_base62(0), "0")
        self.assertEqual(encode_base62(1), "1")
        self.assertEqual(encode_base62(61), "Z")
        self.assertEqual(encode_base62(62), "10")
        self.assertEqual(encode_base62(1000000), "4c92")


class TestURLShortener(unittest.TestCase):

    def setUp(self):
        self.s = URLShortener()     # fresh shortener before every test

    def test_shorten_and_resolve(self):
        code = self.s.shorten("https://example.com")
        self.assertEqual(self.s.resolve(code), "https://example.com")

    def test_same_url_gets_same_code(self):
        self.assertEqual(self.s.shorten("https://example.com"),
                         self.s.shorten("https://example.com"))

    def test_different_urls_get_different_codes(self):
        self.assertNotEqual(self.s.shorten("https://a.com"),
                            self.s.shorten("https://b.com"))

    def test_invalid_url_raises_error(self):
        with self.assertRaises(ValueError):
            self.s.shorten("hello")

    def test_unknown_code_returns_none(self):
        self.assertIsNone(self.s.resolve("zzz"))
        self.assertIsNone(self.s.stats("zzz"))

    def test_clicks_are_counted(self):
        code = self.s.shorten("https://example.com")
        self.s.resolve(code)
        self.s.resolve(code)
        self.assertEqual(self.s.stats(code)["clicks"], 2)


class TestAPI(unittest.TestCase):

    def setUp(self):
        app_module.shortener = URLShortener()   # fresh, empty store each test
        self.client = app_module.app.test_client()

    def test_shorten_returns_201_and_code(self):
        res = self.client.post("/shorten", json={"url": "https://example.com"})
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.get_json()["code"], "1")

    def test_shorten_without_url_returns_400(self):
        res = self.client.post("/shorten", json={})
        self.assertEqual(res.status_code, 400)

    def test_shorten_invalid_url_returns_400(self):
        res = self.client.post("/shorten", json={"url": "hello"})
        self.assertEqual(res.status_code, 400)

    def test_short_link_redirects(self):
        self.client.post("/shorten", json={"url": "https://example.com"})
        res = self.client.get("/1")
        self.assertEqual(res.status_code, 302)
        self.assertEqual(res.headers["Location"], "https://example.com")

    def test_unknown_code_returns_404(self):
        self.assertEqual(self.client.get("/zzz").status_code, 404)

    def test_stats_counts_clicks(self):
        self.client.post("/shorten", json={"url": "https://example.com"})
        self.client.get("/1")
        res = self.client.get("/stats/1")
        self.assertEqual(res.get_json()["clicks"], 1)


if __name__ == "__main__":
    unittest.main()