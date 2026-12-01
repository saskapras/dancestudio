# === Stage 28: Сериализация ===
# Project: DanceStudio
VERSION = 1


def group_to_dict(group):
    return {
        "version": VERSION,
        "name": group.name,
        "style": group.style,
        "level": group.level,
        "hall": group.hall,
    }


def group_from_dict(data):
    if not isinstance(data, dict):
        raise ValueError("group data must be a dict")
    if int(data.get("version", 0)) != VERSION:
        raise ValueError(f"unsupported group format version: {data.get('version')}")
    return Group(
        name=data["name"],
        style=data["style"],
        level=data["level"],
        hall=data["hall"],
    )


def lesson_to_dict(lesson):
    return {
        "version": VERSION,
        "title": lesson.title,
        "group": lesson.group,
        "day": lesson.day,
        "start_time": lesson.start_time,
        "hall": lesson.hall,
        "instructor": lesson.instructor,
        "max_capacity": lesson.max_capacity,
    }


def lesson_from_dict(data):
    if not isinstance(data, dict):
        raise ValueError("lesson data must be a dict")
    if int(data.get("version", 0)) != VERSION:
        raise ValueError(f"unsupported lesson format version: {data.get('version')}")
    return Lesson(
        title=data["title"],
        group=data["group"],
        day=data["day"],
        start_time=data["start_time"],
        hall=data["hall"],
        instructor=data["instructor"],
        max_capacity=data["max_capacity"],
    )


if __name__ == "__main__":
    group = Group(name="Jazz", style="Jazz", level="Intermediate", hall="Hall A")
    data = group_to_dict(group)
    restored = group_from_dict(data)
    print(restored.name, restored.style, restored.level, restored.hall)

    lesson = Lesson(
        title="Jazz Basics",
        group="Jazz",
        day="Monday",
        start_time="18:00",
        hall="Hall A",
        instructor="Alice",
        max_capacity=20,
    )
    lesson_data = lesson_to_dict(lesson)
    lesson_restored = lesson_from_dict(lesson_data)
    print(lesson_restored.title, lesson_restored.start_time, lesson_restored.instructor)
