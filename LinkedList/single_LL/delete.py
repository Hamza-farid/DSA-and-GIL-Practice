class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self) -> None:
        self.head = None

    def delete_at(self, pos):
        if not self.head:
            print("List is empty")
            return
        if pos == 0:
            self.head = self.head.next
            return
        current = self.head
        prev_node = None
        count = 0
        while current is not None and count < pos:
            prev_node = current
            current = current.next
            count += 1
        if current is None:
            print("Position out of bounds")
            return
        prev_node.next = current.next

# Example usage
if __name__ == "__main__":
    n1 = LinkedList()
    # Add nodes manually for demonstration
    n1.head = Node(10)
    n1.head.next = Node(20)
    n1.head.next.next = Node(30)
    # Delete node at position 1 (value 20)
    n1.delete_at(1)
    # Traverse to print the list
    current = n1.head
    while current:
        print(current.val)
        current = current.next