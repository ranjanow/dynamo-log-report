import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created at /app/report.json"

    with REPORT_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def test_report_has_required_json_structure():
    """Criterion 1: The report is valid JSON with exactly the required keys."""
    data = load_report()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 2: Count all non-empty request lines."""
    data = load_report()
    assert data["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: Count distinct client IP addresses."""
    data = load_report()
    assert data["unique_ips"] == 3


def test_top_path():
    """Criterion 4: Find the most frequently requested URL path."""
    data = load_report()
    assert data["top_path"] == "/index.html"