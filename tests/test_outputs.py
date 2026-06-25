import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load():
    assert REPORT_PATH.exists(), "report.json not found at /app/report.json"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_total_requests():
    """Success criterion 1: total_requests equals 6 (one entry per log line)."""
    data = _load()
    assert "total_requests" in data, "report.json missing 'total_requests' key"
    assert data["total_requests"] == 6, (
        f"expected total_requests=6, got {data['total_requests']}"
    )


def test_unique_ips():
    """Success criterion 2: unique_ips equals 3 (192.168.0.1, 192.168.0.2, 10.0.0.5)."""
    data = _load()
    assert "unique_ips" in data, "report.json missing 'unique_ips' key"
    assert data["unique_ips"] == 3, (
        f"expected unique_ips=3, got {data['unique_ips']}"
    )


def test_top_path():
    """Success criterion 3: top_path is '/index.html' (appears 3 times, more than any other path)."""
    data = _load()
    assert "top_path" in data, "report.json missing 'top_path' key"
    assert data["top_path"] == "/index.html", (
        f"expected top_path='/index.html', got {data['top_path']!r}"
    )
