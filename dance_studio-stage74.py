# === Stage 74: Демонстрационный сценарий ===
# Project: DanceStudio
def demo():
    from entities import Group, Lesson, DanceStudio

    studio = DanceStudio("DanceStudio")

    group_a = Group("Beginners", style="Jazz", level=1, room="Hall A")
    group_b = Group("Advanced", style="Hip-Hop", level=3, room="Hall B")
    studio.add_group(group_a)
    studio.add_group(group_b)

    jazz = Lesson("Jazz Basics", group_a, monday, 18)
    hip_hop = Lesson("Hip-Hop Flow", group_b, wednesday, 19)
    studio.add_lesson(jazz)
    studio.add_lesson(hip_hop)

    print("Studio:", studio.name)
    print("Groups:")
    for g in studio.groups:
        print(f"  {g.name} | {g.style} | level {g.level} | {g.room}")

    print("Schedule:")
    for lesson in studio.lessons:
        print(f"  {lesson.time.day} {lesson.time.hour:02d}:00 - {lesson.name} ({lesson.group.name})")

    studio.enroll_member(group_a, "Alice")
    studio.enroll_member(group_a, "Bob")
    studio.enroll_member(group_b, "Carlos")

    print("Enrollments:")
    for g in studio.groups:
        for member in g.members:
            print(f"  {g.name}: {member}")

    print("Group size:", group_a.size())
    print("Group capacity:", group_a.capacity())
