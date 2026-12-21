# === Stage 57: Напоминания ===
# Project: DanceStudio
"""Reminder module for DanceStudio.

Provides reminder records attached to a dance group and helpers to
find overdue reminders.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass
class GroupReminder:
    """A reminder tied to a dance group.

    Attributes:
        group_id: identifier of the group the reminder belongs to.
        due_date: date by which the reminder should be handled.
        text: short human-readable description of the reminder.
        done: whether the reminder has already been processed.
    """

    group_id: str
    due_date: date
    text: str = ""
    done: bool = False

    def is_overdue(self, today: date | None = None) -> bool:
        """Return True when the reminder is past its due date and open.

        A reminder is overdue when it has not been completed and its
        due date is strictly before today. When today is not supplied the
        current date is used.
        """
        if self.done:
            return False
        today = today or date.today()
        return self.due_date < today


@dataclass
class ReminderList:
    """A small collection of group reminders with lookup helpers."""

    reminders: list[GroupReminder] = field(default_factory=list)

    def add(self, reminder: GroupReminder) -> None:
        """Append a new reminder to the list."""
        self.reminders.append(reminder)

    def for_group(self, group_id: str) -> list[GroupReminder]:
        """Return the reminders that belong to the given group id."""
        return [r for r in self.reminders if r.group_id == group_id]

    def overdue(self, today: date | None = None) -> list[GroupReminder]:
        """Return all open reminders whose due date is before today.

        The list is sorted by due date ascending so the most urgent
        reminders appear first.
        """
        today = today or date.today()
        open_reminders = [r for r in self.reminders if r.is_overdue(today)]
        open_reminders.sort(key=lambda reminder: reminder.due_date)
        return open_reminders

    def mark_done(self, reminder: GroupReminder) -> None:
        """Flag a reminder as processed."""
        reminder.done = True

    def __len__(self) -> int:
        return len(self.reminders)
