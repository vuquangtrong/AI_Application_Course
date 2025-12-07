"""
Command-Line Task Manager
A simple Python application to manage daily tasks with add, view, complete, and delete operations.
"""

# Data structure to hold tasks. Each task is a dictionary with id, description, and status.
tasks = []

# Counter to assign unique IDs to tasks
task_counter = 0


def print_usage():
    """ Print available commands. """
    print("""
A desc - Add task with description
V      - View tasks
C id   - Complete task id
D id   - Delete task id
E      - Exit
""")


def add_task(description):
    """ Add a new task with the given description. """
    global task_counter
    task_counter += 1
    tasks.append(
        {'id': task_counter, 'description': description, 'status': 'pending'})
    view_tasks()


def view_tasks():
    """ Display the list of tasks with their statuses. """
    print("")
    print("=== Task List ===")
    if not tasks:
        print("No tasks.")
    else:
        for task in tasks:
            if task['status'] == 'completed':
                print(
                    f"\033[92m{task['id']}. {task['status']} - {task['description']}\033[0m")
            else:
                print(
                    f"{task['id']}. {task['status']} - {task['description']}")
    print("=================")
    print("")


def complete_task(task_id):
    """ Mark the task with the given id as completed. """
    completed = False
    for task in tasks:
        if task['id'] == task_id:
            task['status'] = 'completed'
            print(f"Task {task_id} completed.")
            completed = True
            break
    if not completed:
        print(f"Task {task_id} not found.")
    view_tasks()


def delete_task(task_id):
    """ Delete the task with the given id. """
    deleted = False
    for i, task in enumerate(tasks):
        if task['id'] == task_id:
            del tasks[i]
            print(f"Task {task_id} deleted.")
            deleted = True
            break
    if not deleted:
        print(f"Task {task_id} not found.")
    view_tasks()


def main(commands=None):
    """ Main loop to get user input and perform actions. """
    print_usage()
    while True:
        try:
            if commands is not None and commands:
                command = commands.pop(0).upper()
                print(f"Executing command: {command}")
            else:
                print_usage()
                command = input("Enter command: ").strip().upper()
            print("")
            parts = command.split()
            if not parts:
                print("Empty command. Please enter a valid command.")
                continue
            cmd = parts[0]
            if cmd == 'A':
                if len(parts) < 2:
                    print("Add command requires a description. Usage: A <description>")
                else:
                    desc = ' '.join(parts[1:]).strip()
                    if not desc:
                        print("Description cannot be empty.")
                    else:
                        add_task(desc)
            elif cmd == 'V':
                if len(parts) != 1:
                    print("View command takes no arguments. Usage: V")
                else:
                    view_tasks()
            elif cmd == 'C':
                if len(parts) != 2:
                    print("Complete command requires exactly one ID. Usage: C <id>")
                else:
                    try:
                        tid = int(parts[1])
                        if tid <= 0:
                            print("Task ID must be a positive integer.")
                        else:
                            complete_task(tid)
                    except ValueError:
                        print("Invalid ID. ID must be a number.")
            elif cmd == 'D':
                if len(parts) != 2:
                    print("Delete command requires exactly one ID. Usage: D <id>")
                else:
                    try:
                        tid = int(parts[1])
                        if tid <= 0:
                            print("Task ID must be a positive integer.")
                        else:
                            delete_task(tid)
                    except ValueError:
                        print("Invalid ID. ID must be a number.")
            elif cmd == 'E':
                if len(parts) != 1:
                    print("Exit command takes no arguments. Usage: E")
                else:
                    break
            else:
                print(f"Unknown command '{cmd}'. Please use A, V, C, D, or E.")
        except KeyboardInterrupt:
            print("\nOperation cancelled. Type 'E' to exit.")
        except EOFError:
            print("\nEnd of input. Exiting.")
            break


if __name__ == "__main__":
    print("Welcome to the Task Manager!")

    # for testing purposes, simulate some commands
    commands = [
        "A Buy groceries",
        "A Read a book",
        "V",
        "C 1",
        "D 2",
        "A Walk the dog",
        "C 3",
        "D 1",
        "V",
        "E"
    ]

    main(commands)
