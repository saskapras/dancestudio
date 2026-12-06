# === Stage 36: Восстановление из копии ===
# Project: DanceStudio
import json
import os
from datetime import datetime


class BackupManager:
    BACKUP_SUFFIX = ".bak"

    def __init__(self, data_path):
        self.data_path = data_path

    def save_backup(self):
        backup_path = self.data_path + self.BACKUP_SUFFIX
        with open(self.data_path, "r", encoding="utf-8") as src:
            data = json.load(src)
        with open(backup_path, "w", encoding="utf-8") as dst:
            json.dump(data, dst, indent=2, ensure_ascii=False)
        return backup_path

    def restore(self, backup_path=None):
        if backup_path is None:
            backup_path = self.data_path + self.BACKUP_SUFFIX
        if not os.path.exists(backup_path):
            raise FileNotFoundError("Backup file not found: " + backup_path)
        with open(backup_path, "r", encoding="utf-8") as src:
            data = json.load(src)
        self._validate_structure(data)
        with open(self.data_path, "w", encoding="utf-8") as dst:
            json.dump(data, dst, indent=2, ensure_ascii=False)
        return data

    def _validate_structure(self, data):
        if not isinstance(data, dict):
            raise ValueError("Backup must be a JSON object")
        for key in ("groups", "sessions", "bookings"):
            if key not in data:
                raise ValueError("Missing required key: " + key)
        for group in data["groups"]:
            if not isinstance(group, dict):
                raise ValueError("Each group must be a dict")
            for field in ("id", "name", "style", "level", "hall"):
                if field not in group:
                    raise ValueError("Group " + str(group.get("id", "?")) + " missing field: " + field)
        for session in data["sessions"]:
            if not isinstance(session, dict):
                raise ValueError("Each session must be a dict")
            for field in ("id", "group_id", "date", "time"):
                if field not in session:
                    raise ValueError("Session " + str(session.get("id", "?")) + " missing field: " + field)
        for booking in data["bookings"]:
            if not isinstance(booking, dict):
                raise ValueError("Each booking must be a dict")
            for field in ("id", "session_id", "student_id"):
                if field not in booking:
                    raise ValueError("Booking " + str(booking.get("id", "?")) + " missing field: " + field)

    def list_backups(self):
        if not os.path.exists(os.path.dirname(self.data_path)):
            return []
        backups = []
        for filename in os.listdir(os.path.dirname(self.data_path)):
            if filename.endswith(self.BACKUP_SUFFIX):
                backups.append(os.path.join(os.path.dirname(self.data_path), filename))
        backups.sort(key=lambda path: os.path.getmtime(path), reverse=True)
        return backups
