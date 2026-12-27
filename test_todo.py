import unittest
import tempfile
import os
import json
import task_manager
from task_manager import add_task,complete_task,delete_task,load_file,save_file

class Todotest(unittest.TestCase):
    def setUp(self):
        self.tasks = []

    def test_add_task(self):
        result = add_task(self.tasks, "学习Python")
        
        self.assertTrue(result)
        self.assertEqual(len(self.tasks), 1)
        self.assertEqual(self.tasks[0]["title"], "学习Python")
        self.assertFalse(self.tasks[0]["completed"])
        add_task(self.tasks,"学习C语言")
        self.assertNotEqual(self.tasks[0]["id"],self.tasks[1]["id"])

    def test_empty_title(self):
        result = add_task(self.tasks," ")
        r2 = add_task(self.tasks,"")
        r3 = add_task(self.tasks,"\n")

        self.assertFalse(result)
        self.assertFalse(r2)
        self.assertFalse(r3)
        self.assertEqual(len(self.tasks),0)

    def test_complete_tasks(self):
        self.tasks = [
            {"id": 1,
             "title": "学习python",
             "completed": False
            }
        ]
        result1 = complete_task(self.tasks,1)
        result2 = complete_task(self.tasks,3)

        self.assertTrue(result1)
        self.assertTrue(self.tasks[0]["completed"])
        self.assertFalse(result2)

        r3 = complete_task(self.tasks,1)
        self.assertTrue(r3)
        self.assertTrue(self.tasks[0]["completed"])
        self.assertEqual(self.tasks[0]["id"],1)
        self.assertEqual(self.tasks[0]["title"],"学习python")

    def test_delete_tasks(self):
        self.tasks = []
        r0 = delete_task(self.tasks,1)

        self.assertFalse(r0)

        self.tasks = [
    {"id": 1, "title": "学习Python", "completed": False},
    {"id": 2, "title": "学习C++", "completed": False},
    {"id": 3, "title": "学习Git", "completed": True}
]
        r1 = delete_task(self.tasks,2)

        self.assertTrue(r1)
        self.assertEqual(len(self.tasks),2)
        self.assertEqual(self.tasks[0]["id"],1)
        self.assertEqual(self.tasks[1]["id"],3)
        self.assertTrue(self.tasks[1]["completed"])

        add_task(self.tasks,"学习C++")

        ids = [task["id"] for task in self.tasks]
        self.assertEqual(len(ids), len(set(ids)))

class TestFileOperations(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        self.original_file = task_manager.FILE_NAME

        task_manager.FILE_NAME = os.path.join(
            self.temp_dir.name,
            "tasks.json"
        )

    def tearDown(self):
        task_manager.FILE_NAME = self.original_file
        self.temp_dir.cleanup()

    def test_save_and_load(self):
        tasks = [
            {"id": 1, "title": "学习Python", "completed": False},
            {"id": 2, "title": "学习C++", "completed": True}
        ]

        save_file(tasks)
        result = load_file()

        self.assertEqual(result, tasks)

    def test_file_not_found(self):
        result = load_file()

        self.assertEqual(result, [])

    def test_invalid_json(self):
        with open(
            task_manager.FILE_NAME,
            "w",
            encoding="utf-8"
        ) as f:
            f.write('{"id": 1, invalid}')

        with self.assertRaises(json.JSONDecodeError):
            load_file()

if __name__ == "__main__":
    unittest.main()