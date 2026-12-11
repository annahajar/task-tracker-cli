import unittest
from tasks import add_task, mark_done, delete_task


class TestTasks(unittest.TestCase):
    def test_add_assigns_incrementing_ids(self):
        tasks = []
        add_task(tasks, "a")
        add_task(tasks, "b")
        self.assertEqual([t["id"] for t in tasks], [1, 2])

    def test_mark_done(self):
        tasks = []
        add_task(tasks, "a")
        self.assertTrue(mark_done(tasks, 1))
        self.assertTrue(tasks[0]["done"])
        self.assertFalse(mark_done(tasks, 99))

    def test_delete(self):
        tasks = []
        add_task(tasks, "a")
        self.assertTrue(delete_task(tasks, 1))
        self.assertEqual(tasks, [])


if __name__ == "__main__":
    unittest.main()
