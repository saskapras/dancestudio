# === Stage 58: Повторяющиеся напоминания ===
# Project: DanceStudio
from datetime import date, timedelta
from enum import Enum


class ReminderFrequency(Enum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"


def next_occurrence(start, frequency):
    """Compute the next occurrence date given a start date and frequency.

    For DAILY the next date is start + 1 day. For WEEKLY it is start + 7 days.
    For MONTHLY it adds whole months. If the resulting month has fewer days than
    the start day, the day is clamped to the last day of that month. The result
    is always strictly after start.
    """
    if frequency == ReminderFrequency.DAILY:
        return start + timedelta(days=1)
    if frequency == ReminderFrequency.WEEKLY:
        return start + timedelta(weeks=1)
    if frequency == ReminderFrequency.MONTHLY:
        month_offset = 1
        while True:
            year = start.year + (start.month + month_offset - 1) // 12
            month = (start.month + month_offset - 1) % 12 + 1
            days_in_month = days_in_month_in(year, month)
            day = min(start.day, days_in_month)
            candidate = date(year, month, day)
            if candidate > start:
                return candidate
            month_offset += 1


def days_in_month_in(year, month):
    """Return the number of days in the given year-month using leap rules."""
    if month == 2:
        is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
        return 29 if is_leap else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31


def reminder_due_dates(start, frequency, count):
    """Return a list of the next `count` reminder due dates after `start`."""
    current = start
    due_dates = []
    while len(due_dates) < count:
        current = next_occurrence(current, frequency)
        due_dates.append(current)
    return due_dates


def format_date(d):
    """Format a date as YYYY-MM-DD."""
    return d.strftime("%Y-%m-%d")


def parse_date(text):
    """Parse a date string in YYYY-MM-DD format into a date object."""
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise ValueError(f"Invalid date string: {text!r}")
