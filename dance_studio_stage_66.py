# === Stage 66: Замеры производительности ===
# Project: DanceStudio
import time

DEMO_COUNT = 1000


def _build_demo_records(count):
    records = []
    for i in range(count):
        records.append({
            "group_id": (i % 50) + 1,
            "lesson_id": (i % 200) + 1,
            "student_id": (i % 300) + 1,
            "checked_in": False,
            "absences": 0,
            "attendance": 0,
        })
    return records


def _time_operation(label, func, *args):
    start = time.perf_counter()
    func(*args)
    elapsed = time.perf_counter() - start
    print(f"[{label}] {elapsed * 1000:.2f} ms")


def benchmark_operations(records):
    _time_operation("build attendance",
                    lambda: [r["attendance"] for r in records])
    _time_operation("check_in",
                    lambda: [r.__setitem__("checked_in", True) for r in records if not r["checked_in"]])
    _time_operation("count absences",
                    lambda: [sum(r["absences"]) for r in records])
    _time_operation("reset state",
                    lambda: [r.__setitem__("checked_in", False) for r in records])
    _time_operation("group by lesson",
                    lambda: [r["lesson_id"] for r in records])
    _time_operation("filter checked in",
                    lambda: [r for r in records if r["checked_in"]])
    _time_operation("update absences",
                    lambda: [r.__setitem__("absences", r["absences"] + 1) for r in records])
    _time_operation("total attendance",
                    lambda: [r["attendance"] for r in records])
    _time_operation("sort by id",
                    lambda: sorted(records, key=lambda r: r["student_id"]))
    _time_operation("build dict",
                    lambda: dict((r["student_id"], r["group_id"]) for r in records))


if __name__ == "__main__":
    demo = _build_demo_records(DEMO_COUNT)
    print(f"Ran {len(demo)} demo records through timing checks")
    benchmark_operations(demo)
