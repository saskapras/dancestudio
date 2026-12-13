# === Stage 45: Разбор чисел и дат ===
# Project: DanceStudio
def parse_int(text, default=None):
    try:
        return int(str(text).strip())
    except (ValueError, TypeError):
        return default


def parse_float(text, default=None):
    try:
        return float(str(text).strip())
    except (ValueError, TypeError):
        return default


def parse_date(text, default=None):
    text = str(text).strip()
    if not text:
        return default
    formats = ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y", "%Y/%m/%d")
    for fmt in formats:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return default


def parse_datetime(text, default=None):
    text = str(text).strip()
    if not text:
        return default
    formats = (
        "%Y-%m-%d %H:%M",
        "%Y-%m-%dT%H:%M:%S",
        "%d.%m.%Y %H:%M",
        "%d/%m/%Y %H:%M",
    )
    for fmt in formats:
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    return default
