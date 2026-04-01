class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self) -> None:
        self.head = None

    def traverse(self):
        if not self.head:
            print("List is empty")
        else:
            current = self.head
            while current:
                print(current.val)
                current = current.next

# Example usage
if __name__ == "__main__":
    n1 = LinkedList()
    # Add nodes manually for demonstration
    n1.head = Node(10)
    n1.head.next = Node(20)
    n1.head.next.next = Node(30)
    n1.traverse()