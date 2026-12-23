# === Stage 62: Тесты граничных случаев ===
# Project: DanceStudio
import datetime


def clamp_length(value, limit=256):
    if not isinstance(value, str):
        raise TypeError("expected str, got %s" % type(value).__name__)
    if len(value) > limit:
        return value[:limit]
    return value


def parse_date(text):
    if not isinstance(text, str):
        raise TypeError("expected str, got %s" % type(text).__name__)
    if not text.strip():
        raise ValueError("empty date")
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("invalid date: %s" % text)


def normalize_group_name(raw):
    if raw is None:
        return ""
    if not isinstance(raw, str):
        raise TypeError("expected str, got %s" % type(raw).__name__)
    cleaned = raw.strip()
    if not cleaned:
        return ""
    return cleaned


def is_valid_schedule_entry(entry):
    if not isinstance(entry, dict):
        return False
    if not entry:
        return False
    return True


def build_group(name, style, level, hall):
    if name is None or style is None or level is None or hall is None:
        raise ValueError("all fields are required")
    if not isinstance(name, str) or not isinstance(style, str):
        raise TypeError("name and style must be strings")
    if not isinstance(level, (int, str)):
        raise TypeError("level must be int or str")
    if not isinstance(hall, str):
        raise TypeError("hall must be a string")
    return {
        "name": normalize_group_name(name),
        "style": style.strip(),
        "level": level,
        "hall": hall.strip(),
    }


def build_lesson(title, group, date_text, duration=60):
    if title is None or group is None or date_text is None:
        raise ValueError("title, group and date are required")
    if not isinstance(title, str) or not isinstance(group, str):
        raise TypeError("title and group must be strings")
    if not isinstance(date_text, str):
        raise TypeError("date must be a string")
    if not isinstance(duration, int) or duration <= 0:
        raise ValueError("duration must be a positive integer")
    lesson = {
        "title": normalize_group_name(title),
        "group": group.strip(),
        "date": parse_date(date_text),
        "duration": duration,
    }
    lesson["title"] = clamp_length(lesson["title"])
    lesson["group"] = clamp_length(lesson["group"])
    return lesson


if __name__ == "__main__":
    sample = build_group("Hip Hop", "hiphop", "intermediate", "Hall B")
    print(sample)
    lesson = build_lesson("Warm-up", sample["name"], "2024-03-15", 60)
    print(lesson)
