from enum import Enum
from models import Task
from ui import console
from services import task_services


class MenuItem(Enum):
    SHOW_TASKS = 1
    ADD_TASK = 2
    CHANGE_TASK_STATUS = 3
    CANGE_TASK_TEXT = 4
    CHANGE_TASK_NAME = 5
    DELETE_TASK = 6
    CHOOSE_ANOTHER_FILE = 7
    EXIT = 8


def menu_item_valid() -> int:
    menu_item_str: str = console.ask_menu_item()
    if menu_item_str.isdigit():
        menu_item_int: int = int(menu_item_str)
        if 0 < menu_item_int <= len(MenuItem):
            return menu_item_int
    raise ValueError(f"You entered an incorrect value! The number should be between " \
               f"1 and {len(MenuItem)}!")


def menu_action(file_path: str, menu_item: int, task_list: list[Task]) -> None | str:
    match MenuItem(menu_item):
        case MenuItem.SHOW_TASKS:
            console.show_tasks(task_list, Task.task_count)
        case MenuItem.ADD_TASK:
            task_services.add_task(task_list, file_path)
        case MenuItem.CHANGE_TASK_STATUS:
            task_services.change_task_status(file_path, task_list)
        case MenuItem.CANGE_TASK_TEXT:
            task_services.change_task_text(file_path, task_list)
        case MenuItem.CHANGE_TASK_NAME:
            task_services.change_task_name(file_path, task_list)
        case MenuItem.DELETE_TASK:
            task_services.delete_task(file_path, task_list)
        case MenuItem.CHOOSE_ANOTHER_FILE:
            Task.current_id = 1
            Task.task_count = 0
            return "FileChange"
        case MenuItem.EXIT:
            return "Exit"
        case _:
            raise ValueError("You entered an incorrect value, or something else went wrong!")