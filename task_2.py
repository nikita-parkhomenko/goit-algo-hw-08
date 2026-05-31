class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert(self.root, key)

    def _insert(self, node, key):
        if key < node.key:
            if node.left is None:
                node.left = Node(key)
            else:
                self._insert(node.left, key)
        else:
            if node.right is None:
                node.right = Node(key)
            else:
                self._insert(node.right, key)

    def sum_all(self):
        return self._sum(self.root)

    def _sum(self, node):
        if node is None:
            return 0
        return node.key + self._sum(node.left) + self._sum(node.right)


tree = BST()
for value in [10, 5, 20, 3, 7, 15, 25]:
    tree.insert(value)

print("Сума всіх значень у дереві:", tree.sum_all())
