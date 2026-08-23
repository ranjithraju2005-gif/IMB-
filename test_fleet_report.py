# test_fleet_report.py
from fleet_report import fleet_summary

SAMPLE = [
    {"id": "VOS-4471", "odometer": 14900, "last_service_km": 0},
    {"id": "VOS-2210", "odometer": 48400, "last_service_km": 45000},
]


def test_summary_counts_due_cars():
    # Only VOS-4471 is nearly worn, so exactly one car is due.
    assert fleet_summary(SAMPLE)["due"] == 1


def test_summary_no_crash_on_missing_last_service_km():
    # VOS-7788 has no last_service_km reading — fleet_summary must not raise a KeyError.
    fleet_with_missing = SAMPLE + [{"id": "VOS-7788", "odometer": 92000}]
    result = fleet_summary(fleet_with_missing)
    assert result["count"] == 3
    # VOS-7788 should contribute 0 % wear (missing reading → just serviced)
    assert result["due"] == 1   # only VOS-4471 is flagged


def test_summary_average_wear_is_fractional():
    """average_wear must be a float, not an integer-truncated value."""
    result = fleet_summary(SAMPLE)
    # VOS-4471: 14900/15000 * 100 ≈ 99.33 %
    # VOS-2210: 3400/15000 * 100 ≈ 22.67 %
    # average ≈ 61.0 %  (not 60 as integer truncation would give)
    assert isinstance(result["average_wear"], float)
    assert abs(result["average_wear"] - 61.0) < 1.0
