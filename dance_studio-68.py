# === Stage 68: Генератор демо-данных ===
# Project: DanceStudio
import random
import string


def _id_generator(prefix, count, rng):
    tokens = []
    for _ in range(count):
        length = rng.randint(3, 8)
        body = "".join(rng.choice(string.ascii_lowercase) for _ in range(length))
        tokens.append(f"{prefix}-{body}-{rng.randint(1000, 9999)}")
    return tokens


def generate_dance_studio(seed, num_groups=120, num_classes=400):
    rng = random.Random(seed)
    styles = ["hip-hop", "jazz", "ballet", "contemporary", "salsa", "breakdance", "latin", "kpop"]
    levels = ["beginner", "intermediate", "advanced"]
    halls = ["hall-a", "hall-b", "hall-c", "hall-d", "hall-e"]

    group_names = [
        "Rhythm", "Groove", "Velocity", "Luna", "Phoenix", "Echo", "Nova",
        "Spectrum", "Pulse", "Cascade", "Mirage", "Fusion", "Ember", "Vortex",
        "Harmony", "Aurora", "Zenith", "Crimson", "Onyx", "Breeze",
    ]

    classes = []
    base_day = 1
    base_hour = 10
    for i in range(num_classes):
        style = rng.choice(styles)
        level = rng.choice(levels)
        group_name = group_names[rng.randint(0, len(group_names) - 1)]
        hall = rng.choice(halls)
        day_offset = rng.randint(0, 13)
        hour_offset = rng.randint(0, 8)
        minute = rng.choice([0, 15, 30, 45])
        classes.append({
            "id": f"class-{rng.randint(1000, 9999)}",
            "style": style,
            "level": level,
            "group_name": group_name,
            "hall": hall,
            "day": base_day + day_offset,
            "hour": base_hour + hour_offset,
            "minute": minute,
        })

    return {
        "seed": seed,
        "groups": _id_generator("grp", num_groups, rng),
        "classes": _id_generator("cls", num_classes, rng),
        "classes_detail": classes,
    }
