# === Stage 30: Импорт из JSON ===
# Project: DanceStudio
import json
from datetime import datetime


class RecordReport:
    """Keeps track of accepted and rejected records during import."""

    def __init__(self):
        self.accepted = []
        self.rejected = []

    def accept(self, record):
        self.accepted.append(record)

    def reject(self, record, reason):
        self.rejected.append((record, reason))

    def summary(self):
        return (
            f"Import complete: {len(self.accepted)} accepted, "
            f"{len(self.rejected)} rejected."
        )


def _parse_level(value):
    valid_levels = {"beginner", "intermediate", "advanced"}
    if value is None:
        return None
    normalized = str(value).strip().lower()
    return normalized if normalized in valid_levels else None


def _parse_hall(value):
    if value is None:
        return None
    normalized = str(value).strip()
    return normalized if normalized else None


def _parse_style(value):
    if value is None:
        return None
    normalized = str(value).strip().lower()
    return normalized if normalized else None


def _parse_title(value):
    if value is None:
        return None
    normalized = str(value).strip()
    return normalized if normalized else None


def parse_group_record(raw, report):
    try:
        title = _parse_title(raw.get("title"))
        style = _parse_style(raw.get("style"))
        level = _parse_level(raw.get("level"))
        hall = _parse_hall(raw.get("hall"))

        if not title:
            report.reject(raw, "missing title")
            return None
        if not style:
            report.reject(raw, "missing style")
            return None
        if not level:
            report.reject(raw, "missing or invalid level")
            return None
        if not hall:
            report.reject(raw, "missing hall")
            return None

        record = {
            "title": title,
            "style": style,
            "level": level,
            "hall": hall,
        }
        report.accept(record)
        return record
    except Exception as exc:
        report.reject(raw, f"parse error: {exc}")
        return None


def import_groups_from_json(json_string):
    report = RecordReport()

    if not json_string or not json_string.strip():
        return report.summary()

    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as exc:
        report.reject({}, f"invalid json: {exc}")
        return report.summary()

    if isinstance(data, dict):
        groups = data.get("groups")
        if groups is None:
            groups = data.get("groups", [])
        if not isinstance(groups, list):
            report.reject(data, "groups is not a list")
            return report.summary()
    elif isinstance(data, list):
        groups = data
    else:
        report.reject(data, "unsupported data structure")
        return report.summary()

    for raw in groups:
        if not isinstance(raw, dict):
            report.reject(raw, "record is not an object")
            continue
        parse_group_record(raw, report)

    return report.summary()
