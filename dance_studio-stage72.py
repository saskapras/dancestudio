# === Stage 72: События приложения ===
# Project: DanceStudio
import uuid

SUBSCRIPTION_REGISTRY = {}


def subscribe(event_name, handler):
    key = (event_name, id(event_name))
    SUBSCRIPTION_REGISTRY[key] = handler


def unsubscribe(event_name, handler):
    key = (event_name, id(event_name))
    if key in SUBSCRIPTION_REGISTRY:
        del SUBSCRIPTION_REGISTRY[key]


def dispatch(event_name, *args, **kwargs):
    for key, handler in list(SUBSCRIPTION_REGISTRY.values()):
        handler(event_name, *args, **kwargs)


class Group:
    def __init__(self, name, style, level, hall):
        self.id = str(uuid.uuid4())
        self.name = name
        self.style = style
        self.level = level
        self.hall = hall
        self._listeners = []

    def add_listener(self, listener):
        self._listeners.append(listener)

    def remove_listener(self, listener):
        if listener in self._listeners:
            self._listeners.remove(listener)

    def _notify(self, event_name, *args, **kwargs):
        for listener in list(self._listeners):
            listener(event_name, self, *args, **kwargs)

    def set_name(self, name):
        self.name = name
        self._notify("group.name_changed", self)

    def set_style(self, style):
        self.style = style
        self._notify("group.style_changed", self)

    def set_level(self, level):
        self.level = level
        self._notify("group.level_changed", self)

    def set_hall(self, hall):
        self.hall = hall
        self._notify("group.hall_changed", self)

    def __repr__(self):
        return (f"Group(id={self.id!r}, name={self.name!r}, "
                f"style={self.style!r}, level={self.level!r}, hall={self.hall!r})")


def create_group(name, style, level, hall):
    group = Group(name, style, level, hall)
    dispatch("group.created", group)
    return group


def update_group(group, field, value):
    getattr(group, f"set_{field}")(value)
    dispatch(f"group.{field}_changed", group)
