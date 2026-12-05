# === Stage 34: Загрузка из файла ===
# Project: DanceStudio
import json
from pathlib import Path


def load_state(path, default):
    """Load saved state from a JSON file, returning a fresh copy of the default state.

    The file may be missing, empty, or contain malformed JSON. In every failure
    case the function returns a copy of ``default`` so the program can start over.
    """
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return copy.deepcopy(default)
    except OSError as exc:
        print(f"Could not read state file '{path}': {exc}")
        return copy.deepcopy(default)

    text = raw.strip()
    if not text:
        return copy.deepcopy(default)

    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        print(f"State file '{path}' is corrupted, ignoring it: {exc}")
        return copy.deepcopy(default)

    if not isinstance(data, dict):
        print(f"State file '{path}' has an unexpected format, ignoring it.")
        return copy.deepcopy(default)

    return data


def save_state(path, state):
    """Write the current state to disk as pretty-printed JSON."""
    try:
        Path(path).write_text(
            json.dumps(state, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    except OSError as exc:
        print(f"Could not save state file '{path}': {exc}")
