# === Stage 73: Вспомогательные функции ===
# Project: DanceStudio
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Dict, Optional


class DanceStyle(Enum):
    KIZOMBHA = "Kizomba"
    SAMBA = "Samba"
    SALSA = "Salsa"
    BALLET = "Ballet"
    CONTEMPORARY = "Contemporary"


class Level(Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"


@dataclass
class Room:
    id: str
    name: str
    capacity: int


@dataclass
class Group:
    id: str
    name: str
    style: DanceStyle
    level: Level
    room: Optional[Room] = None

    @property
    def style_name(self) -> str:
        return self.style.value

    @property
    def level_name(self) -> str:
        return self.level.value


@dataclass
class Lesson:
    id: str
    group_id: str
    date: datetime
    title: str

    @property
    def group(self) -> Optional[Group]:
        return group_registry.get(self.group_id)

    @property
    def group_name(self) -> Optional[str]:
        group = self.group
        return group.name if group else None

    @property
    def group_style(self) -> Optional[str]:
        group = self.group
        return group.style_name if group else None

    @property
    def room(self) -> Optional[Room]:
        group = self.group
        return group.room if group and group.room else None

    def room_name(self) -> Optional[str]:
        room = self.room
        return room.name if room else None


GROUP_REGISTRY: Dict[str, Group] = {}


def register_group(group: Group) -> Group:
    GROUP_REGISTRY[group.id] = group
    return group


def get_group(group_id: str) -> Optional[Group]:
    return GROUP_REGISTRY.get(group_id)


def group_style_key(group: Group) -> str:
    return f"{group.style_name}_L{group.level_name}"


def group_display_name(group: Group) -> str:
    room_part = ""
    if group.room:
        room_part = f" in {group.room.name}"
    return f"{group.name} ({group.style_name}, {group.level_name}{room_part})"


def format_group_summary(group: Group) -> str:
    return group_display_name(group)


def lessons_for_group(group: Group) -> List[Lesson]:
    return [lesson for lesson in LESSON_REGISTRY.values() if lesson.group_id == group.id]


def lessons_for_group_on_day(group: Group, lesson_date: datetime) -> List[Lesson]:
    return [
        lesson for lesson in lessons_for_group(group)
        if lesson.date == lesson_date
    ]


def group_lesson_count(group: Group) -> int:
    return len(lessons_for_group(group))


def group_room_name(group: Group) -> Optional[str]:
    return group.room_name()


def format_group_schedule(group: Group) -> str:
    group_lessons = lessons_for_group(group)
    if not group_lessons:
        return f"No lessons scheduled for {group_display_name(group)}"
    lines = [f"Schedule for {group_display_name(group)}"]
    for lesson in sorted(group_lessons, key=lambda l: l.date):
        room_info = lesson.room_name()
        suffix = f" in {room_info}" if room_info else ""
        lines.append(f"  {lesson.date.date().isoformat()} - {lesson.title}{suffix}")
    return "\n".join(lines)


LESSON_REGISTRY: Dict[str, Lesson] = {}


def register_lesson(lesson: Lesson) -> Lesson:
    LESSON_REGISTRY[lesson.id] = lesson
    return lesson


def get_lesson(lesson_id: str) -> Optional[Lesson]:
    return LESSON_REGISTRY.get(lesson_id)


def all_group_ids() -> List[str]:
    return list(GROUP_REGISTRY.keys())


def all_lesson_ids() -> List[str]:
    return list(LESSON_REGISTRY.keys())


def lessons_by_date(day: datetime) -> List[Lesson]:
    return [lesson for lesson in LESSON_REGISTRY.values() if lesson.date == day]


def lessons_by_style(style_name: str) -> List[Lesson]:
    return [
        lesson for lesson in LESSON_REGISTRY.values()
        if lesson.group_style == style_name
    ]


def lessons_by_room(room_name: str) -> List[Lesson]:
    return [
        lesson for lesson in LESSON_REGISTRY.values()
        if lesson.room_name() == room_name
    ]
