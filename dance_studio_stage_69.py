# === Stage 69: Обработка ошибок верхнего уровня ===
# Project: DanceStudio
import sys


class DanceStudioError(Exception):
    """Base exception for DanceStudio."""


class GroupNotFoundError(DanceStudioError):
    """Raised when a requested group does not exist."""


class HallNotFoundError(DanceStudioError):
    """Raised when a requested hall does not exist."""


class BookingError(DanceStudioError):
    """Raised when a booking cannot be created or modified."""


def create_group(name, style, level, hall):
    """Create a new group and return it."""
    if not name:
        raise DanceStudioError("Group name must not be empty.")
    if hall is None:
        raise DanceStudioError("A group must be assigned to a hall.")
    return Group(name=name, style=style, level=level, hall=hall)


def find_group(groups, group_id):
    """Return the group with the given identifier or raise."""
    for group in groups:
        if group["id"] == group_id:
            return group
    raise GroupNotFoundError(f"Group {group_id} not found.")


def book_slot(booking_id, group_id, slot_id, price):
    """Record a booking for a slot belonging to a group."""
    group = find_group(booking["groups"], group_id)
    if group["halls"][slot_id] is None:
        raise HallNotFoundError(f"Hall {slot_id} is not available.")
    return Booking(booking_id=booking_id, group_id=group_id, slot_id=slot_id, price=price)


def run_module():
    """Exercise the core operations with top-level error handling."""
    groups = [{"id": 1, "name": "Jazz", "style": "jazz", "level": "intermediate", "halls": {1: "Studio A"}}]
    try:
        create_group("Ballet", "ballet", "beginner", 1)
        booking = book_slot(booking_id="B001", group_id=1, slot_id=1, price=500)
        print(f"Booking created: {booking}")
    except DanceStudioError as err:
        code = 1 if isinstance(err, (GroupNotFoundError, HallNotFoundError)) else 2
        print(f"Error {code}: {err}")
        sys.exit(code)
    else:
        print("All operations completed successfully.")
        sys.exit(0)


if __name__ == "__main__":
    run_module()
