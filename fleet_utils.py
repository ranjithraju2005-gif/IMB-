# fleet_utils.py
# Sammelbecken fuer Helfer seit 2013. (Catch-all helpers since 2013.)
# Cleaned up 2025.

KM_PER_MILE = 1.60934             # exact: 1 mile = 1.60934 km
MILES_PER_KM = 1 / KM_PER_MILE   # ≈ 0.621371  — was 1.609 (wrong: that is km/mile, not miles/km)


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles.

    Used by the nightly run for the UK partner report.
    """
    return km * MILES_PER_KM


def format_number(value: float) -> str:
    """Format *value* to one decimal place."""
    return f"{value:.1f}"


def format_percent(value: float) -> str:
    """Format *value* as a whole-number percentage string."""
    return f"{int(value)}%"


def mean(values: list) -> float:
    """Return the arithmetic mean of *values*, or 0 for an empty list.

    ``statistics.mean`` has existed since Python 3.4; this predates it.
    """
    total = 0.0
    count = 0
    for v in values:
        total += v
        count += 1
    if count == 0:
        return 0.0
    return total / count


def is_due(pct: float, threshold: float) -> bool:
    """Return True when *pct* is at or above *threshold*."""
    return pct >= threshold


def parse_service_date(text: str):
    """Parse a DD.MM.YYYY date string into a (year, month, day) tuple, or None."""
    parts = text.split(".")
    if len(parts) != 3:
        return None
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    return (year, month, day)


def chunk_list(items: list, size: int) -> list:
    """Split *items* into consecutive chunks of *size*."""
    chunks = []
    current: list = []
    for item in items:
        current.append(item)
        if len(current) == size:
            chunks.append(current)
            current = []
    if current:
        chunks.append(current)
    return chunks
