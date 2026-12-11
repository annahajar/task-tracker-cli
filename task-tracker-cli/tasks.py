"""A simple command-line task tracker. Tasks are saved in tasks.json."""
import json
import sys
from pathlib import Path

DB = Path("tasks.json")


def load(path=DB):
    if path.exists():
        return json.loads(path.read_text())
    return []


def save(tasks, path=DB):
    path.write_text(json.dumps(tasks, indent=2))


def add_task(tasks, title):
    task = {"id": max((t["id"] for t in tasks), default=0) + 1,
            "title": title, "done": False}
    tasks.append(task)
    return task


def mark_done(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            return True
    return False


def delete_task(tasks, task_id):
    before = len(tasks)
    tasks[:] = [t for t in tasks if t["id"] != task_id]
    return len(tasks) < before


def main(argv):
    if len(argv) < 2:
        print("Usage: python tasks.py add <title> | list | done <id> | delete <id>")
        return 1
    cmd, tasks = argv[1], load()
    if cmd == "add" and len(argv) > 2:
        t = add_task(tasks, " ".join(argv[2:]))
        print(f"Added #{t['id']}: {t['title']}")
    elif cmd == "list":
        for t in tasks:
            print(f"[{'x' if t['done'] else ' '}] {t['id']}. {t['title']}")
        if not tasks:
            print("No tasks yet.")
    elif cmd == "done" and len(argv) > 2:
        print("Done!" if mark_done(tasks, int(argv[2])) else "Task not found.")
    elif cmd == "delete" and len(argv) > 2:
        print("Deleted." if delete_task(tasks, int(argv[2])) else "Task not found.")
    else:
        print("Unknown command.")
        return 1
    save(tasks)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
