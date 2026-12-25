# === Stage 65: Проверка целостности ===
# Project: DanceStudio
def validate_group(group):
    if not isinstance(group, dict):
        raise TypeError("A group must be a mapping")
    if not group.get("name"):
        raise ValueError("Group name cannot be empty")
    if not group.get("style"):
        raise ValueError("Group style cannot be empty")
    if not group.get("hall"):
        raise ValueError("Group hall cannot be empty")
    return group


def validate_session(session):
    if not isinstance(session, dict):
        raise TypeError("A session must be a mapping")
    if not session.get("group_name"):
        raise ValueError("Session group name cannot be empty")
    if not session.get("date"):
        raise ValueError("Session date cannot be empty")
    if not session.get("time"):
        raise ValueError("Session time cannot be empty")
    return session


def fix_group_missing_hall(group):
    if isinstance(group, dict) and not group.get("hall"):
        group["hall"] = "Studio 0"
    return group


def fix_session_missing_time(session):
    if isinstance(session, dict) and not session.get("time"):
        session["time"] = "18:00"
    return session


def check_group_hall_consistency(studio):
    if not isinstance(studio, dict):
        raise TypeError("Studio must be a mapping")
    groups = studio.get("groups", [])
    halls = set()
    for group in groups:
        if isinstance(group, dict):
            halls.add(group.get("hall"))
    for group in groups:
        if isinstance(group, dict):
            if not group.get("hall") and halls:
                group["hall"] = next(iter(halls))
    return groups


def validate_session_group_exists(studio, session):
    if not isinstance(session, dict):
        raise TypeError("Session must be a mapping")
    group_names = {
        group.get("name")
        for group in studio.get("groups", [])
        if isinstance(group, dict)
    }
    if not session.get("group_name") or session["group_name"] not in group_names:
        raise ValueError(
            f"Session group '{session.get('group_name')}' does not exist"
        )
    return session


def validate_session_date_format(session):
    if not isinstance(session, dict):
        raise TypeError("Session must be a mapping")
    date = session.get("date")
    if not isinstance(date, str):
        raise ValueError("Session date must be a string")
    parts = date.split("-")
    if len(parts) != 3:
        raise ValueError(f"Session date '{date}' has an invalid format")
    if not all(part.isdigit() for part in parts):
        raise ValueError(f"Session date '{date}' contains non-numeric values")
    if not (0 <= int(parts[0]) <= 9999):
        raise ValueError("Session year is out of range")
    if not (0 <= int(parts[1]) <= 12):
        raise ValueError("Session month is out of range")
    if not (0 <= int(parts[2]) <= 31):
        raise ValueError("Session day is out of range")
    return session
