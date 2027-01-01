# === Stage 76: Версия и список изменений ===
# Project: DanceStudio
VERSION = "1.0.0"

CHANGES = [
    {"version": "1.0.0", "date": "2024-06-01", "notes": "Initial release: groups, rooms, schedule, and packages."},
    {"version": "1.0.1", "date": "2024-06-15", "notes": "Added level field to group entity."},
    {"version": "1.0.2", "date": "2024-07-01", "notes": "Added package (abonement) support."},
]


def print_project_info() -> None:
    print(f"DanceStudio version: {VERSION}")
    print("Project changes:")
    for change in CHANGES:
        print(f"  {change['version']} ({change['date']}): {change['notes']}")
