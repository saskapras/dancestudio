# === Stage 61: Тесты запросов ===
# Project: DanceStudio
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class GroupFilter:
    name_contains: Optional[str] = None
    style: Optional[str] = None
    level: Optional[str] = None
    hall: Optional[str] = None

    def matches(self, group: "DanceGroup") -> bool:
        if self.name_contains is not None:
            if self.name_contains.lower() not in group.name.lower():
                return False
        if self.style is not None and group.style != self.style:
            return False
        if self.level is not None and group.level != self.level:
            return False
        if self.hall is not None and group.hall != self.hall:
            return False
        return True


@dataclass
class DanceGroup:
    name: str
    style: str
    level: str
    hall: str


def filter_groups(groups: List[DanceGroup], filter: GroupFilter) -> List[DanceGroup]:
    return [group for group in groups if filter.matches(group)]


def sort_groups(groups: List[DanceGroup], key: str, reverse: bool = False) -> List[DanceGroup]:
    key_map = {
        "name": "name",
        "style": "style",
        "level": "level",
        "hall": "hall",
    }
    if key not in key_map:
        raise ValueError(f"Unknown sort key: {key}")
    return sorted(groups, key=lambda g: getattr(g, key_map[key]), reverse=reverse)


def search_groups(groups: List[DanceGroup], query: str) -> List[DanceGroup]:
    query = query.lower()
    return [
        group
        for group in groups
        if query in group.name.lower()
        or query in group.style.lower()
        or query in group.level.lower()
        or query in group.hall.lower()
    ]


def sort_schedule(
    items: List[dict],
    by_hall: bool = True,
    by_time: bool = True,
) -> List[dict]:
    def sort_key(item):
        time_str = item.get("start_time", "")
        time_parts = time_str.split(":")
        time_key = (int(time_parts[0]), int(time_parts[1])) if len(time_parts) == 2 else (0, 0)
        return (
            (not item["hall"]) if by_hall else 0,
            (not time_key[0]) if by_hall else 0,
            time_key,
        )
    return sorted(items, key=sort_key)
