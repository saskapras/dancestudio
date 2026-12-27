# === Stage 67: Индексы по полям ===
# Project: DanceStudio
from collections import defaultdict


class Index:
    """A simple helper that stores and retrieves values by key."""

    def __init__(self):
        self._store = {}

    def put(self, key, value):
        self._store[key] = value

    def get(self, key):
        return self._store.get(key)

    def remove(self, key):
        self._store.pop(key, None)

    def keys(self):
        return self._store.keys()


class GroupIndex:
    """Indexes dance groups by title and by style for fast lookups."""

    def __init__(self):
        self._by_title = Index()
        self._by_style = Index()

    def add_group(self, group):
        self._by_title.put(group["id"], group["title"])
        self._by_style.put(group["id"], group["style"])

    def remove_group(self, group_id):
        self._by_title.remove(group_id)
        self._by_style.remove(group_id)

    def get_title(self, group_id):
        return self._by_title.get(group_id)

    def get_style(self, group_id):
        return self._by_style.get(group_id)

    def find_by_title(self, title):
        return [gid for gid in self._by_title.keys() if self._by_title.get(gid) == title]

    def find_by_style(self, style):
        return [gid for gid in self._by_style.keys() if self._by_style.get(gid) == style]

    def find_by_title_contains(self, needle):
        return [
            gid for gid in self._by_title.keys() if needle in self._by_title.get(gid, "")
        ]

    def find_by_style_contains(self, needle):
        return [
            gid for gid in self._by_style.keys() if needle in self._by_style.get(gid, "")
        ]
