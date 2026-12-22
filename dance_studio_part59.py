# === Stage 59: Ближайшая неделя ===
# Project: DanceStudio
from datetime import date, timedelta


def build_week_schedule(lessons, reference_date=None):
    """Group lessons into a schedule for the next 7 days.

    Accepts an iterable of lesson-like objects. Each lesson must expose an
    ``as_schedule_entry`` method returning a tuple of (day_label, time).
    Lessons are grouped by their day label and returned as a dict.

    :param lessons: iterable of lesson objects
    :param reference_date: starting date (defaults to today)
    :return: dict mapping day label to a list of schedule entries
    """
    if reference_date is None:
        reference_date = date.today()

    days = {}
    for lesson in lessons:
        entry = lesson.as_schedule_entry()
        day_label, time = entry
        days.setdefault(day_label, []).append((time, entry))

    for entries in days.values():
        entries.sort(key=lambda item: item[0])

    return days


def format_week_view(lessons, reference_date=None):
    """Return a human-readable 7-day schedule string.

    :param lessons: iterable of lesson objects
    :param reference_date: starting date (defaults to today)
    :return: str
    """
    days = build_week_schedule(lessons, reference_date)

    lines = []
    for day in range(7):
        current = reference_date + timedelta(days=day)
        label = current.strftime("%a, %d %b")
        lines.append(f"{label}:")
        entries = days.get(label, [])
        if not entries:
            lines.append("  (no lessons)")
        for time, entry in entries:
            lines.append(f"  {time}: {entry}")
    return "\n".join(lines)


def add_weekend_placeholder(lessons, reference_date=None):
    """Append a weekend group class to the schedule.

    Adds a Saturday session for every group in the provided list.

    :param lessons: iterable of group-like objects with ``name`` attribute
    :param reference_date: starting date (defaults to today)
    :return: dict
    """
    days = build_week_schedule(lessons, reference_date)
    for group in lessons:
        entry = (
            "Saturday 19:00",
            f"{group.name} - Weekend Session",
        )
        days.setdefault("Saturday", []).append(entry)
    return days
