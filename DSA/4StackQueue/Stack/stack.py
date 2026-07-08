# Stack is a linear data structure that follows the Last In First Out (LIFO) principle.
# The last element added to the stack will be the first one to be removed.
# A stack can be implemented using an array or a linked list. In this implementation, we will use a list to represent the stack.

# Basic operations of a stack include:
# 1. Push: Add an element to the top of the stack.
# 2. Pop: Remove and return the top element of the stack.
# 3. Top: Return the top element of the stack without removing it.
# 4. IsEmpty: Check if the stack is empty.
# 5. IsFull: Check if the stack is full (if a maximum size is defined).
# 6. Size/Length: Return the number of elements in the stack.

##### THE BEST WAY FOR ME IS JUST TO USE A LIST IMPLEMENTATION OF A STACK. 
##### IT IS SIMPLE AND EFFICIENT FOR MOST USE CASES.

# List implementation of a stack

class Stack:

    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        else:
            raise IndexError("Stack is empty")

    def top(self):
        if not self.is_empty():
            return self.stack[-1]
        else:
            raise IndexError("Stack is empty")

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)
    
# Example usage:
if __name__ == "__main__":
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    
    print("Top element:", stack.top())  # Output: Top element: 3
    print("Stack size:", stack.size())   # Output: Stack size: 3
    
    print("Popped element:", stack.pop())  # Output: Popped element: 3
    print("Top element after pop:", stack.top())  # Output: Top element after pop: 2

# Linked List implementation of a stack
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedListStack:
    def __init__(self):
        self.head = None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        data = self.head.data
        self.head = self.head.next
        return data

    def top(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.head.data

    def is_empty(self):
        return self.head == None

    def size(self):
        current = self.head
        count = 0
        while current:
            count += 1
            current = current.next
        return count

# Example usage:
if __name__ == "__main__":
    stack = LinkedListStack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    
    print("Top element:", stack.top())  # Output: Top element: 3
    print("Stack size:", stack.size())   # Output: Stack size: 3
    
    print("Popped element:", stack.pop())  # Output: Popped element: 3
    print("Top element after pop:", stack.top())  # Output: Top element after pop: 2