"""AVL tree insertion with imbalance detection and rotations."""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    return node.height if node else 0


def update(node):
    node.height = 1 + max(height(node.left), height(node.right))


def balance(node):
    return height(node.left) - height(node.right)


def rotate_right(z):
    y = z.left
    z.left = y.right
    y.right = z
    update(z)
    update(y)
    return y


def rotate_left(z):
    y = z.right
    z.right = y.left
    y.left = z
    update(z)
    update(y)
    return y


def insert(node, key):
    # 1. Normal BST insertion
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node  # duplicates are ignored

    # 2. Update height and check for imbalance
    update(node)
    bf = balance(node)

    # 3. Fix the imbalance
    if bf > 1:
        if key < node.left.key:
            print(f"Imbalance at {node.key}: LL case")
        else:
            print(f"Imbalance at {node.key}: LR case")
            node.left = rotate_left(node.left)
        return rotate_right(node)
    if bf < -1:
        if key > node.right.key:
            print(f"Imbalance at {node.key}: RR case")
        else:
            print(f"Imbalance at {node.key}: RL case")
            node.right = rotate_right(node.right)
        return rotate_left(node)

    return node


def show(node, level=0, label="Root"):
    if node:
        print("    " * level + f"{label}: {node.key} (BF={balance(node)})")
        show(node.left, level + 1, "L")
        show(node.right, level + 1, "R")


if __name__ == "__main__":
    root = None
    for key in map(int, input("Keys separated by spaces: ").split()):
        root = insert(root, key)
    show(root)
