import unittest
import tempfile
import os
import task_manager


class TestTodo(unittest.TestCase):

    def test_load_empty_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "tasks.json")

            with open(path, "w", encoding="utf-8") as f:
                f.write("[]")

            original = task_manager.FILE_NAME

            try:
                task_manager.FILE_NAME = path
                self.assertEqual(task_manager.load_file(), [])
            finally:
                task_manager.FILE_NAME = original


if __name__ == "__main__":
    unittest.main()