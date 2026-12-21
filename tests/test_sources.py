"""Credential boundaries, retry limits and bounded Treasury fallback."""

from io import BytesIO
from pathlib import Path
import os
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from stablecoin_snapshot.model import AuditError, Receipt, SourceError, QUOTE_ENDPOINT
from stablecoin_snapshot.sources import (NoRedirect, live_treasury, load_fixture, load_key,
                                         request_source, MAX_BYTES)


class Response(BytesIO):
    status = 200


class Opener:
    def __init__(self, results):
        self.results = list(results)
        self.requests = []

    def open(self, request, timeout):
        self.requests.append(request)
        result = self.results.pop(0)
        if isinstance(result, Exception):
            raise result
        return Response(result)


class SourceTests(unittest.TestCase):
    def test_environment_precedence_and_no_shell_interpolation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / ".env"
            path.write_text('COINMARKETCAP_API_KEY="synthetic-file-value"\n')
            with patch.dict(os.environ, {"COINMARKETCAP_API_KEY": "synthetic-env-value"}):
                self.assertEqual(load_key(path), "synthetic-env-value")
            with patch.dict(os.environ, {}, clear=True):
                self.assertEqual(load_key(path), "synthetic-file-value")
                path.write_text('COINMARKETCAP_API_KEY=$(touch should-not-exist)\n')
                with self.assertRaises(AuditError):
                    load_key(path)
                self.assertFalse((Path(directory) / "should-not-exist").exists())

    def test_fixture_has_no_credential_or_network_dependency(self):
        with patch.dict(os.environ, {"COINMARKETCAP_API_KEY": "invalid unused key"}), \
             patch("stablecoin_snapshot.sources.load_key", side_effect=AssertionError("Key access")), \
             patch("stablecoin_snapshot.sources.request_source", side_effect=AssertionError("Network access")):
            self.assertEqual(len(load_fixture()[2]), 1)

    def test_credential_is_header_only_and_not_in_public_receipt(self):
        opener = Opener([b'{"status":{"error_code":0}}'])
        receipt = request_source("CoinMarketCap API", QUOTE_ENDPOINT, {"id": "825"},
                                 key="synthetic-test-secret", opener=opener)
        request = opener.requests[0]
        self.assertNotIn("synthetic-test-secret", request.full_url)
        self.assertIn("synthetic-test-secret", dict(request.header_items()).values())
        self.assertNotIn("synthetic-test-secret", str(receipt.public()))
        self.assertEqual(receipt.public()["query_parameters"], {"id": "825"})
        self.assertIsNone(NoRedirect().redirect_request(None, None, 302, "", {}, "https://example.invalid"))

    def test_auth_failure_is_not_retried_or_echoed(self):
        failure = HTTPError(QUOTE_ENDPOINT, 401, "synthetic-test-secret", {}, BytesIO(b"synthetic-test-secret"))
        opener = Opener([failure])
        with self.assertRaises(SourceError) as caught:
            request_source("CoinMarketCap API", QUOTE_ENDPOINT, {}, key="synthetic-test-secret", opener=opener)
        self.assertEqual(len(opener.requests), 1)
        self.assertNotIn("synthetic-test-secret", str(caught.exception))

    def test_transient_retry_is_bounded_and_preserves_attempt_count(self):
        failure = HTTPError(QUOTE_ENDPOINT, 429, "rate limited", {"Retry-After": "1"}, BytesIO())
        opener = Opener([failure, b"ok"])
        sleeps = []
        receipt = request_source("CoinMarketCap API", QUOTE_ENDPOINT, {}, opener=opener, sleep=sleeps.append)
        self.assertEqual((len(opener.requests), receipt.attempts, sleeps), (2, 2, [1.0]))
        opener = Opener([URLError("private diagnostic"), URLError("private diagnostic")])
        with self.assertRaises(SourceError):
            request_source("CoinMarketCap API", QUOTE_ENDPOINT, {}, opener=opener, sleep=lambda _: None)
        self.assertEqual(len(opener.requests), 2)

    def test_long_retry_after_and_large_body_stop(self):
        failure = HTTPError(QUOTE_ENDPOINT, 429, "", {"Retry-After": "3600"}, BytesIO())
        opener = Opener([failure])
        with self.assertRaises(SourceError):
            request_source("CoinMarketCap API", QUOTE_ENDPOINT, {}, opener=opener, sleep=lambda _: None)
        self.assertEqual(len(opener.requests), 1)
        with self.assertRaises(SourceError):
            request_source("CoinMarketCap API", QUOTE_ENDPOINT, {}, opener=Opener([b"x" * (MAX_BYTES + 1)]))

    def test_previous_month_only_when_current_month_has_no_observation(self):
        clock, _, receipts = load_fixture()
        months = []
        empty = b'<feed xmlns="http://www.w3.org/2005/Atom" />'

        def fetch(source, endpoint, params):
            months.append(params["field_tdr_date_value_month"])
            body = empty if len(months) == 1 else receipts[0].body
            return Receipt(source, endpoint, body, None, "2026-01-05T12:00:00Z")

        result = live_treasury(clock, fetch=fetch)
        self.assertEqual(months, ["202601", "202512"])
        self.assertEqual(len(result), 2)


if __name__ == "__main__":
    unittest.main()
