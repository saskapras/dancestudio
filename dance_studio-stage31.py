# === Stage 31: Экспорт в CSV ===
# Project: DanceStudio
import csv
import io

def to_csv_string(groups):
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL)
    writer.writerow(["name", "style", "level", "hall"])
    for group in groups:
        writer.writerow([group["name"], group["style"], group["level"], group["hall"]])
    return buffer.getvalue()

def to_csv_string_with_lessons(groups, lessons):
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL)
    writer.writerow(["name", "style", "level", "hall"])
    for group in groups:
        writer.writerow([group["name"], group["style"], group["level"], group["hall"]])
    writer.writerow([])
    writer.writerow(["group", "lesson_title", "day", "time", "cost"])
    for group in groups:
        for lesson in lessons:
            writer.writerow([
                group["name"],
                lesson["title"],
                lesson["day"],
                lesson["time"],
                lesson["cost"],
            ])
    return buffer.getvalue()

def csv_string_to_groups(csv_text):
    reader = csv.reader(io.StringIO(csv_text))
    rows = list(reader)
    headers = rows[0]
    groups = []
    for row in rows[1:]:
        if len(row) == 0 or row[0] == "":
            continue
        if row[0] in ("group", ""):
            continue
        if len(row) == len(headers):
            groups.append({
                "name": row[0],
                "style": row[1],
                "level": row[2],
                "hall": row[3],
            })
    return groups
