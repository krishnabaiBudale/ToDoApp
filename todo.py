import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def get_date_input(prompt="Due date (YYYY-MM-DD, press Enter to skip): "):
    while True:
        date_str = input(prompt).strip()
        if not date_str:
            return None
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("❌ Invalid format. Use YYYY-MM-DD.")

def add_task(tasks):
    title = input("Task title: ").strip()
    if not title:
        print("❌ Title cannot be empty.")
        return
    due = get_date_input()
    tasks.append({"title": title, "done": False, "due": due})
    save_tasks(tasks)
    print("✅ Task added!")

def view_tasks(tasks):
    if not tasks:
        print("📭 No tasks.")
        return

    today = datetime.today().date()
    overdue_count = 0

    # Sort: no due date first, then earliest due
    sorted_tasks = sorted(tasks, key=lambda t: (t["due"] is None, t["due"] or ""))

    print("\n📋 Your tasks:")
    for i, task in enumerate(sorted_tasks, 1):
        status = "✅" if task["done"] else "⬜"
        due_str = f" [due: {task['due']}]" if task["due"] else ""
        # Check overdue: has due, not done, and date is before today
        is_overdue = False
        if task["due"] and not task["done"]:
            due_date = datetime.strptime(task["due"], "%Y-%m-%d").date()
            if due_date < today:
                is_overdue = True
                overdue_count += 1

        overdue_tag = " 🔴 OVERDUE!" if is_overdue else ""
        print(f"{i}. {status} {task['title']}{due_str}{overdue_tag}")

    if overdue_count > 0:
        print(f"\n⚠️  You have {overdue_count} overdue task(s)!")
    print()

def delete_task(tasks):
    view_tasks(tasks)
    try:
        idx = int(input("Number to delete: ")) - 1
        sorted_tasks = sorted(tasks, key=lambda t: (t["due"] is None, t["due"] or ""))
        task_to_remove = sorted_tasks[idx]
        tasks.remove(task_to_remove)
        save_tasks(tasks)
        print(f"🗑️ Removed: {task_to_remove['title']}")
    except (IndexError, ValueError):
        print("❌ Invalid number.")

def mark_done(tasks):
    view_tasks(tasks)
    try:
        idx = int(input("Number to mark done: ")) - 1
        sorted_tasks = sorted(tasks, key=lambda t: (t["due"] is None, t["due"] or ""))
        task = sorted_tasks[idx]
        task["done"] = True
        save_tasks(tasks)
        print("🎉 Marked done!")
    except (IndexError, ValueError):
        print("❌ Invalid number.")

def main():
    tasks = load_tasks()
    while True:
        print("\n📋 TO-DO LIST")
        print("1. Add  2. View  3. Delete  4. Done  5. Exit")
        choice = input("> ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice.")

if __name__ == "__main__":
    main()