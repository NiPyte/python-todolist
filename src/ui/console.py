def ask_file_path() -> str:
    file_path: str = input("Enter the name of a json file you want to work " \
    "with or to create: ").strip()
    return file_path


def menu_items_ui() -> None:
    print(
        "\n1. Show all tasks.\n"
        "2. Add a task.\n"
        "3. Mark a task as done/undone.\n"
        "4. Change task text.\n"
        "5. Change task name.\n"
        "6. Delete a task.\n"
        "7. Choose another file.\n"
        "8. Exit.\n"
    )


def ask_menu_item() -> str:
    menu_item: str = input("Select a menu item: ").strip()
    return menu_item


def show_tasks(tasks: list, task_count: int):
    if not tasks:
        raise ValueError("\nThe task list is empty")
    else:
        for task in tasks:
            print(task)
    print(f"\nThe general number of tasks in this file is {task_count}.")
    

def input_task_name(task_name: str = "") -> str:
    if not task_name:
        task_name = input("Enter the task name: ").strip()
    return task_name
    

def input_task_text(task_text: str = "") -> str:
    if not task_text:
        task_text = input("Enter the task text: ").strip()
    return task_text


def input_task_status(task_status: str = "") -> str:
    if not task_status:
        task_status = input("Enter the task status (0 = Undone, 1 = Done): ").strip()
    return task_status


def input_task_data(prompt: str) -> str:
    task_data = input(prompt).strip()
    return task_data

def ask_task_id() -> str:
    return input("Enter the id of the task you want to manipulate: ")


def print_task(task):
    print(task)

def task_status_ui(task_id: int, task_status: bool):
    print(f"Current task status of task with id = {task_id} is {("done" if task_status else "undone")}.")


def error_ui(e):
     print(f"Error: {e}! Try again!")


def success_msg(msg: str):
    print(msg)