# === Stage 27: Рекомендации ===
# Project: DanceStudio
from collections import defaultdict


def next_action_recommendation(groups, lessons):
    """Recommend the next action based on the current state of the data.

    groups: list of dicts with keys 'name', 'style', 'level', 'hall'.
    lessons: list of dicts with keys 'group', 'day', 'time', 'capacity', 'enrolled'.

    Returns a list of strings describing the recommended next action.
    """
    recommendations = []

    enrolled = defaultdict(int)
    for lesson in lessons:
        enrolled[lesson["group"]] += lesson["enrolled"]

    total_capacity = sum(lesson["capacity"] for lesson in lessons)
    total_enrolled = sum(lesson["enrolled"] for lesson in lessons)
    occupancy = 0.0 if total_capacity == 0 else total_enrolled / total_capacity

    if total_capacity == 0:
        recommendations.append("No lessons are scheduled yet. Create the first lesson.")
    elif occupancy < 0.5:
        recommendations.append(
            f"Enrollment is low ({occupancy:.0%} of capacity). Consider promoting classes or adding more sessions."
        )
    elif occupancy > 0.9:
        recommendations.append(
            "Enrollment is nearly full. Consider scheduling additional lessons or increasing capacity."
        )

    for group in groups:
        name = group["name"]
        if name not in enrolled:
            recommendations.append(f"Group '{name}' has no lessons. Schedule a class for it.")
            continue
        if enrolled[name] == 0:
            recommendations.append(f"Group '{name}' has lessons but none enrolled. Reach out to potential students.")

    busiest = None
    for lesson in lessons:
        if busiest is None or lesson["enrolled"] > busiest[1]:
            busiest = (lesson["group"], lesson["enrolled"])
    if busiest is not None and busiest[1] >= 0.8 * busiest[0]:
        recommendations.append(
            f"Lesson '{busiest[0]}' is very popular. Consider adding a second session at a similar time."
        )

    return recommendations
