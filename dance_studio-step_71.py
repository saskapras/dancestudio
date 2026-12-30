# === Stage 71: Система плагинов ===
# Project: DanceStudio
"""DanceStudio plugin system: registry of extension functions and their invocation."""
from __future__ import annotations


PLUGIN_REGISTRY: dict[str, list[str]] = {}


def register_plugin(name: str, plugin_function: str) -> None:
    PLUGIN_REGISTRY.setdefault(name, []).append(plugin_function)


def unregister_plugin(name: str, plugin_function: str) -> None:
    PLUGIN_REGISTRY.setdefault(name, []).remove(plugin_function)


def get_registered_plugins() -> dict[str, list[str]]:
    return dict(PLUGIN_REGISTRY)


def is_plugin_registered(name: str, plugin_function: str) -> bool:
    return plugin_function in PLUGIN_REGISTRY.get(name, [])


def invoke_plugin(name: str, plugin_function: str, *args, **kwargs) -> object:
    if not is_plugin_registered(name, plugin_function):
        raise ValueError(f"Plugin '{plugin_function}' is not registered for '{name}'")
    plugin = getattr(__import__(plugin_function, fromlist=[plugin_function]), plugin_function)
    return plugin(*args, **kwargs)


def list_available_plugins() -> list[str]:
    return list(PLUGIN_REGISTRY.keys())


if __name__ == "__main__":
    def double_count(count: int) -> int:
        return count * 2

    register_plugin("counting", "counting_module.double_count")

    print("Registered plugins:", list_available_plugins())
    print("Is 'double_count' registered?", is_plugin_registered("counting", "double_count"))
    result = invoke_plugin("counting", "double_count", 21)
    print("Invoke 'double_count(21)' =", result)

    unregister_plugin("counting", "double_count")
    print("After unregister, is 'double_count' registered?", is_plugin_registered("counting", "double_count"))
