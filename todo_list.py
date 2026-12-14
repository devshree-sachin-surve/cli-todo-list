# To-Do List CLI by Devify
# Menu: 1. Add  2. Edit  3. Delete  4. Print  0. Exit


def print_tasks(todo: dict[str, str]) -> None:
    print("\nTasks:")
    for idx, task in enumerate(todo, start=1):
        print(f"  {idx}. {task}")


def main() -> None:
    todo: dict[str, str] = {}

    while True:
        print("\n  To do list by Devify")
        print("--------------------------")
        print("1. Add task")
        print("2. Edit task")
        print("3. Delete task")
        print("4. Print list")
        print("0. Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            task = input("\nEnter task: ").strip()
            if not task:
                print("Task cannot be empty")
            elif task in todo:
                print("Task already exists")
            else:
                todo[task] = task
                print("Task added")

        elif choice == "2":
            if not todo:
                print("No tasks to edit")
                continue
            print_tasks(todo)
            task = input("Enter task to edit: ").strip()
            if task not in todo:
                print("Task not found")
                continue
            new_task = input("Enter new task: ").strip()
            if not new_task:
                print("New task cannot be empty")
                continue
            del todo[task]
            todo[new_task] = new_task
            print("Task edited")

        elif choice == "3":
            if not todo:
                print("No tasks to delete")
                continue
            print_tasks(todo)
            task = input("Enter task to delete: ").strip()
            if task not in todo:
                print("Task not found")
                continue
            del todo[task]
            print("Task deleted")

        elif choice == "4":
            if not todo:
                print("No tasks to print")
            else:
                print_tasks(todo)

        elif choice == "0":
            print("Exiting....Bye")
            break

        else:
            print("Invalid choice. Please enter 0, 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()