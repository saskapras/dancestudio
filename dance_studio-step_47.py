# === Stage 47: Подкоманды изменения ===
# Project: DanceStudio
import argparse
import sys


def _edit_group(args, groups, halls):
    if args.group_id not in groups:
        print(f"Group {args.group_id} not found", file=sys.stderr)
        return 1
    group = groups[args.group_id]
    if args.name is not None:
        group.name = args.name
    if args.style is not None:
        group.style = args.style
    if args.level is not None:
        group.level = args.level
    if args.hall_id is not None:
        if args.hall_id not in halls:
            print(f"Hall {args.hall_id} not found", file=sys.stderr)
            return 1
        group.hall = halls[args.hall_id]
    print(f"Group {args.group_id} updated: {group.name} ({group.style}, level {group.level})")
    return 0


def _delete_group(args, groups, sessions):
    if args.group_id not in groups:
        print(f"Group {args.group_id} not found", file=sys.stderr)
        return 1
    removed = False
    for session in sessions:
        if session.group_id == args.group_id:
            print(f"Warning: group {args.group_id} still has {len(sessions)} sessions", file=sys.stderr)
            removed = False
            break
    del groups[args.group_id]
    print(f"Group {args.group_id} deleted")
    return 0


def _report(args, groups):
    styles = {}
    for group in groups.values():
        styles.setdefault(group.style, []).append(group.name)
    print("Group report by style:")
    for style in sorted(styles):
        names = ", ".join(sorted(styles[style]))
        print(f"  {style}: {names}")
    return 0


def build_extra_parser(subparsers):
    edit = subparsers.add_parser("edit")
    edit.add_argument("group_id", type=int)
    edit.add_argument("--name")
    edit.add_argument("--style")
    edit.add_argument("--level")
    edit.add_argument("--hall_id", type=int)

    delete = subparsers.add_parser("delete")
    delete.add_argument("group_id", type=int)

    report = subparsers.add_parser("report")
    return {"edit": _edit_group, "delete": _delete_group, "report": _report}
