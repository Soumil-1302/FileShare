#Trees- a non linear data structure that organizes data hierarchically.
#Each node in a tree can have zero or more child nodes, and there is one root node at the top of the hierarchy. 
#Trees are used in various applications such as file systems, databases, and artificial intelligence.

#Tree Terminologies:
#1. Node: A basic unit of a tree that contains data and references to its child nodes.
#  The last node in a tree is called a leaf node, which has no children.
#  The node that has children is called an internal node.
#2. Root: The topmost node in a tree that has no parent.
#3. Edge: The connection between a parent node and its child node.
#4. Degree: The number of children a node has.
#5. Height: The length of the longest path from the root to a leaf node.
#6. Depth: The length of the path from the root to a specific node.
#7. Subtree: A tree that is a part of another tree, consisting of a node and all its descendants.

#Trees Properties:
#1. A tree does not contain cycles, meaning there is only one path between any two nodes.
#2. The tree is always connected, meaning there is a path between any two nodes.
#3. The number of edges in a tree is always one less than the number of nodes (E = N - 1).
#  for a tree with N nodes, there are N - 1 edges connecting those nodes.
#4. The maximum number of nodes at level L of a binary tree is 2^L.
#5. The maximum number of nodes in a binary tree of height H is 2^(H+1) - 1.
#6. The minimum number of nodes in a binary tree of height H is H + 1.
#7. The height of a binary tree with N nodes is at least log2(N + 1) - 1 and at most N - 1.

#Types of Trees:
#1. Binary Tree: A tree in which each node has at most two children, referred to as the left child and the right child.
#2. Binary Search Tree (BST): A binary tree in which the value of each node is greater than the values of its left child and less than the values of its right child.
#3. AVL Tree: A self-balancing binary search tree where the difference in heights between the left and right subtrees cannot be more than one for any node.
#4. Red-Black Tree: A self-balancing binary search tree where each node has an additional color attribute (red or black) to ensure the tree remains balanced during insertions and deletions.
#5. B-Tree: A self-balancing tree data structure that maintains sorted data and allows for efficient insertion, deletion, and search operations. It is commonly used in databases and file systems. 
