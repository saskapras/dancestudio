# === Stage 41: Карточка записи ===
# Project: DanceStudio
from datetime import date


class Group:
    def __init__(self, group_id, name, style, level, hall):
        self.group_id = group_id
        self.name = name
        self.style = style
        self.level = level
        self.hall = hall
        self.sessions = []

    def add_session(self, session):
        self.sessions.append(session)

    def session_count(self):
        return len(self.sessions)

    def format_card(self, today=None):
        if today is None:
            today = date.today()
        lines = []
        lines.append("=" * 40)
        lines.append(f"Group: {self.name}")
        lines.append(f"ID:    {self.group_id}")
        lines.append(f"Style: {self.style}")
        lines.append(f"Level: {self.level}")
        lines.append(f"Hall:  {self.hall}")
        lines.append("-" * 40)
        lines.append(f"Sessions ({self.session_count()}):")
        for session in self.sessions:
            lines.append(f"  - {session.format_line(today)}")
        return "\n".join(lines)
