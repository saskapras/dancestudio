# === Stage 64: Проверки на случайных данных ===
# Project: DanceStudio
import random


def generate_random_group(rng, hall_names=("Hall A", "Hall B", "Hall C")):
    names = [
        "Rhythm", "Groove", "Step", "Beat", "Flow",
        "Pulse", "Motion", "Dance", "Sync", "Vibe",
    ]
    styles = ["Jazz", "Hip-Hop", "Latin", "Contemporary", "K-pop"]
    levels = ["Beginner", "Intermediate", "Advanced"]
    return {
        "id": "GRP" + str(rng.randint(1000, 9999)),
        "name": rng.choice(names),
        "style": rng.choice(styles),
        "level": rng.choice(levels),
        "hall": rng.choice(hall_names),
    }


def generate_random_session(rng):
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    hours = [8, 9, 10, 11, 12, 15, 16, 17, 18, 19]
    return {
        "id": "SES" + str(rng.randint(1000, 9999)),
        "day": rng.choice(days),
        "hour": rng.choice(hours),
        "duration": rng.choice([60, 75, 90]),
        "hall": rng.choice(["Hall A", "Hall B", "Hall C"]),
    }


def validate_group(group):
    if not isinstance(group, dict):
        return False, "group must be a dict"
    required = {"id", "name", "style", "level", "hall"}
    if not required.issubset(group.keys()):
        return False, "group missing required fields"
    if not group["name"].strip():
        return False, "group name is empty"
    if not isinstance(group["id"], str) or not group["id"]:
        return False, "group id is empty"
    if group["level"] not in ("Beginner", "Intermediate", "Advanced"):
        return False, "invalid level"
    return True, "ok"


def validate_session(session):
    if not isinstance(session, dict):
        return False, "session must be a dict"
    required = {"id", "day", "hour", "duration", "hall"}
    if not required.issubset(session.keys()):
        return False, "session missing required fields"
    if not isinstance(session["id"], str) or not session["id"]:
        return False, "session id is empty"
    if session["hour"] < 0 or session["hour"] > 23:
        return False, "invalid hour"
    if session["duration"] not in (60, 75, 90):
        return False, "invalid duration"
    return True, "ok"


if __name__ == "__main__":
    seed = 20250614
    rng = random.Random(seed)
    print("=== Generating random groups ===")
    for _ in range(10):
        g = generate_random_group(rng)
        ok, msg = validate_group(g)
        print(f"{g['id']:10} {g['name']:10} {g['style']:10} "
              f"{g['level']:12} {g['hall']:8} -> {msg}")
    print("\n=== Generating random sessions ===")
    for _ in range(10):
        s = generate_random_session(rng)
        ok, msg = validate_session(s)
        print(f"{s['id']:10} {s['day']:4} {s['hour']:2}:00 "
              f"{s['duration']:3}m {s['hall']:8} -> {msg}")
