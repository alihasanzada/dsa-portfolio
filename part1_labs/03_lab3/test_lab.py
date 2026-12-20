import unittest
from collections import deque
from contextlib import redirect_stdout
from io import StringIO
import task1
import task2


class QueueTests(unittest.TestCase):
    def test_pharmacy_fifo(self):
        q = deque()
        task1.add_customer(q, "A", "D1")
        task1.add_customer(q, "B", "D2")
        self.assertEqual(task1.serve_customer(q), ("A", "D1"))
        self.assertEqual(task1.serve_customer(q), ("B", "D2"))

    def test_pharmacy_empty(self):
        self.assertIsNone(task1.serve_customer(deque()))

    def test_pharmacy_display(self):
        q = deque([("A", "D1"), ("B", "D2")])
        out = StringIO()
        with redirect_stdout(out):
            task1.show_queue(q)
        self.assertEqual(out.getvalue().splitlines()[1:], ["A - D1", "B - D2"])
        self.assertEqual(len(q), 2)

    def test_bus_priority_fifo_and_boundary(self):
        p, n = deque(), deque()
        for name, age in [("A", 20), ("B", 70), ("C", 65), ("D", 66)]:
            task2.add_passenger(p, n, name, age)
        self.assertEqual(list(p), [("B", 70), ("D", 66)])
        self.assertEqual(list(n), [("A", 20), ("C", 65)])
        self.assertEqual([task2.board_passenger(p, n) for _ in range(4)],
                         [("B", 70), ("D", 66), ("A", 20), ("C", 65)])

    def test_bus_empty(self):
        self.assertIsNone(task2.board_passenger(deque(), deque()))

    def test_bus_display(self):
        p, n = deque([("B", 70)]), deque([("A", 20)])
        out = StringIO()
        with redirect_stdout(out):
            task2.show_queue(p, n)
        self.assertEqual(out.getvalue().splitlines()[1:],
                         ["B - 70 yaş (prioritet)", "A - 20 yaş (normal)"])
        self.assertEqual((len(p), len(n)), (1, 1))


if __name__ == "__main__":
    unittest.main()
