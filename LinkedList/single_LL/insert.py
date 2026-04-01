class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self) -> None:
        self.head = None

    def insert_at(self, val, pos):
        new_node = Node(val)
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head
            prev_node = None
            count = 0
            while current is not None and count < pos:
                prev_node = current
                current = current.next
                count += 1
            prev_node.next = new_node
            new_node.next = current

# Example usage
if __name__ == "__main__":
    n1 = LinkedList()
    # Add nodes manually for demonstration
    n1.head = Node(10)
    n1.head.next = Node(20)
    n1.head.next.next = Node(30)
    # Insert 5 at position 0, 15 at position 2
    n1.insert_at(5, 0)
    n1.insert_at(15, 2)
    # Traverse to print the list
    current = n1.head
    while current:
        print(current.val)
        current = current.next