class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Add node at the beginning
    def addAtFirst(self, data):
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
        else:
            newNode.next = self.head
            self.head.prev = newNode
            self.head = newNode

    # Add node at the end
    def addAtEnd(self, data):
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = newNode
        newNode.prev = temp

    # Add node at specific position
    def AddAtSpecificLocation(self, data, position):
        newNode = Node(data)

        # If position is 1 → insert at beginning
        if position == 1:
            newNode.next = self.head
            if self.head:
                self.head.prev = newNode
            self.head = newNode
            return

        temp = self.head
        count = 1
        while temp and count < position - 1:
            temp = temp.next
            count += 1

        if temp is None:
            print("Position out of range!")
            return

        newNode.next = temp.next
        newNode.prev = temp
        if temp.next:
            temp.next.prev = newNode
        temp.next = newNode

    # Delete node from beginning
    def DeleteAtFirst(self):
        if self.head is None:
            print("List is Empty!")
            return
        temp = self.head
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        print(f"{temp.data} is Deleted Node!")

    # Delete node from end
    def DeleteAtEnd(self):
        if self.head is None:
            print("List is Empty!")
            return
        if self.head.next is None:
            print(f"Deleted Node: {self.head.data}")
            self.head = None
            return
        temp = self.head
        while temp.next.next:
            temp = temp.next
        print(f"Deleted Node: {temp.next.data}")
        temp.next = None

    # Delete node at specific location
    def DeleteAtspecificLocation(self, position):
        if self.head is None:
            print("List is Empty!")
            return

        temp = self.head
        count = 1

        # If deleting first node
        if position == 1:
            print(f"Deleted Node: {temp.data}")
            self.head = temp.next
            if self.head:
                self.head.prev = None
            return

        while temp and count < position:
            temp = temp.next
            count += 1

        if temp is None:
            print("Position out of range!")
            return

        print(f"Deleted Node: {temp.data}")
        if temp.next:
            temp.next.prev = temp.prev
        if temp.prev:
            temp.prev.next = temp.next

    # Display the list
    def display(self):
        if self.head is None:
            print("List is Empty!")
            return
        temp = self.head
        print("Nodes of Doubly Linked List:")
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")


DList = DoublyLinkedList()
DList.addAtFirst(10)
DList.addAtFirst(20)
DList.addAtFirst(30)
DList.addAtFirst(40)

DList.display()

DList.AddAtSpecificLocation(25, 3)
DList.display()

DList.DeleteAtFirst()
DList.display()

DList.DeleteAtEnd()
DList.display()

DList.DeleteAtspecificLocation(2)
DList.display()
