# km_wachter.py
# KM-Waechter decides when a Vossberg Mobility car needs a service.
# Written in 2013. Cleaned up 2025.

SERVICE_INTERVAL_KM = 15000
WARN_AT_PERCENT = 80


def wear_percent(km_since_service: float, interval: float) -> float:
    """Return how much of the service interval has been consumed, as a percentage.

    Examples::

        >>> wear_percent(12000, 15000)
        80.0
        >>> wear_percent(14900, 15000)
        99.33...
    """
    return (km_since_service / interval) * 100   # float division — preserves fractions


def needs_service(car: dict) -> bool:
    """Return True when *car* has reached or passed the warning threshold.

    A missing ``last_service_km`` reading is treated as the current odometer value
    (i.e., the car is assumed to have just been serviced), so 0 km have elapsed.
    """
    last = car.get("last_service_km", car["odometer"])   # no reading → 0 km since service
    km_since = car["odometer"] - last
    pct = wear_percent(km_since, SERVICE_INTERVAL_KM)
    return pct >= WARN_AT_PERCENT


def check_fleet(fleet: list[dict]) -> list:
    """Print and return the IDs of every car that needs a service."""
    flagged = []
    for car in fleet:
        if needs_service(car):
            flagged.append(car["id"])
            print(f"SERVICE DUE: {car['id']}")
    return flagged
