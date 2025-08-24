from utils import utils
from models import Task

def task_id_validation(task_id_str: str) -> int:
    utils.not_empty_input(task_id_str, "A task id")
    task_id_int: int = utils.to_integer(task_id_str)
    Task.valid_id_range(task_id_int)
    return task_id_int