# config_loader.py
# Reads settings.cfg. Hand-rolled because ConfigParser felt "too complicated" in 2013.
# Cleaned up 2025.

SETTINGS_FILE = "settings.cfg"

KNOWN_KEYS = [
    "service_interval_km",
    "warn_at_percent",
    "report_title",
    "history_file",
    "log_file",
    "mileage_unit",
]


def load_settings(path: str | None = None) -> dict:
    """Parse *path* (or the default settings.cfg) and return a dict of known key-value pairs.

    Unknown keys are silently ignored to preserve the original behaviour — be aware that
    a typo in the config file will never raise an error.
    """
    if path is None:
        path = SETTINGS_FILE
    settings: dict = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip()
            if key in KNOWN_KEYS:
                settings[key] = value   # everything stays a string; callers cast as needed
    return settings


def get_int(settings: dict, key: str, fallback: int) -> int:
    """Return *settings[key]* cast to int, or *fallback* if missing or not numeric."""
    if key in settings:
        try:
            return int(settings[key])
        except ValueError:
            return fallback
    return fallback


def get_setting(settings: dict, key: str, fallback: str = "") -> str:
    """Return *settings[key]*, or *fallback* if the key is absent.

    This is effectively ``dict.get(key, fallback)`` — kept for back-compat.
    """
    return settings.get(key, fallback)
