# Initialize an empty list to store tasks
tasks = []

# Function to display the main menu
def show_menu():
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. Mark Task as Complete")
    print("3. Delete Task")
    print("4. Show Tasks")
    print("5. Exit")

# Function to display tasks only (without summary
def display_tasks_only():
    if not tasks:
        print("No tasks yet.")
    else:
        print("\n Current Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✅" if task["done"] else "❌"
            print(f"{i}. {task['name']} [{status}]")

# Function to show tasks and a summary
def show_tasks():
    display_tasks_only()
    

    # Calculate summary statistics
    total = len(tasks)
    completed = sum(1 for task in tasks if task["done"])
    incomplete = total - completed

    # Display summary
    print("\n Task Summary:")
    print(f"1. Total tasks: {total}")
    print(f"2. Completed tasks: {completed}")
    print(f"3. Incomplete tasks: {incomplete}")

# Function to add new tasks
def add_task():
    input_text = input("Enter task names separated by commas: ")
    task_names = [name.strip() for name in input_text.split(",") if name.strip()]
    
    # Add each task to the list with status 'False' (incomplete)
    if not task_names:
        print("❌ No valid task names entered.")
        return

    for name in task_names:
        tasks.append({"name": name, "done": False})
    
    print(f"\n✅ {len(task_names)} task(s) added!")
    print(" New Added Task(s):")
    for i, name in enumerate(task_names, start=1):
        print(f"{i}. {name}")

# Function to mark tasks as complete
def mark_complete():
    show_tasks()
    try:
        task_ids = input("Enter task numbers to mark as complete (separated by commas): ")
        ids = [int(i.strip()) for i in task_ids.split(",")]

        # Update status of selected tasks
        for task_id in ids:
            if 1 <= task_id <= len(tasks):
                tasks[task_id - 1]["done"] = True
                print(f"✅ Task {task_id} marked as complete!")
            else:
                print(f"❌ Task number {task_id} is invalid.")
    except ValueError:
        print("❌ Please enter valid numbers separated by commas.")

# Function to delete tasks
def delete_task():
    display_tasks_only()
    try:
        task_ids = input("Enter task numbers to delete (separated by commas): ")
        ids = sorted([int(i.strip()) for i in task_ids.split(",")], reverse=True)

        # Delete tasks in reverse order to avoid index shifting
        deleted_count = 0
        for task_id in ids:
            if 1 <= task_id <= len(tasks):
                deleted = tasks.pop(task_id - 1)
                print(f"Task '{deleted['name']}' deleted!")
                deleted_count += 1
            else:
                print(f"❌ Task number {task_id} is invalid.")
        
        print(f"\n✅ {deleted_count} task(s) deleted.")

    except ValueError:
        print("❌ Please enter valid numbers separated by commas.")

# Main loop to run the program until user exits
while True:
    show_menu()
    choice = input("Choose an option (1-5): ")

    # Call the appropriate function based on user choice
    if choice == "1":
        add_task()
    elif choice == "2":
        mark_complete()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        show_tasks()
    elif choice == "5":
        print(" Goodbye!")
        break
    else:
        print("❌ Invalid choice. Please enter a number between 1 and 5.")