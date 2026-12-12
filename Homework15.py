class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):
    if root is None:
        return True

    if root.data <= min_val or root.data >= max_val:
        return False

    return (is_valid_bst(root.left, min_val, root.data) and
            is_valid_bst(root.right, root.data, max_val))


root = TreeNode(25)
root.left = TreeNode(14)
root.right = TreeNode(33)

print("is valid bst:", is_valid_bst(root))
