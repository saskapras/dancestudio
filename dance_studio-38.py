# === Stage 38: Отчёт в Markdown ===
# Project: DanceStudio
import datetime


def render_markdown_table(rows, headers):
    """Render a list of row tuples as a Markdown table string."""
    lines = []
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
    for row in rows:
        lines.append("| " + " | ".join(str(cell) for cell in row) + " |")
    return "\n".join(lines)


def export_schedules_markdown(study_groups):
    """Export all class schedules as a Markdown table.

    Each study group is expected to expose:
      - title, style, level, hall
      - classes: list of objects with day, start_time, end_time
    """
    headers = ["Group", "Style", "Level", "Hall", "Day", "Start", "End"]
    table_rows = []

    for group in study_groups:
        table_rows.append([
            group.title,
            group.style,
            group.level,
            group.hall,
        ])

        for cls in group.classes:
            day = cls.day.strftime("%A") if hasattr(cls.day, "strftime") else str(cls.day)
            table_rows.append([
                day,
                cls.start_time.strftime("%H:%M") if hasattr(cls.start_time, "strftime") else str(cls.start_time),
                cls.end_time.strftime("%H:%M") if hasattr(cls.end_time, "strftime") else str(cls.end_time),
            ])

    return render_markdown_table(table_rows, headers)


def export_attendance_markdown(study_groups, attendance_map):
    """Export attendance counts per group per class as a Markdown table.

    attendance_map: dict keyed by (group_id, class_id) -> number of attendees.
    """
    headers = ["Group", "Class", "Attendees"]
    table_rows = []

    for group in study_groups:
        for cls in group.classes:
            key = (group.id, cls.id)
            attendees = attendance_map.get(key, 0)
            table_rows.append([
                group.title,
                cls.title,
                str(attendees),
            ])

    return render_markdown_table(table_rows, headers)


def export_payments_markdown(students, payments_map):
    """Export payment summary per student as a Markdown table.

    students: list of objects with id and name.
    payments_map: dict keyed by student_id -> list of dicts with
                  date, amount, and status fields.
    """
    headers = ["Student", "Date", "Amount", "Status"]
    table_rows = []

    for student in students:
        payments = payments_map.get(student.id, [])
        for payment in payments:
            date = payment["date"]
            if hasattr(date, "strftime"):
                date = date.strftime("%Y-%m-%d")
            table_rows.append([
                student.name,
                str(date),
                str(payment["amount"]),
                payment.get("status", ""),
            ])

    return render_markdown_table(table_rows, headers)
