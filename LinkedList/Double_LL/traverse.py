class DNode:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, val):
        new_node = DNode(val)
        if self.head is None:
            self.head = self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def traverse(self):
        curr = self.head
        if curr is None:
            print("List is empty")
            return
        while curr:
            print(curr.val)
            curr = curr.next


# usage
dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)
dll.traverse()