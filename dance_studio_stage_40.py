# === Stage 40: Табличный вывод ===
# Project: DanceStudio
import textwrap

def format_schedule_table(groups, columns=("group", "style", "level", "hall", "time")):
    wrapped = {}
    for group in groups:
        wrapped[group["id"]] = []
        for col in columns:
            value = group.get(col, "")
            wrapped[group["id"]].append(textwrap.shorten(value, width=max(len(col), 12)))
    widths = [len(col) for col in columns]
    for g_id, row in wrapped.items():
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(value))

    header = " | ".join(col.ljust(widths[index]) for index, col in enumerate(columns))
    separator = "-+-".join("-" * widths[index] for index in range(len(columns)))

    print(header)
    print(separator)
    for g_id in sorted(wrapped.keys()):
        print(" | ".join(str(value).ljust(widths[index]) for index, value in enumerate(wrapped[g_id])))

def format_lesson_table(lessons, columns=("group", "day", "time", "hall")):
    wrapped = {}
    for lesson in lessons:
        wrapped[lesson["id"]] = []
        for col in columns:
            value = lesson.get(col, "")
            wrapped[lesson["id"]].append(textwrap.shorten(value, width=max(len(col), 10)))
    widths = [len(col) for col in columns]
    for l_id, row in wrapped.items():
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(value))

    header = " | ".join(col.ljust(widths[index]) for index, col in enumerate(columns))
    separator = "-+-".join("-" * widths[index] for index in range(len(columns)))

    print(header)
    print(separator)
    for l_id in sorted(wrapped.keys()):
        print(" | ".join(str(value).ljust(widths[index]) for index, value in enumerate(wrapped[l_id])))
