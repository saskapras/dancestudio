# === Stage 39: HTML-отчёт ===
# Project: DanceStudio
import html
from datetime import datetime


def _escape(value):
    return html.escape(str(value))


def render_schedule_report(schedule, title="DanceStudio Schedule"):
    lines = []
    lines.append("<!DOCTYPE html>")
    lines.append("<html lang='en'><head><meta charset='utf-8'>")
    lines.append(f"<title>{_escape(title)}</title></head><body>")
    lines.append(f"<h1>{_escape(title)}</h1>")
    lines.append(f"<p>Generated: {_escape(datetime.now().isoformat())}</p>")
    lines.append("<table border='1' cellpadding='5'>")
    lines.append("<tr><th>Group</th><th>Style</th><th>Level</th><th>Hall</th><th>Time</th></tr>")
    for lesson in schedule:
        lines.append(
            "<tr>"
            f"<td>{_escape(lesson.group_name)}</td>"
            f"<td>{_escape(lesson.style)}</td>"
            f"<td>{_escape(lesson.level)}</td>"
            f"<td>{_escape(lesson.hall)}</td>"
            f"<td>{_escape(lesson.time)}</td>"
            "</tr>"
        )
    lines.append("</table>")
    lines.append("</body></html>")
    return "\n".join(lines)


if __name__ == "__main__":
    demo_schedule = [
        {"group_name": "Freestyle Crew", "style": "Hip-Hop", "level": "Advanced", "hall": "Hall A", "time": "18:00"},
        {"group_name": "Ballroom Duo", "style": "Ballroom", "level": "Beginner", "hall": "Hall B", "time": "19:30"},
    ]
    print(render_schedule_report(demo_schedule))
