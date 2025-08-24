from models import Task
from ui import console
from utils import file_utils
from pathlib import Path
import menu


def main() -> None:
    while True:
        # Get and validate file name
        while True:
            try:
                file_name: str = file_utils.get_file_path()
                file_path: Path = Path("src") / "data" / file_name
                file_path_str: str = str(file_path)
                break
            except ValueError as e:
                console.error_ui(e)
        
        # Get and validate tasks
        task_list: list[Task] = []
        try:
            serial_task_list: list = file_utils.open_and_get_tasks(file_path_str)
            task_list: list[Task] = Task.to_class(serial_task_list)
        except ValueError as e:
            console.error_ui(e)
            continue
    
        while True:
            # Show all menu items
            console.menu_items_ui()

            # Validate menu item
            try:
                menu_item = menu.menu_item_valid()
            except ValueError as e:
                console.error_ui(e)
                continue
            
            # Start working with menu
            try:
                menu_item_code = menu.menu_action(file_path_str, menu_item, task_list)
                if menu_item_code == "FileChange":
                    break
                if menu_item_code == "Exit":
                    print("Goodbye!")
                    return
            except ValueError as e:
                console.error_ui(e)
        

if __name__ == "__main__":
    main()
