# === Stage 56: Роли доступа ===
# Project: DanceStudio
class Role:
    def __init__(self, name, permissions):
        self.name = name
        self.permissions = permissions

    def has_permission(self, permission):
        return permission in self.permissions


class Reader(Role):
    def __init__(self):
        super().__init__("reader", {"read"})


class Editor(Role):
    def __init__(self):
        super().__init__("editor", {"read", "write"})


class Admin(Role):
    def __init__(self):
        super().__init__("admin", {"read", "write", "manage"})


def check_permission(user, permission):
    if user is None:
        return False
    return user.has_permission(permission)


def can_read(user):
    return check_permission(user, "read")


def can_write(user):
    return check_permission(user, "write")


def can_manage(user):
    return check_permission(user, "manage")


def authorize(user, action):
    if action == "read":
        return can_read(user)
    elif action == "write":
        return can_write(user)
    elif action == "manage":
        return can_manage(user)
    return False
