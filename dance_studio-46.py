# === Stage 46: Интерактивное меню ===
# Project: DanceStudio
GROUP_MENU_COMMANDS = {
    "list": "list all groups",
    "add": "add a new group",
    "detail": "show group details",
    "exit": "exit group menu",
}


def _print_menu():
    print("DanceStudio - Group Commands")
    for key, description in GROUP_MENU_COMMANDS.items():
        print(f"  {key}: {description}")


def prompt_command():
    return input("Command: ").strip().lower()


def display_group(group):
    print(f"Name: {group.name}")
    print(f"Style: {group.style}")
    print(f"Level: {group.level}")
    print(f"Hall: {group.hall}")


def handle_list(groups):
    if not groups:
        print("No groups registered.")
        return
    print("Registered groups:")
    for group in groups:
        print(f"  - {group.name} ({group.style}, {group.level}, hall {group.hall})")


def handle_add(groups):
    name = input("Group name: ").strip()
    style = input("Style: ").strip()
    level = input("Level: ").strip()
    hall = input("Hall: ").strip()
    group = Group(name, style, level, hall)
    groups.append(group)
    print(f"Group '{name}' added.")


def handle_detail(groups):
    name = input("Group name: ").strip()
    for group in groups:
        if group.name == name:
            display_group(group)
            return
    print(f"Group '{name}' not found.")


def run_group_menu(groups):
    while True:
        command = prompt_command()
        if command not in GROUP_MENU_COMMANDS:
            print("Unknown command. Try again.")
            continue
        if command == "list":
            handle_list(groups)
        elif command == "add":
            handle_add(groups)
        elif command == "detail":
            handle_detail(groups)
        elif command == "exit":
            print("Exiting group menu.")
            break
