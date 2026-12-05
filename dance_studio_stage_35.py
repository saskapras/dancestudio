# === Stage 35: Ротация резервных копий ===
# Project: DanceStudio
"""DanceStudio stage 35: rotating data backups.

Stores only the last N backup files for the studio data file.
"""

import os
import shutil
import time

BACKUP_DIR = "backups"
MAX_BACKUPS = 10
DATA_FILE = "dance_studio_data.json"


def _backup_path(source):
    return os.path.join(BACKUP_DIR, "backup_%s" % time.strftime("%Y%m%d_%H%M%S"))


def backup_data(data_file, max_backups=MAX_BACKUPS):
    """Create a timestamped copy of data_file and rotate old backups.

    Keeps at most ``max_backups`` files per run. Returns the list of
    backup file names that still exist after rotation.
    """
    if not os.path.exists(data_file):
        return []

    os.makedirs(BACKUP_DIR, exist_ok=True)
    target = _backup_path(data_file)
    shutil.copy2(data_file, target)

    backups = [
        name for name in os.listdir(BACKUP_DIR) if name.startswith("backup_")
    ]
    backups.sort(reverse=True)

    for name in backups[max_backups:]:
        try:
            os.remove(os.path.join(BACKUP_DIR, name))
        except OSError:
            pass

    return backups


def list_backups(directory=BACKUP_DIR):
    return sorted(
        name for name in os.listdir(directory) if name.startswith("backup_")
    )


def restore_latest(data_file, directory=BACKUP_DIR):
    backups = list_backups(directory)
    if not backups:
        return None
    latest = backups[-1]
    shutil.copy2(os.path.join(directory, latest), data_file)
    return latest


if __name__ == "__main__":
    print("Backups before:", list_backups())
    backup_data(DATA_FILE)
    backup_data(DATA_FILE)
    print("Backups after:", list_backups())
    print("Latest:", restore_latest(DATA_FILE))
