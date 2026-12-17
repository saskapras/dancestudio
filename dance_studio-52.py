# === Stage 52: Шаблоны записей ===
# Project: DanceStudio
from dataclasses import dataclass, field, asdict


@dataclass
class DanceGroup:
    """Represents a dance group belonging to a specific hall and style."""

    name: str
    style: str
    level: str
    hall: str

    def summary(self):
        return f"{self.name} ({self.style}, level {self.level}, hall {self.hall})"


def make_group(name, style, level, hall):
    """Factory that quickly creates a DanceGroup instance."""
    return DanceGroup(name=name, style=style, level=level, hall=hall)


@dataclass
class GroupWithRoster(DanceGroup):
    """DanceGroup extended with a roster of members.

    Reuses the base fields (name, style, level, hall) and overrides
    the constructor to accept an optional list of member names.
    """

    members: list = field(default_factory=list)

    def add_member(self, member_name):
        if member_name not in self.members:
            self.members.append(member_name)
        return self

    def total_members(self):
        return len(self.members)

    def roster(self):
        return [self.summary(), f"members: {', '.join(self.members)}"]


def make_group_with_roster(name, style, level, hall, members=None):
    """Factory that creates a GroupWithRoster and adds the given members."""
    group = GroupWithRoster(name=name, style=style, level=level, hall=hall)
    if members:
        for member in members:
            group.add_member(member)
    return group


if __name__ == "__main__":
    beginner_jazz = make_group("Sunset Jazz", "Jazz", "Beginner", "Hall-A")
    print(beginner_jazz.summary())

    advanced_contemporary = make_group_with_roster(
        name="Neon Contemporary",
        style="Contemporary",
        level="Advanced",
        hall="Hall-B",
        members=["Alice", "Bob", "Carol"],
    )
    for line in advanced_contemporary.roster():
        print(line)
    print(f"total members: {advanced_contemporary.total_members()}")
    print(asdict(advanced_contemporary))
