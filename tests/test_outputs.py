import hashlib
import json
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
EXPECTED_LOG_SHA256 = (
    "e83c0cb8dd9c33cbe0954cc038bd0ff90834cf48747e257d931dce5b2408d38e"
)
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


def _read_report():
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def _read_nonempty_records():
    return [
        line.strip()
        for line in LOG_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def test_success_criterion_1_report_schema():
    """Verifies instruction.md success criterion 1: report JSON schema."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"

    report = _read_report()

    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == REQUIRED_KEYS, (
        "report.json must contain exactly total_requests, unique_ips, and top_path"
    )
    assert type(report["total_requests"]) is int, "total_requests must be an integer"
    assert type(report["unique_ips"]) is int, "unique_ips must be an integer"
    assert type(report["top_path"]) is str, "top_path must be a string"


def test_success_criterion_2_total_requests():
    """Verifies instruction.md success criterion 2: total request count."""
    report = _read_report()
    expected_total = len(_read_nonempty_records())

    assert report["total_requests"] == expected_total


def test_success_criterion_3_unique_ips():
    """Verifies instruction.md success criterion 3: distinct client IP count."""
    report = _read_report()
    expected_unique_ips = len(
        {record.split(maxsplit=1)[0] for record in _read_nonempty_records()}
    )

    assert report["unique_ips"] == expected_unique_ips


def test_success_criterion_4_top_path():
    """Verifies instruction.md success criterion 4: most frequent request path."""
    report = _read_report()
    path_counts = Counter(
        record.split('"', maxsplit=2)[1].split()[1]
        for record in _read_nonempty_records()
    )
    expected_top_path = path_counts.most_common(1)[0][0]

    assert report["top_path"] == expected_top_path


def test_success_criterion_5_input_unchanged():
    """Verifies instruction.md success criterion 5: access.log is unchanged."""
    actual_hash = hashlib.sha256(LOG_PATH.read_bytes()).hexdigest()

    assert actual_hash == EXPECTED_LOG_SHA256
