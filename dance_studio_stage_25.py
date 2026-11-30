# === Stage 25: Что требует внимания ===
# Project: DanceStudio
from datetime import datetime


class AttentionSummary:
    """Builds a report of dance-session records that need attention."""

    def __init__(self, sessions):
        self.sessions = list(sessions)

    def _now(self):
        return datetime.now()

    def _expired(self):
        return [s for s in self.sessions if s.get("end") is not None and s["end"] < self._now()]

    def _stuck(self):
        return [s for s in self.sessions if s.get("start") is not None and s.get("end") is None]

    def _incomplete(self):
        return [
            s
            for s in self.sessions
            if not s.get("title") or not s.get("style") or not s.get("level")
        ]

    def expired(self):
        return self._expired()

    def stuck(self):
        return self._stuck()

    def incomplete(self):
        return self._incomplete()

    def summary(self):
        return {
            "expired": self.expired(),
            "stuck": self.stuck(),
            "incomplete": self.incomplete(),
        }

    def render(self):
        items = [
            ("Expired", self.expired()),
            ("Stuck", self.stuck()),
            ("Incomplete", self.incomplete()),
        ]
        lines = ["Attention needed:", ""]
        for title, group in items:
            if not group:
                lines.append(f"- {title}: none")
                lines.append("")
                continue
            lines.append(f"- {title}: {len(group)} record(s)")
            for session in group:
                session_id = session.get("id", "?")
                title_value = session.get("title", "?")
                lines.append(f"    * {session_id}: {title_value}")
            lines.append("")
        return "\n".join(lines).rstrip()
