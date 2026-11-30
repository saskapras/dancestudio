# === Stage 26: Занятость залов ===
# Project: DanceStudio
from collections import defaultdict


def find_schedule_conflicts(schedule, room):
    """Return the list of lessons scheduled in the given room at the same time.

    A conflict is a pair of distinct lessons that share both the same room
    and the same start time.  Each conflict is reported once, in the order
    the lessons appear in the schedule.
    """
    grouped = defaultdict(list)
    for lesson in schedule:
        if lesson.room == room:
            grouped[lesson.start].append(lesson)

    conflicts = []
    for start in sorted(grouped):
        lessons = grouped[start]
        for earlier, later in zip(lessons, lessons[1:]):
            conflicts.append((earlier, later))
    return conflicts


def find_all_conflicts(schedule):
    """Return every pair of lessons that overlap in room and time.

    Two lessons conflict when they are held in the same room and start at the
    same moment.  The result is a list of (earlier, later) tuples ordered by
    the start time of the earlier lesson, then by its position in the schedule.
    """
    grouped = defaultdict(list)
    for index, lesson in enumerate(schedule):
        grouped[(lesson.room, lesson.start)].append((index, lesson))

    conflicts = []
    for bucket in grouped.values():
        for earlier, later in zip(bucket, bucket[1:]):
            conflicts.append((bucket[earlier][1], bucket[later][1]))
    return conflicts


class Lesson:
    def __init__(self, title, room, start):
        self.title = title
        self.room = room
        self.start = start

    def __repr__(self):
        return f"Lesson({self.title!r}, {self.room!r}, {self.start!r})"


class Room:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity

    def __repr__(self):
        return f"Room({self.name!r}, {self.capacity})"


if __name__ == "__main__":
    demo_schedule = [
        Lesson("Jazz", "Hall A", "10:00"),
        Lesson("Hip-Hop", "Hall A", "10:00"),
        Lesson("Ballet", "Hall B", "10:00"),
        Lesson("Contemporary", "Hall A", "11:00"),
        Lesson("Tap", "Hall C", "10:00"),
    ]

    for conflict in find_all_conflicts(demo_schedule):
        earlier, later = conflict
        print(f"{earlier.title} and {later.title} conflict in {earlier.room} at {earlier.start}")
