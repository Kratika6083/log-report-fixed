import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no /app/report.json found"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_has_expected_keys():
    """Criterion 1: /app/report.json exists, is valid JSON, and its object has
    exactly the keys total_requests, unique_ips, top_path."""
    report = _load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_is_correct():
    """Criterion 2: total_requests equals the number of non-empty lines in
    /app/access.log."""
    report = _load_report()
    assert report["total_requests"] == 6


def test_unique_ips_is_correct():
    """Criterion 3: unique_ips equals the number of distinct client IP
    addresses in /app/access.log."""
    report = _load_report()
    assert report["unique_ips"] == 3


def test_top_path_is_correct():
    """Criterion 4: top_path equals the most frequently requested path in
    /app/access.log."""
    report = _load_report()
    assert report["top_path"] == "/index.html"
