import json
from ui import console


def json_ext_checker(file_path: str) -> str:
    if not file_path.strip().lower().endswith(".json"):
        file_path += ".json"
    return file_path


def file_path_validation(file_path: str) -> None:
    forbidden_chars = "\\/:*?\"<>|"
    if not file_path:
        raise ValueError("A file name cannot be empty!")
    
    if any(char in forbidden_chars for char in file_path):
        raise ValueError("A file name cannot contain following characters: \\/:*?\"<>")


def get_file_path() -> str:
    file_path = console.ask_file_path()
    file_path_validation(file_path)
    file_path = json_ext_checker(file_path)
    return file_path


def open_and_get_tasks(file_path: str) -> list:
    try:
        with open(file_path, 'r') as file:
            tasks = json.load(file)
        return tasks
    except FileNotFoundError:
        with open(file_path, 'w') as file:
            json.dump([], file)
        return []
    except json.JSONDecodeError:
        raise ValueError("The file data is incorrect or damaged! Choose an another file")
    

def save_task_to_file(file_path: str, task_list: list):
    with open(file_path, 'w') as file:
        json.dump([task.to_dict() for task in task_list], file, indent = 4)
        