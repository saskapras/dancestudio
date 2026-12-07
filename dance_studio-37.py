# === Stage 37: Миграции схемы ===
# Project: DanceStudio
"""
DanceStudio - database schema migration chain.

This module provides a chain of migration functions that transform the
schema between consecutive versions. Each migration receives the current
schema and returns a new schema, so migrations can be applied in sequence.
"""


def migrate_v1_to_v2(schema):
    """Add the 'level' field to every group record.

    In version 1 a group only stored name, style and hall. Version 2
    introduces the notion of a difficulty level (BEGINNER, INTERMEDIATE,
    ADVANCED). The field is back-filled with 'BEGINNER' for legacy data.
    """
    new_groups = []
    for group in schema.get("groups", []):
        new_group = dict(group)
        new_group.setdefault("level", "BEGINNER")
        new_groups.append(new_group)
    schema["groups"] = new_groups
    schema["version"] = "v2"
    return schema


def migrate_v2_to_v3(schema):
    """Rename the 'hall' field to 'hall_name' and add a 'capacity' field."""
    new_groups = []
    for group in schema.get("groups", []):
        new_group = dict(group)
        new_group["hall_name"] = new_group.pop("hall", "Studio Hall")
        new_group.setdefault("capacity", 20)
        new_groups.append(new_group)
    schema["groups"] = new_groups
    schema["version"] = "v3"
    return schema


def migrate_v3_to_v4(schema):
    """Normalize the dance style field to lowercase."""
    new_groups = []
    for group in schema.get("groups", []):
        new_group = dict(group)
        new_group["style"] = new_group["style"].lower()
        new_groups.append(new_group)
    schema["groups"] = new_groups
    schema["version"] = "v4"
    return schema


MIGRATIONS = {
    "v1": migrate_v1_to_v2,
    "v2": migrate_v2_to_v3,
    "v3": migrate_v3_to_v4,
}


def apply_migrations(schema, target_version):
    """Apply the migration chain up to the requested target version.

    The function starts from the schema's current version and applies
    each migration in sequence until it reaches target_version.
    """
    current_version = schema.get("version", "v1")
    if current_version == target_version:
        return schema
    while current_version in MIGRATIONS:
        schema = MIGRATIONS[current_version](schema)
        current_version = schema.get("version", current_version)
        if current_version == target_version:
            break
        if current_version not in MIGRATIONS:
            raise ValueError(
                f"No migration available from version {current_version}"
            )
    if schema.get("version") != target_version:
        raise ValueError(
            f"Cannot migrate to {target_version} from {current_version}"
        )
    return schema


if __name__ == "__main__":
    sample_schema = {
        "version": "v1",
        "groups": [
            {"name": "Salsa Squad", "style": "Salsa", "hall": "Hall A"},
            {"name": "Jazz Line", "style": "Jazz", "hall": "Hall B"},
        ],
    }
    migrated = apply_migrations(sample_schema, "v4")
    for group in migrated["groups"]:
        print(group)
    print("Final version:", migrated["version"])
