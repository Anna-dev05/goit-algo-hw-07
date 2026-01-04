from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Iterable


@dataclass
class Node:
    value: float
    left: Optional["Node"] = None
    right: Optional["Node"] = None


class BST:
    def __init__(self):
        self.root: Optional[Node] = None

    def insert(self, value: float) -> None:
        """Стандартна вставка в BST."""
        if self.root is None:
            self.root = Node(value)
            return

        cur = self.root
        while True:
            if value < cur.value:
                if cur.left is None:
                    cur.left = Node(value)
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = Node(value)
                    return
                cur = cur.right


def find_max(root: Optional[Node]) -> Optional[float]:
    """
    Завдання 1:
    Найбільше значення в BST — це найправіший вузол.
    """
    if root is None:
        return None
    cur = root
    while cur.right is not None:
        cur = cur.right
    return cur.value


def find_min(root: Optional[Node]) -> Optional[float]:
    """
    Завдання 2:
    Найменше значення в BST — це найлівіший вузол.
    """
    if root is None:
        return None
    cur = root
    while cur.left is not None:
        cur = cur.left
    return cur.value


def sum_values(root: Optional[Node]) -> float:
    """
    Завдання 3:
    Сума всіх значень у дереві — обхід усіх вузлів (рекурсивно).
    """
    if root is None:
        return 0.0
    return root.value + sum_values(root.left) + sum_values(root.right)


def build_bst(values: Iterable[float]) -> BST:
    tree = BST()
    for v in values:
        tree.insert(v)
    return tree


if __name__ == "__main__":
    values = [10, 5, 3, 7, 20, 15, 30]
    bst = build_bst(values)

    print("Values:", values)
    print("Min:", find_min(bst.root))
    print("Max:", find_max(bst.root))
    print("Sum:", sum_values(bst.root))
