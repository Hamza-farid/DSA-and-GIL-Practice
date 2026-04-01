class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self) -> None:
        self.head = None

    def append(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

# Example usage
if __name__ == "__main__":
    n1 = LinkedList()
    n1.append(10)
    n1.append(20)
    n1.append(30)
    # Traverse to print the list
    current = n1.head
    while current:
        print(current.val)
        current = current.next