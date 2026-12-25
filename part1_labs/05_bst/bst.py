"""İkili axtarış ağacı: solda kiçik, sağda böyük açarlar."""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    key: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return True
        cur = self.root
        while True:
            if key == cur.key:
                return False
            if key < cur.key:
                if cur.left is None:
                    cur.left = Node(key)
                    return True
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = Node(key)
                    return True
                cur = cur.right

    def search(self, key):
        cur = self.root
        while cur is not None:
            if cur.key == key:
                return True
            cur = cur.left if key < cur.key else cur.right
        return False

    def inorder(self):
        # İterativ traversal: sol, kök, sağ; rekursiya limiti yoxdur.
        result, stack = [], []
        cur = self.root
        while cur is not None or stack:
            while cur is not None:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            result.append(cur.key)
            cur = cur.right
        return result


if __name__ == "__main__":
    tree = BST()
    for key in [8, 3, 10, 1, 6, 14, 4]:
        tree.insert(key)
    print("Inorder:", tree.inorder())
    print("6 tapıldı:", tree.search(6))
