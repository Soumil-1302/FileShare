#Binary Tree
#A binary tree is a data structure in which each parent node can have at most
#two child nodes, referred to as the left child and the right child.

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

#Types of Binary Trees:
#1. Full Binary Tree: A binary tree in which every node has either 0 or 2 children.
#2. Complete Binary Tree: A binary tree in which every level, except possibly the last, is completely filled, and all nodes are as far left as possible.
#   In a complete binary tree, all levels are fully filled except possibly the last level, which is filled from left to right.
#3. Perfect Binary Tree: A binary tree in which all internal nodes have two children and all leaf nodes are at the same level.
#4. Balanced Binary Tree: A binary tree in which the difference in height between the left and right subtrees of any node is no more than one.
#5. Degenerate Tree: A binary tree in which each parent node has only one child, resulting in a structure that resembles like a linked list.
#6. Skewed Binary Tree: A binary tree in which all the nodes are either to the left or to the right, resulting in a structure that resembles a linked list.

class BinaryTree:
    def __init__(self, root_value):
        self.root = Node(root_value)

    def insert_left(self, current_node, value):
        if current_node.left is None:
            current_node.left = Node(value)
        else:
            new_node = Node(value)
            new_node.left = current_node.left
            current_node.left = new_node

    def insert_right(self, current_node, value):
        if current_node.right is None:
            current_node.right = Node(value)
        else:
            new_node = Node(value)
            new_node.right = current_node.right
            current_node.right = new_node

    #Inorder Traversal: Recursively visit the left subtree first, then visit the root node, and finally visit the right subtree.
    def inorder_traversal(self, node):
        if node is not None:
            self.inorder_traversal(node.left)
            print(node.value, end=' ')
            self.inorder_traversal(node.right)

    #Preorder Traversal: Visit the root node first, then recursively visit the left subtree, followed by the right subtree.
    def preorder_traversal(self, node):
        if node is not None:
            print(node.value, end=' ')
            self.preorder_traversal(node.left)
            self.preorder_traversal(node.right)

    #Postorder Traversal: Recursively visit the left subtree first, then the right subtree, and finally visit the root node.
    def postorder_traversal(self, node):
        if node is not None:
            self.postorder_traversal(node.left)
            self.postorder_traversal(node.right)
            print(node.value, end=' ')
    
    #Level Order Traversal: Visit the nodes level by level, starting from the root and moving down to the leaves. This can be implemented using a queue data structure.
    def level_order_traversal(self):
        if self.root is None:
            return
        
        queue = [self.root]
        
        while queue:
            current_node = queue.pop(0)
            print(current_node.value, end=' ')
            
            if current_node.left is not None:
                queue.append(current_node.left)
            if current_node.right is not None:
                queue.append(current_node.right)
    
    def zigzag_traversal(self):
        if self.root is None:
            return
        
        current_level = [self.root]
        left_to_right = True
        
        while current_level:
            level_values = []
            next_level = []
            
            for node in current_level:
                level_values.append(node.value)
                if node.left is not None:
                    next_level.append(node.left)
                if node.right is not None:
                    next_level.append(node.right)
            
            if not left_to_right:
                level_values.reverse()
            
            print(' '.join(map(str, level_values)), end=' ')
            current_level = next_level
            left_to_right = not left_to_right

    