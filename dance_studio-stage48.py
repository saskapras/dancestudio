# === Stage 48: Остаток абонемента ===
# Project: DanceStudio
from datetime import datetime


def calculate_remaining_sessions(purchased_total, attended_count):
    """Return the number of sessions left on a membership pass.

    Args:
        purchased_total: total number of sessions bought on the pass.
        attended_count: number of sessions already attended.

    Returns:
        int: remaining sessions. If attendance exceeds the purchased total,
        the value is clamped to zero.
    """
    if purchased_total is None or attended_count is None:
        raise ValueError("purchased_total and attended_count must be provided")
    remaining = purchased_total - attended_count
    return remaining if remaining >= 0 else 0


def get_attendance_percentage(attended_count, purchased_total):
    """Return the percentage of purchased sessions that have been used.

    Args:
        attended_count: number of sessions already attended.
        purchased_total: total number of sessions bought on the pass.

    Returns:
        float: percentage rounded to two decimals. Returns 0.0 when no
        sessions have been purchased to avoid a division by zero error.
    """
    if purchased_total <= 0:
        return 0.0
    percentage = (attended_count / purchased_total) * 100
    return round(percentage, 2)


class MembershipPass:
    """Represent a dance studio membership pass with session tracking."""

    def __init__(self, pass_id, dancer_name, sessions=0, start_date=None):
        self.pass_id = pass_id
        self.dancer_name = dancer_name
        self.sessions = sessions
        self.attended = 0
        self.start_date = start_date or datetime.now().date()

    def mark_attendance(self):
        """Record that the dancer attended one session."""
        if self.attended < self.sessions:
            self.attended += 1
        else:
            print("No remaining sessions on this pass.")

    @property
    def remaining_sessions(self):
        """Return the number of sessions still available on the pass."""
        return calculate_remaining_sessions(self.sessions, self.attended)

    @property
    def used_percentage(self):
        """Return the percentage of sessions used on the pass."""
        return get_attendance_percentage(self.attended, self.sessions)

    def __str__(self):
        return (
            f"Pass {self.pass_id} - {self.dancer_name}: "
            f"{self.remaining_sessions} sessions left "
            f"({self.used_percentage}% used)"
        )


if __name__ == "__main__":
    sample_pass = MembershipPass("P1001", "Alice", sessions=20)
    sample_pass.mark_attendance()
    sample_pass.mark_attendance()
    print(sample_pass)
