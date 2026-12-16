# === Stage 51: Алиасы команд ===
# Project: DanceStudio
from datetime import datetime


class CommandRegistry:
    """Stores user-facing command aliases and their canonical names."""

    def __init__(self):
        self._aliases = {}
        self._commands = {}

    def register(self, command_name, aliases):
        """Register a command with one or more aliases."""
        if not isinstance(aliases, (list, tuple)) or not aliases:
            raise ValueError("aliases must be a non-empty list or tuple")
        for alias in aliases:
            if not isinstance(alias, str) or not alias.strip():
                raise ValueError("aliases must be non-empty strings")
        self._commands[command_name] = aliases
        for alias in aliases:
            self._aliases[alias.strip().lower()] = command_name

    def resolve(self, user_input):
        """Return the canonical command name for a user input, or None."""
        if not isinstance(user_input, str):
            return None
        normalized = user_input.strip().lower()
        if normalized in self._aliases:
            return self._aliases[normalized]
        return None

    def list_commands(self):
        """Return a sorted list of command names."""
        return sorted(self._commands)


COMMANDS = CommandRegistry()


def register_command(name, aliases):
    COMMANDS.register(name, aliases)


def resolve_command(user_input):
    return COMMANDS.resolve(user_input)


def list_commands():
    return COMMANDS.list_commands()


register_command("groups", ["groups", "g", "list groups", "list"])
register_command("halls", ["halls", "h", "list halls", "listhalls"])
register_command("schedule", ["schedule", "sched", "lessons", "lesson"])
register_command("tickets", ["tickets", "t", "abonements", "abonement"])
register_command("quit", ["quit", "q", "exit"])
register_command("help", ["help", "?", "h?"])


if __name__ == "__main__":
    for alias in ["g", "halls", "schedule", "t", "q", "groups", "help"]:
        print(f"'{alias}' -> {resolve_command(alias)}")
    print("Available commands:", list_commands())
