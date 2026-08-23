# test_km_wachter.py
from km_wachter import needs_service, wear_percent, SERVICE_INTERVAL_KM, WARN_AT_PERCENT


# ---------------------------------------------------------------------------
# wear_percent — intermediate values
# ---------------------------------------------------------------------------

def test_wear_percent_at_50_percent():
    """Half the interval consumed → 50.0 %."""
    assert wear_percent(SERVICE_INTERVAL_KM * 0.5, SERVICE_INTERVAL_KM) == 50.0


def test_wear_percent_at_exactly_80_percent():
    """Exactly 80 % consumed → 80.0 % (boundary must be flagged)."""
    assert wear_percent(SERVICE_INTERVAL_KM * 0.8, SERVICE_INTERVAL_KM) == 80.0


def test_wear_percent_at_100_percent():
    """Full interval consumed → 100.0 %."""
    assert wear_percent(SERVICE_INTERVAL_KM, SERVICE_INTERVAL_KM) == 100.0


def test_warn_at_percent_constant_is_80():
    """Guard that nobody quietly lowers or raises the threshold constant."""
    assert WARN_AT_PERCENT == 80


# ---------------------------------------------------------------------------
# needs_service — boundary behaviour
# ---------------------------------------------------------------------------

def test_almost_due_car_is_flagged():
    # A car at 14,900 of its 15,000 km window is about 99% worn and MUST be flagged.
    assert needs_service({"id": "VOS-4471", "odometer": 14900, "last_service_km": 0}) is True


def test_missing_reading_is_not_treated_as_zero():
    # A car with NO last-service reading must not be treated as fully worn.
    assert needs_service({"id": "VOS-7788", "odometer": 92000}) is False


def test_car_at_exactly_80_percent_is_flagged():
    """80 % worn is at the boundary: must be flagged."""
    km = int(SERVICE_INTERVAL_KM * 0.8)
    assert needs_service({"id": "VOS-TEST", "odometer": km, "last_service_km": 0}) is True


def test_car_below_threshold_is_not_flagged():
    """Below 80 % worn must NOT be flagged."""
    km = int(SERVICE_INTERVAL_KM * 0.5)
    assert needs_service({"id": "VOS-TEST", "odometer": km, "last_service_km": 0}) is False
