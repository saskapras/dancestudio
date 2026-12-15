# === Stage 50: Справка по командам ===
# Project: DanceStudio
"""
DanceStudio - Help module with documentation for each command.

This module contains docstrings and a demonstration script showing
how to use each command in the DanceStudio project.
"""

from datetime import datetime

# Example group entity
class Group:
    def __init__(self, name, style, level, hall):
        self.name = name
        self.style = style
        self.level = level
        self.hall = hall

    def __str__(self):
        return f"Group(name={self.name}, style={self.style}, " \
               f"level={self.level}, hall={self.hall})"

# Example lesson entity
class Lesson:
    def __init__(self, title, group, date, time, instructor):
        self.title = title
        self.group = group
        self.date = date
        self.time = time
        self.instructor = instructor

    def __str__(self):
        return f"Lesson(title={self.title}, group={self.group.name}, " \
               f"date={self.date}, time={self.time}, " \
               f"instructor={self.instructor})"


def demo_usage():
    """Demonstrate usage of key commands with examples."""

    # Create a group
    jazz_group = Group(name="Jazz Squad", style="Jazz",
                       level="Intermediate", hall="Hall A")
    print("Created group:", jazz_group)

    # Create a lesson
    lesson = Lesson(title="Jazz Basics", group=jazz_group,
                    date="2024-01-15", time="18:00",
                    instructor="Maria")
    print("Created lesson:", lesson)

    # String formatting examples
    print(f"Lesson {lesson.title} at {lesson.time}")
    print("Group level is {}".format(lesson.group.level))
    print("Date:", datetime.strptime("2024-01-15", "%Y-%m-%d").strftime("%d %b %Y"))


if __name__ == "__main__":
    demo_usage()
