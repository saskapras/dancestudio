# === Stage 75: Самопроверка ===
# Project: DanceStudio
def report_readiness(studio):
    total_groups = len(studio.groups)
    total_halls = len(studio.halls)
    total_classes = sum(len(g.schedule) for g in studio.groups)
    booked_slots = 0
    for group in studio.groups:
        for slot in group.schedule:
            if slot.is_booked:
                booked_slots += 1
    open_slots = total_classes - booked_slots
    total_slots = total_classes
    subscription_holders = len(studio.subscription_holders)
    lines = []
    lines.append("DanceStudio Readiness Report")
    lines.append("=" * 30)
    lines.append(f"Total groups: {total_groups}")
    lines.append(f"Total halls: {total_halls}")
    lines.append(f"Total classes scheduled: {total_classes}")
    lines.append(f"Booked slots: {booked_slots}")
    lines.append(f"Open slots: {open_slots}")
    lines.append(f"Subscription holders: {subscription_holders}")
    if total_classes == 0:
        status = "incomplete"
    elif subscription_holders == 0:
        status = "partial"
    else:
        status = "ready"
    lines.append(f"Overall status: {status}")
    return "\n".join(lines)


def self_check(studio):
    checks = []
    checks.append(("Groups defined", total_groups > 0))
    checks.append(("Halls defined", total_halls > 0))
    checks.append(("Schedule populated", total_classes > 0))
    checks.append(("Subscriptions active", subscription_holders > 0))
    for name, passed in checks:
        print(f"[{'PASS' if passed else 'FAIL'}] {name}")
    all_passed = all(passed for _, passed in checks)
    print("\n" + report_readiness(studio))
    return all_passed


if __name__ == "__main__":
    pass


class DanceStudio:
    def __init__(self):
        self.groups = []
        self.halls = []
        self.subscription_holders = []


studio = DanceStudio()
studio.groups.append("Salsa")
studio.halls.append("Main Hall")
studio.groups[-1].schedule.append("Monday 18:00")
studio.groups[-1].schedule.append("Wednesday 18:00")
studio.subscription_holders.append("Alice")
print(self_check(studio))
