import json
from pathlib import Path

REPORT = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def _load_report():
    assert REPORT.exists(), "no report.json found at /app/report.json"
    with REPORT.open() as f:
        return json.load(f)


def test_criterion_1_report_schema():
    """Success criterion 1: /app/report.json is a JSON object with exactly
    the keys total_requests (int), unique_ips (int), and top_path (str)."""
    data = _load_report()
    assert isinstance(data, dict), "report is not a JSON object"
    assert set(data.keys()) == EXPECTED_KEYS, (
        f"keys must be exactly {sorted(EXPECTED_KEYS)}; got {sorted(data.keys())}"
    )
    assert isinstance(data["total_requests"], int), "total_requests must be int"
    assert isinstance(data["unique_ips"], int), "unique_ips must be int"
    assert isinstance(data["top_path"], str), "top_path must be str"


def test_criterion_2_total_requests():
    """Success criterion 2: total_requests equals 6."""
    data = _load_report()
    assert data["total_requests"] == 6, (
        f"total_requests should be 6, got {data['total_requests']!r}"
    )


def test_criterion_3_unique_ips():
    """Success criterion 3: unique_ips equals 3."""
    data = _load_report()
    assert data["unique_ips"] == 3, (
        f"unique_ips should be 3, got {data['unique_ips']!r}"
    )


def test_criterion_4_top_path():
    """Success criterion 4: top_path equals "/index.html"."""
    data = _load_report()
    assert data["top_path"] == "/index.html", (
        f"top_path should be '/index.html', got {data['top_path']!r}"
    )
