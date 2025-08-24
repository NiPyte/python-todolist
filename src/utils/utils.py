from ui import console

def to_integer(input) -> int:
    if input.isdigit():
        return int(input)
    raise ValueError("You should enter an integer")

def not_empty_input(input: str, input_name: str) -> None:
    if not input:
        raise ValueError(f"{input_name} cannot be empty")


def get_valid_task_data(validators: list, prompt: str) -> str:
    while True:
        task_data = console.input_task_data(prompt)
        try:
            for validator in validators:
                validator(task_data)
            return task_data
        except ValueError as e:
            console.error_ui(e)


    