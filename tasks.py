"""A small command-line task list.

Your tasks are saved in tasks.json next to this file. That file is listed
in .gitignore, so practice tasks stay on your computer.

These lines are only examples. They are not saved until you add them:

    python tasks.py add "Water the rubber plant"
    python tasks.py add "Read one chapter of a novel"
    python tasks.py add "Practice the git status command"
"""

import json
import sys
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Read the task list, or return an empty list if none exists yet."""
    if not TASKS_FILE.exists():
        return []
    text = TASKS_FILE.read_text(encoding="utf-8").strip()
    if not text:
        return []
    data = json.loads(text)
    if not isinstance(data, list):
        raise ValueError("tasks.json should contain a list of tasks")
    return data


def save_tasks(tasks):
    """Write the task list as easy-to-read JSON."""
    TASKS_FILE.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def cmd_add(title):
    title = title.strip()
    if not title:
        print("Please give the task a name.")
        return 1
    tasks = load_tasks()
    task = {"id": next_id(tasks), "title": title, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added #{task['id']}: {task['title']}")
    return 0


def cmd_list():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with:")
        print('  python tasks.py add "Water the rubber plant"')
        return 0
    for task in tasks:
        mark = "x" if task.get("done") else " "
        print(f"[{mark}] {task['id']}. {task['title']}")
    return 0


def cmd_done(raw_id):
    try:
        task_id = int(raw_id)
    except ValueError:
        print("Use the number from the list, for example: python tasks.py done 1")
        return 1
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print(f"Done #{task['id']}: {task['title']}")
            return 0
    print(f"No task with number {task_id}. Run: python tasks.py list")
    return 1


def print_help():
    print(
        """Task list

Usage:
  python tasks.py add "Task name"
  python tasks.py list
  python tasks.py done NUMBER
"""
    )


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help", "help"):
        print_help()
        return 0

    command = argv[1]
    if command == "add":
        if len(argv) < 3:
            print('Usage: python tasks.py add "Task name"')
            return 1
        return cmd_add(" ".join(argv[2:]))
    if command == "list":
        return cmd_list()
    if command == "done":
        if len(argv) != 3:
            print("Usage: python tasks.py done NUMBER")
            return 1
        return cmd_done(argv[2])

    print(f"Unknown command: {command}")
    print_help()
    return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv))
    except (json.JSONDecodeError, ValueError, OSError) as error:
        print(f"Could not read or save tasks: {error}")
        raise SystemExit(1)
