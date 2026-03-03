class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Create nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# Link nodes
node1.next = node2
node2.next = node3
node3.next = None

# Traverse and display
print("\nTraversing Forward:")
currentNode = node1
while currentNode is not None:
    print(currentNode.data, end="->")
    currentNode = currentNode.next
print("None")
