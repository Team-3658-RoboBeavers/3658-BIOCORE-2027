import base64
import hashlib
import hmac
import pathlib
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import onshape_client as oc  # noqa: E402

DID, WID, EID = "a" * 24, "b" * 24, "c" * 24


class OnshapeClient(unittest.TestCase):
    def test_parse_url(self):
        p = oc.parse_url(f"https://cad.onshape.com/documents/{DID}/w/{WID}/e/{EID}")
        self.assertEqual(p, {"did": DID, "wvm": "w", "wvmid": WID, "eid": EID})
        with self.assertRaises(oc.OnshapeError):
            oc.parse_url("https://example.com/not-onshape")

    def test_signature_follows_documented_string(self):
        url = "https://cad.onshape.com/api/v17/documents?q=Gusset&limit=5"
        got = oc.sign("GET", url, "NONCE123", "Mon, 11 Apr 2016 20:08:56 GMT", "application/json", "ACC", "SEC")
        # Documented order: method, nonce, date, content type, path, query; newline after each; lowercased
        msg = "get\nnonce123\nmon, 11 apr 2016 20:08:56 gmt\napplication/json\n/api/v17/documents\nq=gusset&limit=5\n"
        want = "On ACC:HmacSHA256:" + base64.b64encode(hmac.new(b"SEC", msg.encode(), hashlib.sha256).digest()).decode()
        self.assertEqual(got, want)

    def test_signature_with_no_query_uses_empty_string(self):
        got = oc.sign("GET", "https://cad.onshape.com/api/v17/users/sessioninfo", "N", "D", "application/json", "A", "S")
        msg = "get\nn\nd\napplication/json\n/api/v17/users/sessioninfo\n\n"
        self.assertTrue(got.endswith(base64.b64encode(hmac.new(b"S", msg.encode(), hashlib.sha256).digest()).decode()))

    def test_nonce_meets_documented_rules(self):
        n = oc._nonce()
        self.assertGreaterEqual(len(n), 16)
        self.assertTrue(n.isalnum())
        self.assertNotEqual(n, oc._nonce())

    def test_missing_keys_error_does_not_leak(self):
        with mock.patch.dict(oc.os.environ, {}, clear=True), mock.patch.object(oc, "_key", return_value=None):
            with self.assertRaises(oc.OnshapeError) as cm:
                oc.load_keys()
        self.assertIn("not set", str(cm.exception))

    def test_only_get_is_possible(self):
        self.assertFalse(any(hasattr(oc, n) for n in ("post", "delete", "put")))


if __name__ == "__main__":
    unittest.main()
