# === Stage 42: Цветной вывод ===
# Project: DanceStudio
import os


def _color_enabled():
    return os.environ.get("NO_COLOR") is None


_COLORS = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
    "bg_black": "\033[40m",
    "bg_green": "\033[42m",
    "bg_yellow": "\033[43m",
    "bg_red": "\033[41m",
}


class Painter:
    def __init__(self):
        self._enabled = _color_enabled()

    def _wrap(self, color, text):
        if not self._enabled:
            return text
        return f"{_COLORS.get(color, '')}{text}{_COLORS['reset']}"

    def title(self, text):
        return self._wrap("bold", self._wrap("cyan", text))

    def subtitle(self, text):
        return self._wrap("bold", self._wrap("green", text))

    def highlight(self, text):
        return self._wrap("yellow", text)

    def accent(self, text):
        return self._wrap("magenta", text)

    def info(self, text):
        return self._wrap("dim", text)

    def ok(self, text):
        return self._wrap("green", text)

    def warn(self, text):
        return self._wrap("yellow", text)

    def error(self, text):
        return self._wrap("red", text)

    def on_bg(self, color, text):
        return self._wrap(color, self._wrap("bg_black", text))


def paint(text):
    return Painter().title(text)
