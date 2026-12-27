import json
FILE_NAME = "tasks.json"


def load_file():
    try:
        with open(FILE_NAME,"r",encoding="utf-8") as f:
          return json.load(f)
    except FileNotFoundError:
          return []

def save_file(tasks):
     with open(FILE_NAME,"w",encoding ="utf-8") as f:
          json.dump(tasks,f,ensure_ascii=False,indent=2)

def add_task(tasks,title):
      if not title.strip():
           return False
      new_id = max((task["id"] for task in tasks), default=0) + 1
      task = {
          "id":new_id,
          "title":title,
          "completed":False
     }
      tasks.append(task)
      return True

def list_task(tasks):
     if not tasks:
          print("0 tasks")
          return
     for task in tasks:
          status = "已完成" if task["completed"] else "未完成"
          print(task["id"],task["title"],status)

def complete_task(tasks,task_id):
     for task in tasks:
          if task["id"] == task_id:
               task["completed"] = True
               return True

     print("任务不存在")
     return False

def delete_task(tasks,task_id):
     return True
     for i,task in enumerate(tasks):
          if task["id"] == task_id:
               tasks.pop(i)
               return True

     print("任务不存在")
     return False