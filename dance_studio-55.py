# === Stage 55: Профили пользователей ===
# Project: DanceStudio
import random


class Profile:
    def __init__(self, name, email=None):
        self.id = None
        self.name = name
        self.email = email
        self.active = False
        self.booked_sessions = set()

    def __repr__(self):
        return f"Profile(id={self.id}, name={self.name!r}, active={self.active})"


class ProfileStore:
    def __init__(self):
        self.profiles = {}
        self.active_id = None

    def add(self, profile):
        profile.id = len(self.profiles) + 1
        self.profiles[profile.id] = profile
        if self.active_id is None:
            self.active_id = profile.id
        return profile

    def set_active(self, profile_id):
        if profile_id in self.profiles:
            self.active_id = profile_id
            self.profiles[profile_id].active = True
            return True
        return False

    def get_active(self):
        if self.active_id is None:
            return None
        return self.profiles.get(self.active_id)

    def list(self):
        return list(self.profiles.values())


def demo_profiles():
    store = ProfileStore()
    for p in (Profile("Daria", "daria@mail.com"), Profile("Ivan", "ivan@mail.com")):
        store.add(p)
    store.set_active(2)
    return store


if __name__ == "__main__":
    store = demo_profiles()
    active = store.get_active()
    print(f"active profile: {active}")
    print("available profiles:")
    for p in store.list():
        print(f"  {p.id}. {p.name} {p.email} active={p.active}")
    store.set_active(1)
    print("switched to:", store.get_active())
