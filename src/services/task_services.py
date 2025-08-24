from models import Task, TaskManager
from utils import file_utils
from ui import console
from validators import service_validator

def add_task(task_list: list, file_path: str) -> None:
    new_task: Task = Task.create_new_task()
    task_list.append(new_task)
    file_utils.save_task_to_file(file_path, task_list)


def change_task_status(file_path: str, task_list: list[Task]) -> None:
    while True:
        task_id_str: str = console.ask_task_id()
        try:
            task_id_int: int = service_validator.task_id_validation(task_id_str)
            task_ind: int = TaskManager.find_task_by_id(task_list, task_id_int)
            task_list[task_ind].task_status  = not task_list[task_ind].task_status
            file_utils.save_task_to_file(file_path, task_list)
            console.task_status_ui(task_id_int, task_list[task_ind].task_status)
            return
        except ValueError as e:
            console.error_ui(e)

def delete_task(file_path: str, task_list: list[Task]) -> None:
    while True:
        task_id_str: str = console.ask_task_id()
        try:
            task_id_int: int = service_validator.task_id_validation(task_id_str)
            task_ind: int = TaskManager.find_task_by_id(task_list, task_id_int)
            task_list.pop(task_ind)
            Task.task_count -= 1
            file_utils.save_task_to_file(file_path, task_list)
            console.success_msg(f"The task with id = {task_id_int} has been deleted!")
            return
        except ValueError as e:
            console.error_ui(e)


def change_task_text(file_path: str, task_list: list[Task]) -> None:
    while True:
        task_id_str: str = console.ask_task_id()
        try:
            task_id_int: int = service_validator.task_id_validation(task_id_str)
            task_ind: int = TaskManager.find_task_by_id(task_list, task_id_int)
            task_text: str = console.input_task_text()
            task_list[task_ind].task_text = task_text
            file_utils.save_task_to_file(file_path, task_list)
            console.success_msg(f"The text of the task with id = {task_id_int} has been changed!")
            return
        except ValueError as e:
            console.error_ui(e)


def change_task_name(file_path: str, task_list: list[Task]) -> None:
    while True:
        task_id_str: str = console.ask_task_id()
        try:
            task_id_int: int = service_validator.task_id_validation(task_id_str)
            task_ind: int = TaskManager.find_task_by_id(task_list, task_id_int)
            task_name: str = console.input_task_name()
            task_list[task_ind].task_name = task_name
            file_utils.save_task_to_file(file_path, task_list)
            console.success_msg(f"The name of the task with id = {task_id_int} has been changed!")
            return
        except ValueError as e:
            console.error_ui(e)



