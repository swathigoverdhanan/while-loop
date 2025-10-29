# To-Do List Manager

tasks = []  # Empty list to store tasks

print("=== To-Do List Manager ===")
print("Options: add | view | remove | exit")

while True:
    choice = input("\nEnter your choice: ").lower()

    # Add a task
    if choice == "add":
        task = input("Enter the task to add: ").strip()
        if not task:
            print("Task cannot be empty! Try again.")
            continue  # Skip to next iteration
        tasks.append(task)
        print(f'"{task}" has been added to your To-Do list.')

    # View all tasks
    elif choice == "view":
        if not tasks:
            print("Your To-Do list is empty.")
            continue
        print("\nYour To-Do List:")
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t}")

    # Remove a task
    elif choice == "remove":
        if not tasks:
            print("No tasks to remove.")
            continue
        print("\nYour To-Do List:")
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t}")
        try:
            num = int(input("Enter the task number to remove: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f'"{removed}" has been removed.')
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

    # Exit program
    elif choice == "exit":
        print("Exiting To-Do List Manager...")
        break

    else:
        print("Invalid choice! Please enter add, view, remove, or exit.")

else:
    print("Thank you for using the To-Do List Manager!")
