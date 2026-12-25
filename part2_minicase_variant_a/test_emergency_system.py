import unittest
import random
from emergency_system import (
    PatientRequest, TriageHeapHashSystem, SortedArrayTriageSystem, CustomHashTable,
)

SYSTEMS = (TriageHeapHashSystem, SortedArrayTriageSystem)


def request(fin="FIN1", priority=5, timestamp=1):
    return PatientRequest(fin, priority, timestamp, "Test")


class EmergencyTests(unittest.TestCase):
    def test_empty(self):
        for cls in SYSTEMS:
            s = cls()
            self.assertIsNone(s.treat_next())
            self.assertEqual(s.lookup_fin("missing"), [])

    def test_single_and_history(self):
        for cls in SYSTEMS:
            s = cls()
            r = request()
            s.admit_request(r)
            self.assertEqual(s.treat_next(), r)
            self.assertEqual(s.lookup_fin(r.fin), [r])
            self.assertIsNone(s.treat_next())

    def test_duplicate_fin_and_priority(self):
        for cls in SYSTEMS:
            s = cls()
            a, b = request("X", 8, 200), request("X", 8, 150)
            s.admit_request(a)
            s.admit_request(b)
            self.assertEqual([s.treat_next(), s.treat_next()], [b, a])
            self.assertEqual(s.lookup_fin("X"), [a, b])

    def test_invalid_priority(self):
        for cls in SYSTEMS:
            s = cls()
            for p in (-1, 0, 11):
                with self.assertRaises(ValueError):
                    s.admit_request(request(priority=p))
            self.assertIsNone(s.treat_next())
            self.assertEqual(s.lookup_fin("FIN1"), [])

    def check_order(self, priorities):
        for cls in SYSTEMS:
            s = cls()
            for i, p in enumerate(priorities):
                s.admit_request(request(str(i), p, i))
            self.assertEqual([s.treat_next().priority for _ in priorities],
                             list(range(10, 0, -1)))

    def test_ascending(self):
        self.check_order(list(range(1, 11)))

    def test_descending(self):
        self.check_order(list(range(10, 0, -1)))

    def test_hash_collision_resize(self):
        table = CustomHashTable(4)
        keys = []
        for i in range(100):
            key = str(i)
            if table._hash(key) == 0:
                keys.append(key)
        self.assertGreaterEqual(len(keys), 5)
        for i, key in enumerate(keys):
            table.insert(key, request(key, 1, i))
        self.assertGreater(table.capacity, 4)
        for i, key in enumerate(keys):
            self.assertEqual(table.get_history(key), [request(key, 1, i)])
        old_size = table.size
        table.insert(keys[0], request(keys[0], 10, 999))
        self.assertEqual(table.size, old_size)
        self.assertEqual(len(table.get_history(keys[0])), 2)

    def test_random_equivalence(self):
        rng = random.Random(42)
        requests = [request(str(i % 17), rng.randint(1, 10), i) for i in range(500)]
        a, b = (cls() for cls in SYSTEMS)
        for r in requests:
            a.admit_request(r)
            b.admit_request(r)
        for _ in requests:
            self.assertEqual(a.treat_next(), b.treat_next())
        for i in range(17):
            self.assertEqual(a.lookup_fin(str(i)), b.lookup_fin(str(i)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
