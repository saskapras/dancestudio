# === Stage 63: Тесты импорта и экспорта ===
# Project: DanceStudio
import csv
import json
from io import StringIO


def export_group_to_json(group):
    payload = {
        "id": group.group_id,
        "name": group.name,
        "style": group.style,
        "level": group.level,
        "hall": group.hall.hall_id,
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def export_group_to_csv(group):
    buffer = StringIO()
    writer = csv.DictWriter(
        buffer,
        fieldnames=["id", "name", "style", "level", "hall"],
        extras_action="ignore",
        quoting=csv.QUOTE_MINIMAL,
    )
    writer.writeheader()
    writer.writerow(
        {
            "id": group.group_id,
            "name": group.name,
            "style": group.style,
            "level": group.level,
            "hall": group.hall.hall_id,
        }
    )
    return buffer.getvalue()


def import_groups_from_json(text):
    data = json.loads(text)
    groups = []
    for record in data:
        group = Group(
            group_id=record["id"],
            name=record["name"],
            style=record["style"],
            level=record["level"],
            hall=Hall(hall_id=record["hall"]),
        )
        groups.append(group)
    return groups


def import_groups_from_csv(text):
    buffer = StringIO(text)
    reader = csv.DictReader(buffer)
    groups = []
    for record in reader:
        group = Group(
            group_id=record["id"],
            name=record["name"],
            style=record["style"],
            level=record["level"],
            hall=Hall(hall_id=record["hall"]),
        )
        groups.append(group)
    return groups
