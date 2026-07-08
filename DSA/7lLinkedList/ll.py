class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList():
    def __init__(self):
        self.head = None
    def insert(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next != None:
            curr = curr.next
        curr.next = new_node
    
    def index_insert(self, index, data):
        new_node = Node(data)
        if index == 0:  #Test case for inserting at the head also can call insert function here
            self.insert(data)
            return
        
        curr = self.head
        for i in range(index-1):
            curr = curr.next
        
        new_node.next = curr.next
        curr.next = new_node

    def delete_firstnode(self):
        if self.head is None:
            return
        self.head = self.head.next
    def delete_lastnode(self):
        if self.head is None:
            return 
        curr = self.head
        while curr.next != None:
            curr = curr.next
        curr.next = None

    def delete_index(self, index):
        if self.head is None:
            return
        if index == 0:  #Test case for deleting the head node could also call delete_firstnode function here
            self.delete_firstnode()
            return
        curr = self.head
        for i in range(index-1):
            curr = curr.next
        curr.next = curr.next.next

    def reverse(self):
        prev = None
        curr = self.head
        while curr != None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev

    def printlist(self):
        curr = self.head
        while curr != None:
            print(curr.data, end=' ')
            curr = curr.next

node1 = Node(1)
node1.next = Node(3)
node1.next.next = Node(5) 

ll = LinkedList()
ll.head = node1
ll.printlist()

Node1 = Node(2)
Node2 = Node(4)
Node3 = Node(6)
Node1.next = Node2
Node2.next = Node3

ll2 = LinkedList()
ll2.head = Node1
ll2.printlist()
