# === Stage 29: Экспорт в JSON ===
# Project: DanceStudio
import json


def export_data(data, indent=2, sort_keys=True):
    """Serialize a Python object to a JSON string with indentation and key sorting.

    Args:
        data: The Python object to serialize.
        indent: Number of spaces for each indentation level.
        sort_keys: Whether to sort dictionary keys alphabetically.

    Returns:
        A JSON string representation of the input data.
    """
    return json.dumps(data, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


def export_groups(studios):
    """Export a list of DanceStudio groups to a formatted JSON string.

    Args:
        studios: A list of group-like objects with title, style, level, and hall.

    Returns:
        A JSON string containing the exported groups data.
    """
    groups = [
        {
            "title": group.title,
            "style": group.style,
            "level": group.level,
            "hall": group.hall,
        }
        for group in studios
    ]
    return export_data(groups)


def export_schedule(sessions):
    """Export a list of dance sessions to a formatted JSON string.

    Args:
        sessions: A list of session-like objects with name, group, day, and time.

    Returns:
        A JSON string containing the exported sessions data.
    """
    schedule = [
        {
            "name": session.name,
            "group": session.group,
            "day": session.day,
            "time": session.time,
        }
        for session in sessions
    ]
    return export_data(schedule)


def export_lessons(studios):
    """Export groups with their lessons to a formatted JSON string.

    Args:
        studios: A list of group-like objects with title, style, level, hall,
                 and a list of lesson-like objects with name, day, and time.

    Returns:
        A JSON string containing the exported groups and lessons data.
    """
    lessons_data = [
        {
            "title": group.title,
            "style": group.style,
            "level": group.level,
            "hall": group.hall,
            "lessons": [
                {
                    "name": lesson.name,
                    "day": lesson.day,
                    "time": lesson.time,
                }
                for lesson in group.lessons
            ],
        }
        for group in studios
    ]
    return export_data(lessons_data)


if __name__ == "__main__":
    sample_studios = [
        {"title": "Jazz", "style": "Jazz", "level": "Beginner", "hall": "A"},
        {"title": "Ballet", "style": "Ballet", "level": "Advanced", "hall": "B"},
    ]
    print(export_groups(sample_studios))
