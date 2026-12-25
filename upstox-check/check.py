"""One private Phase 2 historical-candle sample. Run from a terminal with Python -I -B."""
import argparse
import csv
import getpass
import http.client
import json
import re
import socket
import ssl
import sys
import time
import warnings
import io
import zipfile
from fractions import Fraction
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path


@dataclass(frozen=True)
class Sample:
    name: str
    isin: str
    first: str
    last: str
    expected: tuple[str, ...]


RELIANCE = "INE002A01018"
SAMPLES = (
    Sample("RELIANCE control", RELIANCE, "2024-07-05", "2024-07-08",
           ("2024-07-05", "2024-07-08")),
    Sample("RELIANCE overlap", RELIANCE, "2024-07-08", "2024-07-09",
           ("2024-07-08", "2024-07-09")),
    Sample("RELIANCE early coverage", RELIANCE, "2000-01-03", "2000-01-04",
           ("2000-01-03", "2000-01-04")),
    Sample("RELIANCE bonus", RELIANCE, "2024-10-25", "2024-10-28",
           ("2024-10-25", "2024-10-28")),
    Sample("RELIANCE special session", RELIANCE, "2024-10-31", "2024-11-01",
           ("2024-10-31", "2024-11-01")),
    Sample("HDFC Ltd suspension", "INE001A01036", "2023-07-11", "2023-07-14",
           ("2023-07-11", "2023-07-12")),
    Sample("DHFL suspension", "INE202B01012", "2021-06-10", "2021-06-15",
           ("2021-06-10", "2021-06-11")),
    Sample("TATAMOTORS to TMPV", "INE155A01022", "2025-10-23", "2025-10-24",
           ("2025-10-23", "2025-10-24")),
    Sample("ADANIPOWER old key", "INE814H01011", "2025-09-19", "2025-09-22",
           ("2025-09-19",)),
    Sample("ADANIPOWER new key", "INE814H01029", "2025-09-19", "2025-09-22",
           ("2025-09-22",)),
    Sample("KOTAKBANK old key", "INE237A01028", "2026-01-13", "2026-01-14",
           ("2026-01-13",)),
    Sample("KOTAKBANK new key", "INE237A01036", "2026-01-13", "2026-01-14",
           ("2026-01-14",)),
)
OCTOBER = ("2024-10-24", "2024-10-25", "2024-10-28")
DIVIDENDS = (
    Sample("LTIM", "INE214T01019", OCTOBER[0], OCTOBER[-1], OCTOBER),
    Sample("ELECON", "INE205B01031", OCTOBER[0], OCTOBER[-1], OCTOBER),
)
# Declared rupees per share and record-date boundary to investigate.
DIVIDEND_EVENTS = {"LTIM": (Decimal("20"), OCTOBER[1]),
                   "ELECON": (Decimal("0.50"), OCTOBER[2])}
IST = timezone(timedelta(hours=5, minutes=30))
LIMIT = 128 * 1024
# Only the two pre-split sessions named in this sample have a second lookup
# candidate. Keep this separate from exact ISIN coverage and historical identity.
SPLIT_LOOKUPS = {
    ("INE814H01029", "2025-09-19"): ("INE814H01011", "2025-09-19"),
    ("INE237A01036", "2026-01-13"): ("INE237A01028", "2026-01-13"),
}
ERRORS = {
    "UDAPI100011": "unrecognized instrument key",
    "UDAPI1021": "invalid key format",
    "UDAPI1022": "missing end date",
    "UDAPI1015": "invalid dates or date order",
    "UDAPI1146": "invalid unit",
    "UDAPI1147": "invalid interval",
    "UDAPI1148": "invalid date range",
}


class Stop(Exception):
    """Only fixed, non-sensitive messages may be shown to the operator."""


def private_token():
    if not sys.stdin.isatty():
        raise Stop("Use an interactive terminal. No piped credentials.")
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        try:
            value = getpass.getpass("Fresh Upstox Analytics Token (input hidden): ")
        except (getpass.GetPassWarning, EOFError, OSError):
            raise Stop("Secure input unavailable. Use an interactive terminal.") from None
    if not re.fullmatch(r"[a-zA-Z0-9._~+/=-]{1,8192}", value):
        raise Stop("Invalid token input. No request sent.")
    return value


def known_errors(response):
    """Extract only fixed V3 codes. Never display provider text or unknown fields."""
    if response.headers.get_content_type() != "application/json":
        return ()
    body = response.read(LIMIT + 1)
    if len(body) > LIMIT:
        return ()
    try:
        payload = json.loads(body, parse_constant=reject)
    except (ValueError, RecursionError):
        return ()
    if not isinstance(payload, dict) or not isinstance(payload.get("errors"), list):
        return ()
    return tuple(sorted({entry[field] for entry in payload["errors"] if isinstance(entry, dict)
                         for field in ("errorCode", "error_code")
                         if isinstance(entry.get(field), str) and entry[field] in ERRORS}))


class InvalidResponse(ValueError):
    pass


def fetch(sample, token):
    if sample not in SAMPLES + DIVIDENDS:
        raise Stop("Unknown sample.")
    path = (f"/v3/historical-candle/NSE_EQ%7C{sample.isin}/days/1/"
            f"{sample.last}/{sample.first}")
    # Avoid environment-driven proxy, TLS key logging and redirect handling.
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.load_default_certs()
    connection = http.client.HTTPSConnection("api.upstox.com", timeout=15, context=context)
    try:
        connection.request("GET", path, headers={
            "Authorization": "Bearer " + token, "Accept": "application/json"})
        response = connection.getresponse()
        status = response.status
        if status in (400, 404, 422):
            return status, known_errors(response)
        if status in (401, 403):
            raise Stop("Access denied. Check the token and permissions locally.")
        if status == 429:
            raise Stop("Rate limited. No retry. Wait before running again.")
        if status != 200:
            raise Stop(f"Unexpected HTTP status {status}. No redirect or retry.")
        if response.headers.get_content_type() != "application/json":
            raise Stop("Unexpected response type.")
        body = response.read(LIMIT + 1)
        if len(body) > LIMIT:
            raise Stop("Response too large.")
        try:
            return status, json.loads(body, parse_float=Decimal, parse_constant=reject)
        except (ValueError, InvalidOperation, RecursionError):
            raise InvalidResponse from None
    finally:
        connection.close()


def reject(_):
    raise ValueError


def bar(values):
    if len(values) != 5 or any(type(v) not in (int, Decimal) for v in values):
        raise ValueError
    if any(isinstance(v, Decimal) and (not v.is_finite() or abs(v.adjusted()) > 30)
           for v in values):
        raise ValueError
    opening, high, low, closing, volume = values
    if not (0 < low <= min(opening, closing) <= max(opening, closing) <= high):
        raise ValueError
    if volume <= 0 or volume != int(volume):
        raise ValueError
    return tuple(values)


def parse(sample, payload):
    if not isinstance(payload, dict) or payload.get("status") != "success":
        raise ValueError
    rows = payload["data"]["candles"]
    if not isinstance(rows, list):
        raise ValueError
    result = {}
    for row in rows:
        if not isinstance(row, list) or len(row) != 7 or not isinstance(row[0], str):
            raise ValueError
        stamp = datetime.fromisoformat(row[0].replace("Z", "+00:00"))
        if stamp.utcoffset() is None:
            raise ValueError
        day = stamp.astimezone(IST).date().isoformat()
        if day in result or not sample.first <= day <= sample.last:
            raise ValueError
        result[day] = bar(row[1:6])
    return result


@contextmanager
def csv_source(path):
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as archive:
            members = [m for m in archive.infolist() if not m.is_dir()]
            if (len(members) != 1 or not members[0].filename.lower().endswith(".csv")
                    or members[0].file_size > 25000000 or members[0].flag_bits & 1):
                raise Stop("Use one unencrypted CSV under 25 MB per ZIP.")
            with archive.open(members[0]) as raw, io.TextIOWrapper(
                    raw, encoding="utf-8-sig", newline="") as source:
                yield source
    else:
        with path.open(encoding="utf-8-sig", newline="") as source:
            yield source


def references(folder):
    """Optional private comparison with unmodified NSE EQ bhavcopy CSV extracts."""
    if folder is None:
        return {}
    keys = {(s.isin, d) for s in SAMPLES + DIVIDENDS for d in s.expected}
    isins = {s.isin for s in SAMPLES + DIVIDENDS}
    result = {}
    if not folder.is_dir():
        raise Stop("Reference directory missing. Check the path.")
    entries = sorted(folder.iterdir())
    files = [p for p in entries if p.suffix.lower() in (".csv", ".zip") and not p.is_dir()]
    print(f"Top-level reports: {len(files)}. Subfolders skipped: "
          f"{sum(p.is_dir() for p in entries)}. Other files skipped: "
          f"{sum(not p.is_dir() and p not in files for p in entries)}.")
    for index, path in enumerate(files, 1):
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 25000000:
            raise Stop("Use regular local bhavcopy CSV files under 25 MB each.")
        print(f"Report {index} ({path.suffix.lower()})")
        dates = set()
        reliance = set()
        with csv_source(path) as source:
            reader = csv.DictReader(source)
            fields = [f.strip() for f in reader.fieldnames or []]
            reader.fieldnames = fields
            if "TradDt" in fields:
                names = ("TradDt", "SctySrs", "ISIN", "OpnPric", "HghPric",
                         "LwPric", "ClsPric", "TtlTradgVol")
            else:
                names = ("TIMESTAMP", "SERIES", "ISIN", "OPEN", "HIGH",
                         "LOW", "CLOSE", "TOTTRDQTY")
            if not set(names).issubset(fields) or any(fields.count(n) != 1 for n in names):
                raise Stop("Unsupported CSV headers. Use NSE EQ reports with ISIN.")
            for row in reader:
                when, series, isin, *nums = [row[n].strip() for n in names]
                if names[0] == "TIMESTAMP":
                    dd, mon, yyyy = when.upper().split("-")
                    months = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
                    when = date(int(yyyy), months.index(mon) + 1, int(dd)).isoformat()
                else:
                    when = date.fromisoformat(when).isoformat()
                dates.add(when)
                if isin == RELIANCE:
                    reliance.add(series)
                if series != "EQ" or isin not in isins:
                    continue
                key = (isin, when)
                if key in keys:
                    if key in result:
                        raise Stop("Duplicate reference key. Keep one file per session.")
                    result[key] = bar([Decimal(n) for n in nums])
        session = next(iter(dates)) if len(dates) == 1 else "mixed or empty"
        state = "EQ found" if "EQ" in reliance else ("non-EQ only" if reliance else "ISIN absent")
        print(f"  Session {session}, RELIANCE {state}")
        if len(dates) != 1:
            raise Stop("Use one trading session per report.")
    for day in ("2024-10-25", "2024-10-28"):
        print(f"RELIANCE {day}: " + ("loaded" if (RELIANCE, day) in result else "missing"))
    if not result:
        raise Stop("No reference matches. Check the requested dates, series and ISIN.")
    return result


def compare(actual, raw):
    labels = {1: "raw-match", 2: "half-scale", 5: "one-fifth-scale"}
    prices = next((name for k, name in labels.items()
                   if all(a*k == b for a, b in zip(actual[:4], raw[:4]))), "different")
    # Both volumes have already passed the positive integer check in bar().
    observed, reference = int(actual[4]), int(raw[4])
    volume = {reference: "match", 2 * reference: "2x-NSE",
              5 * reference: "5x-NSE"}.get(observed, "different")
    return f"OHLC={prices}, volume={volume}"


def split_diagnostic(actual, raw):
    # Compare in paise using exact rational arithmetic. No threshold grants a pass.
    target = [Fraction(p)*20 for p in raw[:4]]
    observed = [Fraction(p)*100 for p in actual[:4]]
    errors = [abs(a-b) for a, b in zip(observed, target)]
    fields = "".join(f for f, e in zip("OHLC", errors) if e)
    grids = [str(g) for g in (1, 5, 10)
             if all(a % g == 0 and e*2 <= g for a, e in zip(observed, errors))]
    bound = next((f"<= {n} paise" for n in (0, 1, 2, 5, 10, 50, 100)
                  if max(errors) <= n), "> 100 paise")
    return (f"One-fifth differences: {fields or 'none'}; largest absolute gap {bound}; "
            f"whole-paisa targets: {all(p.denominator == 1 for p in target)}; "
            f"compatible nearest grids (paise): {','.join(grids) or 'none'}")


def dividend_check(sample, seen, refs):
    """Compare same-day OHLC across three sessions, never overnight changes."""
    amount, boundary = DIVIDEND_EVENTS[sample.name]
    keys = [(sample.isin, d) for d in sample.expected]
    if any(k not in seen or k not in refs for k in keys):
        return "incomplete, no inference"
    previous = keys[sample.expected.index(boundary) - 1]
    close = Fraction(refs[previous][3])
    if close <= amount:
        return "invalid factor, review"
    factor = 1 - Fraction(amount) / close
    fits = []
    for model in ("raw", "subtract-cash", "proportional"):
        distances = []
        for key in keys:
            for actual, raw in zip(seen[key][:4], refs[key][:4]):
                target = Fraction(raw)
                if key[1] < boundary:
                    if model == "subtract-cash":
                        target -= Fraction(amount)
                    elif model == "proportional":
                        target *= factor
                distances.append((Fraction(actual)*100, target*100))
        if all(a == b for a, b in distances):
            fits.append(model + " exact")
        elif model != "raw":
            grids = [str(g) for g in (1, 5, 10)
                     if all(a % g == 0 and abs(a-b)*2 <= g for a, b in distances)]
            if grids:
                fits.append(model + " compatible paise grids " + ",".join(grids))
    return " / ".join(fits) or "unexplained price differences, review"


def diagnosis(error):
    """Only fixed messages leave the process. True permits the next distinct request."""
    if isinstance(error, ssl.SSLCertVerificationError):
        return "TLS certificate verification failed", False
    if isinstance(error, ssl.SSLError):
        return "TLS connection failed", False
    if isinstance(error, socket.gaierror):
        return "DNS lookup failed", False
    if isinstance(error, TimeoutError):
        return "HTTPS timeout", True
    if isinstance(error, (ConnectionResetError, ConnectionAbortedError, BrokenPipeError,
                          http.client.RemoteDisconnected, http.client.IncompleteRead)):
        return "connection interrupted or incomplete response", True
    if isinstance(error, http.client.HTTPException):
        return "invalid HTTP response", False
    if isinstance(error, InvalidResponse):
        return "invalid JSON response", True
    if isinstance(error, OSError):
        return "network or system error", False
    return "unexpected local request error", False


def evaluate(token, refs, samples=SAMPLES):
    seen = {}
    conflicts = set()
    expected = {(s.isin, d) for s in samples for d in s.expected}
    focused = samples == SPLIT_SAMPLES
    if focused:
        expected.update(SPLIT_LOOKUPS.values())
    review = False
    consecutive = 0
    interrupted = 0
    for index, sample in enumerate(samples):
        if index:
            time.sleep(0.5)
        label = f"Request {index + 1}/{len(samples)} ({sample.name})"
        try:
            status, payload = fetch(sample, token)
        except Stop as error:
            raise Stop(f"{label}: {error}") from None
        except Exception as error:
            reason, proceed = diagnosis(error)
            consecutive += 1
            if not proceed or consecutive >= 2:
                suffix = " Two consecutive failures." if consecutive >= 2 else ""
                raise Stop(f"{label}: {reason}.{suffix} Run incomplete.") from None
            print(f"{label}: REVIEW {reason}. Skipping without retry.", flush=True)
            interrupted += 1
            review = True
            continue
        consecutive = 0
        if status != 200:
            codes = ", ".join(f"{code} ({ERRORS[code]})" for code in (payload or ())
                              if code in ERRORS)
            print(f"{sample.name}: REVIEW HTTP {status} {codes or '(no recognized code)'}")
            review = True
            continue
        try:
            rows = parse(sample, payload)
        except (KeyError, ValueError, TypeError, OverflowError, InvalidOperation):
            print(f"{sample.name}: REVIEW malformed, duplicate or out-of-range candle")
            review = True
            continue
        dates = set(sample.expected)
        if focused:
            dates.add(sample.first)
        missing = sorted(dates - rows.keys())
        extra = sorted(rows.keys() - dates)
        issues = []
        if missing:
            issues.append("missing " + ", ".join(missing))
        if extra:
            issues.append("additional dates " + ", ".join(extra))
        for day in sorted(rows):
            key = sample.isin, day
            if key in seen and seen[key] != rows[day]:
                issues.append("conflicting overlap " + day)
                conflicts.add(key)
            seen[key] = rows[day]
        review |= bool(issues)
        print(sample.name + (": REVIEW " + " / ".join(issues) if issues else ": structure OK"))
    if interrupted:
        print(f"INCOMPLETE: {interrupted} interrupted request(s). "
              "Unobserved dates do not establish a provider coverage gap.")
    direct = expected & seen.keys()
    candidates = {old: new for new, old in SPLIT_LOOKUPS.items() if new in seen}
    extra = candidates.keys() - direct
    print(f"Expected ISIN/session pairs observed: {len(direct)}/{len(expected)}")
    print(f"Additional pre-split dates via replacement keys only: {len(extra)}. "
          f"Unobserved: {len(expected - direct - extra)}.")
    for old, new in candidates.items():
        print(f"  {old[0]} {old[1]} via {new[0]}: candidate only")
        if old in direct and seen[old] != seen[new]:
            print("  REVIEW different values across old and new keys")
    # Compare each source separately against the original security on that date.
    # A new-key match never fills a missing old key or overrides a conflict.
    for label, keys in (("Direct", {key: key for key in direct}),
                        ("Replacement", candidates)):
        compared = matched = 0
        for original, lookup in sorted(keys.items()):
            if original not in refs or lookup in conflicts:
                continue
            compared += 1
            same = seen[lookup] == refs[original]
            matched += int(same)
            review |= not same
            print(f"  {label} {original[0]} {original[1]}: "
                  f"{compare(seen[lookup], refs[original])}" + ("" if same else " REVIEW"))
            if label == "Replacement":
                print("    " + split_diagnostic(seen[lookup], refs[original]))
        score = f"{matched}/{compared}" if compared else "not tested"
        print(f"{label} exact OHLCV reference matches: {score}")
    print(f"Pairs without reference: {len(expected - refs.keys())}. "
          f"Conflicting direct pairs excluded from comparison: {len(direct & conflicts)}.")
    if samples == DIVIDENDS:
        for sample in samples:
            print(sample.name, "price pattern:", dividend_check(sample, seen, refs))
        print("Record-date windows only. No cash receipt or general policy inferred.")
    print("Sample only. Adjustment policy, completeness and publication times remain open.")
    return 1 if review else 0


SPLIT_SAMPLES = tuple(s for s in SAMPLES if (s.isin, s.first) in SPLIT_LOOKUPS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference-dir", type=Path, help="Private folder of extracted NSE CSVs")
    parser.add_argument("--list", action="store_true", help="Show scope offline, then exit")
    parser.add_argument("--offline", action="store_true", help="Inspect local references only")
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--dividends-only", action="store_true", help="Two October 2024 cash dividend windows")
    scope.add_argument("--bonus-only", action="store_true", help="Require both RELIANCE bonus reports and limit to one request")
    scope.add_argument("--splits-only", action="store_true", help="Check both split windows via two replacement keys")
    args = parser.parse_args()
    samples = (SAMPLES[3],) if args.bonus_only else SAMPLES
    if args.splits_only:
        samples = SPLIT_SAMPLES
    if args.dividends_only:
        samples = DIVIDENDS
    if args.list:
        for s in samples:
            print(s.name, s.isin, s.first, s.last, "direct dates:", *s.expected)
        return 0
    stage = "reading reference CSVs"
    try:
        if (args.bonus_only or args.splits_only or args.dividends_only or args.offline) and not args.reference_dir:
            raise Stop("Supply --reference-dir with the path to the reports.")
        try:
            refs = references(args.reference_dir)
        except zipfile.BadZipFile:
            raise Stop("Invalid or damaged ZIP. Check the report download.") from None
        if args.dividends_only:
            missing = [(s.name, d) for s in samples for d in s.expected if (s.isin, d) not in refs]
            if missing:
                for name, d in missing:
                    print("Missing reference", name, d)
                raise Stop("Need 24, 25 and 28 October 2024 for both issuers. No request sent.")
            print("All six LTIM and ELECON references loaded.")
        if args.bonus_only and any((RELIANCE, d) not in refs for d in samples[0].expected):
            raise Stop("Both RELIANCE bonus references are required. No request sent.")
        if args.splits_only:
            required = set(SPLIT_LOOKUPS.values()) | {(s.isin, s.last) for s in samples}
            for isin, day in sorted(required - refs.keys()):
                print("Missing split reference", isin, day)
            if required - refs.keys():
                raise Stop("All four split reports are required. No request sent.")
        if args.offline:
            print("Offline inspection complete. No API requests.")
            return 0
        stage = "preparing private input"
        print(f"Up to {len(samples)} historical daily requests to api.upstox.com.")
        if not refs:
            print("No reference CSVs. Only structure, overlap and sample dates will be checked.")
        token = private_token()
        stage = "checking sample results"
        return evaluate(token, refs, samples)
    except Stop as error:
        print("Stopped:", error, file=sys.stderr)
    except KeyboardInterrupt:
        print("Cancelled.", file=sys.stderr)
    except Exception:
        # Never dump a transport traceback, local contents or server error body.
        print(f"Stopped while {stage}. Run incomplete.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
