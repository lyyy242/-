import unittest
from task_manager import add_task,complete_task,delete_task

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

        self.assertFalse(result)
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
        self.assertFalse(result2)

    def test_delete_tasks(self):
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


if __name__ == "__main__":
    unittest.main()