from models import Task

class TaskManager:
    @staticmethod
    def find_task_by_id(task_list: list[Task], search_id) -> int:
        for i, task in enumerate(task_list):
            if task.task_id == search_id:
                return i
        raise ValueError("The requested task has been deleted.")