import unittest
from bst import BST


class BSTTests(unittest.TestCase):
    def check(self, values, expected):
        tree = BST()
        for value in values:
            tree.insert(value)
        self.assertEqual(tree.inorder(), expected)
        for key in expected:
            self.assertTrue(tree.search(key))
        self.assertFalse(tree.search(999))

    def test_empty(self):
        self.check([], [])

    def test_single(self):
        self.check([5], [5])

    def test_duplicates(self):
        self.check([2, 2, 1, 2], [1, 2])

    def test_negative_zero(self):
        self.check([0, -3, 4], [-3, 0, 4])

    def test_ascending(self):
        self.check([1, 2, 3, 4], [1, 2, 3, 4])

    def test_descending(self):
        self.check([4, 3, 2, 1], [1, 2, 3, 4])


if __name__ == "__main__":
    unittest.main(verbosity=2)
