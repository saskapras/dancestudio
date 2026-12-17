# === Stage 53: Пошаговый ввод ===
# Project: DanceStudio
def ask_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def ask_choice(prompt, options):
    while True:
        raw = input(prompt).strip().lower()
        if raw in options:
            return raw
        print(f"Invalid choice. Pick one of: {', '.join(options)}")


def create_group(studios, halls):
    print("\n--- Create a new dance group ---")
    name = ask_non_empty("Group name: ")

    styles = ["hiphop", "jazz", "contemporary", "latin", "ballroom", "techno"]
    style = ask_choice("Style: ", styles)

    levels = ["beginner", "intermediate", "advanced"]
    level = ask_choice("Level: ", levels)

    hall = None
    while hall is None:
        hall_names = [h.name for h in halls]
        hall_prompt = f"Assign a hall (names: {', '.join(hall_names)}, 'none' for none): "
        hall = ask_choice(hall_prompt, hall_names + ["none"])
        if hall == "none":
            hall = None
        else:
            hall = next(h for h in halls if h.name == hall)

    group = Group(name=name, style=style, level=level, hall=hall)
    print(f"Created group '{group.name}' ({group.style}, {group.level}).")
    return group


def save_group(group, studios):
    for studio in studios:
        if group.name not in studio.groups:
            studio.add_group(group)
            print(f"Saved '{group.name}' into studio '{studio.name}'.")
            return
    print(f"Studio '{studio.name}' does not exist. Cannot save the group.")
