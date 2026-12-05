# === Stage 33: Сохранение в файл ===
# Project: DanceStudio
import json
import os
import tempfile


class StatePersistence:
    """Save and load the studio state to a local JSON file with atomic writes."""

    def __init__(self, path):
        self.path = path

    def save(self, state):
        directory = os.path.dirname(self.path) or "."
        fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".dancestudio_", suffix=".json")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
                json.dump(state, tmp_file, ensure_ascii=False, indent=2)
                tmp_file.flush()
                os.fsync(tmp_file.fileno())
            os.replace(tmp_path, self.path)
        except Exception:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            raise

    def load(self):
        if not os.path.exists(self.path):
            return {}
        with open(self.path, "r", encoding="utf-8") as data_file:
            return json.load(data_file)


def load_or_default(path, default):
    persistence = StatePersistence(path)
    return persistence.load() if os.path.exists(path) else default
