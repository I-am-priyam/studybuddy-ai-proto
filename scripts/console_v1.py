notes = []
tasks = []


def add_note():
    title = input("Note title: ").strip()
    content = input("Note content: ").strip()
    if not title or not content:
        print("Title and content are required.")
        return
    notes.append({"title": title, "content": content})
    print("Note added.")


def view_notes():
    if not notes:
        print("No notes yet.")
        return
    for index, note in enumerate(notes, start=1):
        print(f"{index}. {note['title']} - {note['content']}")


def add_task():
    title = input("Task title: ").strip()
    if not title:
        print("Task title is required.")
        return
    tasks.append({"title": title, "done": False})
    print("Task added.")


def view_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{index}. [{status}] {task['title']}")


def menu():
    print("\nStudyBuddy v1.0 (Console)")
    print("1. Add note")
    print("2. View notes")
    print("3. Add task")
    print("4. View tasks")
    print("5. Exit")


def main():
    while True:
        menu()
        choice = input("Choose option: ").strip()
        if choice == "1":
            add_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            add_task()
        elif choice == "4":
            view_tasks()
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
