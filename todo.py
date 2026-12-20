import sys

from task_manager import load_file, save_file
from task_manager import add_task, list_task
from task_manager import complete_task, delete_task
def main():
    if len(sys.argv) < 2:
        print("输入结构为：python todo.py “操作名” “参数”")
        return
    
    command = sys.argv[1]

    tasks = load_file()
    if command == "add":
        if len(sys.argv) != 3:
            print("输入：python todo.py add task")
            return 

        add_task(tasks,sys.argv[2])
        save_file(tasks)

    elif command == "list":
        list_task(tasks)

    elif command == "done":
        if len(sys.argv) != 3:
            print("输入：python todo.py done task_id")
            return
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("必须输入整数")
            return
        complete_task(tasks,task_id)
        save_file(tasks)

    elif command == "delete":
        if len(sys.argv) != 3:
            print("输入：python todo.py delete task")
            return 
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("必须输入整数")
            return
        delete_task(tasks,task_id)
        save_file(tasks)       
    else:
        print("未知命令")

if __name__ == "__main__":
    main()