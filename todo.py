# todo.py

FILENAME = "tasks.txt"

def load_tasks():
    """Load tasks from file, return as list."""
    try:
        with open(FILENAME, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []  # if file doesn't exist, start with empty list

def save_tasks(tasks):
    """Save all tasks to file (overwrite)."""
    with open(FILENAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.")
    else:
        print("\nYour Tasks:")
        for idx, task in enumerate(tasks, 1):
            print(f"{idx}. {task}")

def main():
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            new_task = input("Enter new task: ").strip()
            if new_task:
                tasks.append(new_task)
                save_tasks(tasks)
                print("Task added.")

        elif choice == "3":
            show_tasks(tasks)
            try:
                idx = int(input("Enter task number to remove: "))
                if 1 <= idx <= len(tasks):
                    removed = tasks.pop(idx-1)
                    save_tasks(tasks)
                    print(f"Removed: {removed}")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a number.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Enter 1-4.")

if __name__ == "__main__":
    main()
