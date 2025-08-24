from datetime import datetime
from utils import utils


class Task:
    """Representing a single task in the todo list."""
    task_count: int = 0
    current_id: int = 1

    def __init__(
        self, 
        task_name: str = "task 0",
        task_id: int | None = None,
        task_text: str = "NOTHING", 
        task_status: bool = False,
        task_creation_date: datetime | None = None
    ) -> None:
        self.__task_name = task_name
        Task.current_id = task_id or Task.current_id
        self.__task_id = Task.current_id
        self.__task_text = task_text
        self.__task_status = task_status
        self.__task_creation_date = task_creation_date or datetime.now()
        Task.task_count += 1
        Task.current_id += 1


    @property
    def task_name(self) -> str:
        return self.__task_name
    
    @task_name.setter
    def task_name(self, new_task_name:str) -> None:
        utils.not_empty_input(new_task_name, "A task name")
        self.__task_name = new_task_name


    @property
    def task_id(self) -> int:
        return self.__task_id

    @property
    def task_text(self) -> str:
        return self.__task_text
    

    @task_text.setter
    def task_text(self, new_task_text:str) -> None:
        utils.not_empty_input(new_task_text, "A task text")
        self.__task_text = new_task_text

    @property
    def task_status(self) -> bool:
        return self.__task_status
    

    @task_status.setter
    def task_status(self, new_task_status:bool) -> None:
        self.__task_status = new_task_status

    @property
    def task_creation_date(self) -> datetime:
        return self.__task_creation_date
    

    def to_dict(self) -> dict:
        return{
            "task_name": self.task_name,
            "task_id": self.task_id,
            "task_text": self.task_text,
            "task_status": self.task_status,
            "task_creation_date": self.task_creation_date.strftime('%m/%d/%Y %H:%M:%S')
        }

    
    @classmethod
    def create_new_task(cls) -> "Task":
        task_name: str = utils.get_valid_task_data([lambda v: utils.not_empty_input(v, "The task name")], "Input task name: ")
        task_text: str = utils.get_valid_task_data([lambda v: utils.not_empty_input(v, "The task text")], "Input task_text: ")
        task_status: str = utils.get_valid_task_data(
            [
                lambda v: utils.not_empty_input(v, "The task status"), 
                lambda v: Task.is_task_done_valid(v)
            ],
            "Input task status: "
        )
        return cls(task_name = task_name, task_text = task_text, task_status = bool(int(task_status)))
    
    
    @classmethod
    def valid_id_range(cls, task_id_int: int) -> None:
        if 0 < task_id_int <= cls.current_id:
            return
        raise ValueError(f"The task id should be between 1 and {cls.current_id}!")


    @staticmethod
    def is_task_done_valid(is_task_done: str) -> str:
        expected_input = ['0', '1']
        if is_task_done not in expected_input:
            raise ValueError("Task status should 0 or 1!")
        return is_task_done
    
    @staticmethod
    def to_class(task_list: list) -> list:
        deserial_task_list: list[Task] = []
        for task in task_list:
            deserial_task_creation_date: datetime = datetime.strptime(task["task_creation_date"], "%m/%d/%Y %H:%M:%S")
            deserial_task_list.append(Task(task["task_name"], task["task_id"], task["task_text"], 
                    task["task_status"], deserial_task_creation_date))
        return deserial_task_list
                
    

    def __str__(self) -> str:
        return (
            f"Task name: {self.task_name}\n"
            f"Task id: {self.task_id}\n"
            f"Task text: {self.task_text}\n"
            f"Task status: {"done" if self.task_status else "undone"}\n"
            f"Task creation date: {self.task_creation_date.strftime('%m/%d/%Y %H:%M:%S')}\n"
        )