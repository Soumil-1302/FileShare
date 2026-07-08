# Queue is a linear data structure that follows the First In First Out (FIFO) principle.
# The first element added to the queue will be the first one to be removed.
# A queue can be implemented using an array or a linked list. In this implementation, we will use a list to represent the queue.

# Basic operations of a queue include:
# 1. Enqueue/append: Add an element to the rear of the queue.
# 2. Dequeue/remove: Remove and return the front element of the queue.
# 3. Front: Return the front element of the queue without removing it.
# 4. IsEmpty: Check if the queue is empty.
# 5. Size/Length: Return the number of elements in the queue.

# List implementation of a queue
class Queue:

    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        else:
            raise IndexError("Queue is empty")

    def front(self):
        if not self.is_empty():
            return self.queue[0]
        else:
            raise IndexError("Queue is empty")

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

# Linked List implementation of a queue
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedListQueue:

    def __init__(self):
        self.front_node = None
        self.rear_node = None
        self.size_count = 0

    def enqueue(self, item):
        new_node = Node(item)
        if self.rear_node is None:
            self.front_node = new_node
            self.rear_node = new_node
        else:
            self.rear_node.next = new_node
            self.rear_node = new_node
        self.size_count += 1

    def dequeue(self):
        if not self.is_empty():
            removed_data = self.front_node.data
            self.front_node = self.front_node.next
            if self.front_node is None:
                self.rear_node = None
            self.size_count -= 1
            return removed_data
        else:
            raise IndexError("Queue is empty")

    def front(self):
        if not self.is_empty():
            return self.front_node.data
        else:
            raise IndexError("Queue is empty")

    def is_empty(self):
        return self.size_count == 0

    def size(self):
        return self.size_count
    
# Types of Queues:
# 1. Circular Queue: A circular queue is a linear data structure that follows the FIFO principle but connects the end of the queue back to the front, forming a circle. This allows for efficient use of space and avoids the need for shifting elements when dequeuing.
# 2. Priority Queue: A priority queue is a data structure where each element has a
#priority associated with it. Elements with higher priority are dequeued before elements with lower priority, regardless of their order in the queue.
# 3. Deque (Double-Ended Queue): A deque is a data structure that allows elements to be added or removed from both the front and rear of the queue. It can be used as both a stack and a queue, providing more flexibility in how elements are managed.
# 4. Circular Queue: A circular queue is a linear data structure that follows the FIFO principle but connects the end of the queue back to the front, forming a circle. This allows for efficient use of space and avoids the need for shifting elements when dequeuing.