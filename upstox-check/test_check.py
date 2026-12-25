"""Offline tests. All numbers here are structural test sentinels, never market observations."""
import contextlib
import io
import ssl
import sys
import tempfile
import unittest
import warnings
from decimal import Decimal
from pathlib import Path
from unittest.mock import Mock, patch

import check


S = check.SAMPLES[0]
TEST_INPUT = "offline-placeholder"


def fixture(day):
    return [day + "T00:00:00+05:30", 12, 14, 10, 13, 12345, 0]


def response(*rows):
    return {"status": "success", "data": {"candles": list(rows)}}


def sample_response(sample, _):
    return 200, response(*(fixture(d) for d in sample.expected))


class Offline(unittest.TestCase):
    def setUp(self):
        for target in ("socket.socket.connect", "socket.getaddrinfo"):
            guard = patch(target, side_effect=AssertionError("Network forbidden"))
            guard.start()
            self.addCleanup(guard.stop)

    def test_dates_and_order(self):
        first = fixture(S.first)
        first[0] = "2024-07-04T18:30:00Z"
        self.assertEqual(set(check.parse(S, response(fixture(S.last), first))), set(S.expected))
        self.assertEqual(check.parse(S, response()), {})

    def test_invalid_contract(self):
        row = fixture(S.first)
        for invalid in [response(row, row), response(fixture("2024-07-09")),
                        response(row[:-1]), response(["2024-07-05T00:00:00"] + row[1:]),
                        response(None), response("invalid"), {"status": "error"},
                        {"status": "success", "data": {"candles": {}}}]:
            with self.assertRaises(ValueError):
                check.parse(S, invalid)

    def test_bar_invariants(self):
        for index, bad in [(1, 15), (2, 11), (3, 0), (4, 9), (5, -1),
                           (5, Decimal("0.5")), (5, False), (5, 0), (1, "12"),
                           (2, Decimal("NaN")), (1, Decimal("Infinity"))]:
            row = fixture(S.first)
            row[index] = bad
            with self.assertRaises(ValueError):
                check.parse(S, response(row))

    def test_exact_adjustment_diagnostics(self):
        observed = (12, 14, 10, 13, 5)
        for k, scale in [(1, "raw-match"), (2, "half-scale"), (5, "one-fifth-scale")]:
            raw = tuple(v*k for v in observed[:4]) + (5,)
            self.assertEqual(check.compare(observed, raw), f"OHLC={scale}, volume=match")
        self.assertEqual(check.compare(observed, (12, 14, 10, 12, 3)),
                         "OHLC=different, volume=different")

    def test_volume_factors_independent_of_prices(self):
        for price, scale in [(1, "raw-match"), (2, "half-scale"), (5, "one-fifth-scale")]:
            raw = tuple(n * price for n in (12, 14, 10, 13)) + (Decimal("7.0"),)
            for vol, label in [(7, "match"), (14, "2x-NSE"), (35, "5x-NSE"),
                               (13, "different"), (15, "different"), (34, "different")]:
                self.assertEqual(check.compare((12, 14, 10, 13, vol), raw),
                                 f"OHLC={scale}, volume={label}")

    def test_scaled_bonus_still_requires_review(self):
        def scaled(sample, token):
            status, data = sample_response(sample, token)
            row = data["data"]["candles"][0]
            row[1:5] = [Decimal(v)/2 for v in row[1:5]]
            row[5] *= 2
            return status, data
        with tempfile.TemporaryDirectory() as folder:
            for day in (25, 28):
                (Path(folder)/f"{day}.csv").write_text(self.bonus_file(day))
            code, out, calls, prompts = self.run_cli(scaled, "--reference-dir", folder,
                                                     "--bonus-only")
            self.assertEqual((code, calls, prompts), (1, 1, 1))
            self.assertIn("half-scale, volume=2x-NSE REVIEW", out)
            self.assertIn("Direct exact OHLCV reference matches: 1/2", out)

    def test_split_grids(self):
        raw = (Decimal("10.10"), 15, 5, Decimal("10.05"), 1)
        out = check.split_diagnostic((2, 3, 1, 2, 5), raw)
        self.assertIn("differences: OC", out)
        self.assertIn("<= 2 paise", out)
        self.assertTrue(out.endswith("5,10"))
        self.assertTrue(check.split_diagnostic((2, 3, 1, 1, 5), raw).endswith("none"))
        self.assertTrue(check.split_diagnostic((Decimal("2.01"), 3, 1, 2, 5), raw).endswith("none"))

    def test_split_scope(self):
        refs = {k: (60, 70, 50, 65, 2469) for k in check.SPLIT_LOOKUPS.values()}
        args = ("--splits-only", "--reference-dir", "unused")
        with patch("check.references", return_value=refs):
            self.assertEqual(self.run_cli(None, *args)[2:], (0, 0))
            for s in check.SPLIT_SAMPLES:
                refs[s.isin, s.last] = tuple(fixture(s.last)[1:6])
            def both(s, token):
                return 200, response(fixture(s.first), fixture(s.last))
            code, out, calls, prompts = self.run_cli(both, *args)
            self.assertEqual((code, calls, prompts), (1, 2, 1))
            self.assertIn("Unobserved: 0", out)
            self.assertEqual(out.count("One-fifth differences: none"), 2)
            self.assertIn("Replacement exact OHLCV reference matches: 0/2", out)
            self.assertIn("Direct exact OHLCV reference matches: 2/2", out)

    def test_dividend_patterns(self):
        for s in check.DIVIDENDS:
            amount, boundary = check.DIVIDEND_EVENTS[s.name]
            raw = {(s.isin, d): (99, 110, 90, 100, 1000) for d in check.OCTOBER}
            self.assertEqual(check.dividend_check(s, raw, raw), "raw exact")
            for label in ["subtract-cash", "proportional"]:
                seen = dict(raw)
                for k in raw:
                    if k[1] < boundary:
                        seen[k] = tuple(x-amount if label == "subtract-cash" else
                                        x*(1-amount/100) for x in raw[k][:4]) + (1000,)
                self.assertIn(label+" exact", check.dividend_check(s, seen, raw))
                seen[s.isin, boundary] = (99, 110, 90, 101, 1000)
                self.assertIn("unexplained", check.dividend_check(s, seen, raw))
                del seen[s.isin, boundary]
                self.assertIn("incomplete", check.dividend_check(s, seen, raw))

    def test_dividend_rounded(self):
        s = check.DIVIDENDS[1]
        raw = {(s.isin, d): (99, 110, 90, 100, 1000) for d in check.OCTOBER}
        seen = dict(raw)
        for d in check.OCTOBER[:2]:
            seen[s.isin, d] = tuple(map(Decimal, ["98.51","109.45","89.55","99.50","1000"]))
        self.assertIn("proportional compatible paise grids 1", check.dividend_check(s, seen, raw))

    def test_dividend_scope(self):
        args = ("--reference-dir", "unused", "--dividends-only")
        refs = {(s.isin, d): (99, 110, 90, 100, 1000) for s in check.DIVIDENDS for d in s.expected}
        def raw_response(s, token):
            return 200, response(*([fixture(d)[0], *refs[s.isin, d], 0] for d in s.expected))
        with patch("check.references", return_value=refs):
            self.assertEqual(self.run_cli(None, *args, "--offline")[2:], (0, 0))
            code, out, calls, prompts = self.run_cli(raw_response, *args)
            self.assertEqual((code, calls, prompts), (0, 2, 1))
            self.assertIn("6/6", out)
            self.assertEqual(out.count("price pattern: raw exact"), 2)
            refs.popitem()
            self.assertEqual(self.run_cli(None, *args)[2:], (0, 0))

    def test_transport_scope(self):
        with patch("check.http.client.HTTPSConnection") as client:
            conn = client.return_value
            reply = conn.getresponse.return_value
            reply.status = 200
            reply.headers.get_content_type.return_value = "application/json"
            reply.read.return_value = b'{"status":"success","data":{"candles":[]}}'
            for s in check.SAMPLES:
                self.assertEqual(check.fetch(s, TEST_INPUT), (200, response()))
                self.assertEqual(client.call_args.args, ("api.upstox.com",))
                tls = client.call_args.kwargs["context"]
                self.assertEqual(tls.verify_mode, ssl.CERT_REQUIRED)
                self.assertTrue(tls.check_hostname)
                method, path = conn.request.call_args.args
                self.assertEqual(method, "GET")
                self.assertRegex(path, r"^/v3/historical-candle/NSE_EQ%7CINE[A-Z0-9]{9}/days/1/")
                self.assertTrue(path.endswith(s.last + "/" + s.first))
                self.assertNotIn(TEST_INPUT, path)
                self.assertEqual(conn.request.call_args.kwargs["headers"]["Authorization"],
                                 "Bearer " + TEST_INPUT)
            self.assertEqual(conn.close.call_count, 12)
            with self.assertRaises(check.Stop):
                check.fetch(check.Sample("x", "x", "x", "x", ()), TEST_INPUT)
            self.assertEqual(client.call_count, 12)

    def test_no_redirect_retries_or_unexpected_body(self):
        for status in [301, 302, 307, 308, 401, 403, 429, 500, 503, 400, 404, 422]:
            with patch("check.http.client.HTTPSConnection") as client:
                conn = client.return_value
                reply = conn.getresponse.return_value
                reply.status = status
                if status in (400, 404, 422):
                    self.assertEqual(check.fetch(S, TEST_INPUT), (status, ()))
                else:
                    with self.assertRaises(check.Stop):
                        check.fetch(S, TEST_INPUT)
                conn.request.assert_called_once()
                reply.read.assert_not_called()
                conn.close.assert_called_once()

    def test_provider_error_redaction(self):
        with patch("check.http.client.HTTPSConnection") as client:
            reply = client.return_value.getresponse.return_value
            reply.status = 400
            reply.headers.get_content_type.return_value = "application/json"
            reply.read.return_value = (
                b'{"errors":[{"errorCode":"UDAPI100011","message":"offline-placeholder"},'
                b'{"error_code":"UDAPI100011"},{"errorCode":"UDAPI9999"},'
                b'{"errorCode":"UDAPI100011 offline-placeholder"},{"errorCode":[]},null]}')
            result = check.fetch(S, TEST_INPUT)
            self.assertEqual(result, (400, ("UDAPI100011",)))
            reply.read.assert_called_once_with(check.LIMIT + 1)
            code, output, _, _ = self.run_cli(lambda *_: result)
            self.assertEqual(code, 1)
            self.assertIn("UDAPI100011 (unrecognized instrument key)", output)
            self.assertNotIn("UDAPI9999", output)

    def test_unusable_error_bodies(self):
        reply = Mock()
        reply.headers.get_content_type.return_value = "application/json"
        for body in (b"", b"not JSON", b"{}", b'{"errors":{}}', b"[]",
                     b'{"errors":[{"errorCode":"UDAPI1021"}]}' + b" " * check.LIMIT):
            reply.read.return_value = body
            self.assertEqual(check.known_errors(reply), ())

    def test_payload_limits(self):
        with patch("check.http.client.HTTPSConnection") as client:
            reply = client.return_value.getresponse.return_value
            reply.status = 200
            reply.headers.get_content_type.return_value = "text/html"
            with self.assertRaises(check.Stop):
                check.fetch(S, TEST_INPUT)
            reply.headers.get_content_type.return_value = "application/json"
            for body, exception in [(b"x" * (check.LIMIT+1), check.Stop),
                                    (b"NaN", ValueError), (b"{", ValueError)]:
                reply.read.return_value = body
                with self.assertRaises(exception):
                    check.fetch(S, TEST_INPUT)

    def test_private_input(self):
        with patch("check.sys.stdin") as terminal, patch("check.getpass.getpass") as prompt:
            terminal.isatty.return_value = False
            with self.assertRaises(check.Stop):
                check.private_token()
            prompt.assert_not_called()
            terminal.isatty.return_value = True
            for value in ["", "a\r\nb", "a b", "x"*8193]:
                prompt.return_value = value
                with self.assertRaises(check.Stop):
                    check.private_token()
            prompt.return_value = TEST_INPUT
            self.assertEqual(check.private_token(), TEST_INPUT)
            prompt.side_effect = lambda _: warnings.warn("echo", check.getpass.GetPassWarning)
            with self.assertRaises(check.Stop):
                check.private_token()

    def run_cli(self, fetch, *args):
        output = io.StringIO()
        with patch.object(sys, "argv", ["check.py", *args]), \
                patch("check.private_token", return_value=TEST_INPUT) as prompt, \
                patch("check.fetch", side_effect=fetch) as calls, patch("check.time.sleep"), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = check.main()
        text = output.getvalue()
        self.assertNotIn(TEST_INPUT, text)
        self.assertNotIn("12345", text)
        return code, text, calls.call_count, prompt.call_count

    def test_scope_preview(self):
        code, _, calls, prompts = self.run_cli(None, "--list")
        self.assertEqual((code, calls, prompts), (0, 0, 0))

    def test_clean_and_redacted(self):
        code, output, calls, prompts = self.run_cli(sample_response)
        self.assertEqual((code, calls, prompts), (0, 12, 1))
        self.assertIn("19/19", output)
        self.assertIn("Direct exact OHLCV reference matches: not tested", output)

    def test_first_run_date_pattern(self):
        def first_run(sample, token):
            if "old key" in sample.name or "suspension" in sample.name:
                return 400, ()
            status, data = sample_response(sample, token)
            if "new key" in sample.name:
                data["data"]["candles"].append(fixture(sample.first))
            return status, data
        code, output, calls, prompts = self.run_cli(first_run)
        self.assertEqual((code, calls, prompts), (1, 12, 1))
        self.assertIn("13/19", output)
        self.assertIn("replacement keys only: 2. Unobserved: 4.", output)
        self.assertEqual(output.count("candidate only"), 2)
        self.assertEqual(output.count("not tested"), 2)
        self.assertEqual(output.count("HTTP 400"), 4)
        self.assertEqual(output.count("structure OK"), 6)

    def test_separate_split_reference_and_no_double_count(self):
        def split(sample, token):
            status, data = sample_response(sample, token)
            if sample.name == "ADANIPOWER new key":
                row = fixture(sample.first)
                row[1:5] = [Decimal(n) / 5 for n in row[1:5]]
                data["data"]["candles"].append(row)
            return status, data
        key = ("INE814H01011", "2025-09-19")
        with patch("check.references", return_value={key: tuple(fixture(key[1])[1:6])}):
            code, output, _, _ = self.run_cli(split)
        self.assertEqual(code, 1)
        self.assertIn("19/19", output)
        self.assertIn("replacement keys only: 0. Unobserved: 0.", output)
        self.assertIn("Direct exact OHLCV reference matches: 1/1", output)
        self.assertIn("Replacement exact OHLCV reference matches: 0/1", output)
        self.assertIn("one-fifth-scale", output)
        self.assertIn("different values across old and new keys", output)

    def test_transport_exception_is_private(self):
        code, _, calls, _ = self.run_cli(OSError(TEST_INPUT))
        self.assertEqual((code, calls), (2, 1))

    def test_fourth_request_failure_is_isolated(self):
        for failure, reason in [(TimeoutError, "HTTPS timeout"),
                                (ConnectionResetError, "connection interrupted"),
                                (check.InvalidResponse, "invalid JSON")]:
            visited = []
            def interrupted(sample, token):
                visited.append(sample)
                if sample == check.SAMPLES[3]:
                    raise failure(TEST_INPUT)
                return sample_response(sample, token)
            code, output, calls, _ = self.run_cli(interrupted)
            self.assertEqual((code, calls), (1, 12))
            self.assertEqual(visited, list(check.SAMPLES))
            self.assertIn("Request 4/12 (RELIANCE bonus): REVIEW " + reason, output)
            self.assertIn("INCOMPLETE: 1", output)
            self.assertIn("17/19", output)

    def test_repeated_failure_stops(self):
        code, output, calls, _ = self.run_cli(TimeoutError(TEST_INPUT))
        self.assertEqual((code, calls), (2, 2))
        self.assertIn("Two consecutive failures", output)

    def test_fatal_diagnostics(self):
        for failure, reason in [(ssl.SSLCertVerificationError(TEST_INPUT), "certificate"),
                                (check.socket.gaierror(TEST_INPUT), "DNS lookup"),
                                (check.Stop("Access denied."), "Access denied"),
                                (check.Stop("Rate limited."), "Rate limited")]:
            code, output, calls, _ = self.run_cli(failure)
            self.assertEqual((code, calls), (2, 1))
            self.assertIn("Request 1/12 (RELIANCE control)", output)
            self.assertIn(reason, output)

    def test_review_states(self):
        for result, label in [((404, None), "HTTP 404"), ((200, response()), "missing"),
                              ((200, response(fixture(S.first), fixture(S.first))), "malformed")]:
            code, output, _, _ = self.run_cli(lambda *_: result)
            self.assertEqual(code, 1)
            self.assertIn(label, output)

    def test_overlap_and_suspension(self):
        def modified(sample, token):
            status, data = sample_response(sample, token)
            rows = data["data"]["candles"]
            if sample == S:
                rows[-1][5] += 1
            if sample.name.startswith("HDFC"):
                rows.append(fixture("2023-07-13"))
            return status, data
        with patch("check.references", return_value={(S.isin, S.last): tuple(fixture(S.last)[1:6])}):
            code, output, _, _ = self.run_cli(modified)
        self.assertIn("Direct exact OHLCV reference matches: not tested", output)
        self.assertIn("excluded from comparison: 1", output)
        self.assertEqual(code, 1)
        self.assertIn("conflicting overlap", output)
        self.assertIn("additional dates 2023-07-13", output)

    def bonus_file(self, day):
        return ("TradDt,SctySrs,ISIN,OpnPric,HghPric,LwPric,ClsPric,TtlTradgVol\n"
                f"2024-10-{day},EQ,{S.isin},12,14,10,13,12345\n")

    def test_missing_bonus_file_blocks_token(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root/"28.CSV").write_text(self.bonus_file(28))
            (root/"nested").mkdir()
            (root/"nested"/"25.csv").write_text(self.bonus_file(25))
            code, out, calls, prompts = self.run_cli(None, "--reference-dir", folder, "--bonus-only")
            self.assertEqual((code, calls, prompts), (2, 0, 0))
            self.assertIn("Subfolders skipped: 1", out)
            self.assertIn("2024-10-25: missing", out)
            self.assertIn("2024-10-28: loaded", out)

    def test_bonus_only_zip_and_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root/"28.csv").write_text(self.bonus_file(28))
            with check.zipfile.ZipFile(root/"25.ZIP", "w") as archive:
                archive.writestr("25.csv", self.bonus_file(25))
            args = ("--reference-dir", folder, "--bonus-only")
            code, out, calls, prompts = self.run_cli(None, *args, "--offline")
            self.assertEqual((code, calls, prompts), (0, 0, 0))
            code, out, calls, prompts = self.run_cli(sample_response, *args)
            self.assertEqual((code, calls, prompts), (0, 1, 1))
            self.assertIn("Direct exact OHLCV reference matches: 2/2", out)
            (root/"25.csv").write_text(self.bonus_file(25))
            code, out, calls, prompts = self.run_cli(None, *args)
            self.assertEqual((code, calls, prompts), (2, 0, 0))
            self.assertIn("Duplicate", out)

    def test_bad_zip_blocks_token(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder)/"25.zip").write_bytes(b"broken")
            code, out, calls, prompts = self.run_cli(None, "--reference-dir", folder, "--bonus-only")
            self.assertEqual((code, calls, prompts), (2, 0, 0))
            self.assertIn("damaged ZIP", out)

    def test_bhavcopy_formats_and_duplicates(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            legacy = ("TIMESTAMP,SERIES,ISIN,OPEN,HIGH,LOW,CLOSE,TOTTRDQTY,\n"
                      f"05-JUL-2024,EQ,{S.isin},12,14,10,13,12345,\n")
            (root/"legacy.csv").write_text(legacy, encoding="utf-8-sig")
            (root/"udiff.csv").write_text(
                "TradDt,SctySrs,ISIN,OpnPric,HghPric,LwPric,ClsPric,TtlTradgVol\n"
                f"2024-07-08,EQ,{S.isin},24,28,20,26,12345\n", encoding="utf-8")
            self.assertEqual(len(check.references(root)), 2)
            code, output, _, _ = self.run_cli(sample_response, "--reference-dir", folder)
            self.assertEqual(code, 1)
            self.assertIn("half-scale", output)
            self.assertIn("Direct exact OHLCV reference matches: 1/2", output)
            (root/"duplicate.csv").write_text(legacy, encoding="utf-8")
            code, _, calls, prompts = self.run_cli(None, "--reference-dir", folder)
            self.assertEqual((code, calls, prompts), (2, 0, 0))


if __name__ == "__main__":
    unittest.main()
