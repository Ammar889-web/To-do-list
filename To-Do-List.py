FILE_PATH = "C:\\Users\\M\\Desktop\\tasks.txt"

tasks = []

# Load tasks from file
try:
    with open(FILE_PATH, "r") as file:
        tasks = [line.strip() for line in file.readlines()]
except FileNotFoundError:
    pass

while True:
    print("\n===== To-Do List =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter the task: ")
        tasks.append(task)

        with open(FILE_PATH, "a") as file:
            file.write(task + "\n")

        print("Task added successfully.")

    elif choice == "2":
        if not tasks:
            print("No tasks available.")
        else:
            print("\nTasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    elif choice == "3":
        if not tasks:
            print("No tasks available to delete.")
        else:
            print("\nTasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            try:
                delete = int(input("Enter task number to delete: "))

                if 1 <= delete <= len(tasks):
                    removed_task = tasks.pop(delete - 1)

                    with open(FILE_PATH, "w") as file:
                        for t in tasks:
                            file.write(t + "\n")

                    print(f"Task '{removed_task}' deleted successfully.")
                else:
                    print("Invalid task number.")

            except ValueError:
                print("Please enter a valid number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")