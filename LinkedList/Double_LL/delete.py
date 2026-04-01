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

    def delete_at(self, pos):
        if self.head is None:
            print("List is empty")
            return
        if pos < 0:
            print("Position out of bounds")
            return

        # delete head
        if pos == 0:
            if self.head == self.tail:   # only one node
                self.head = self.tail = None
                return
            self.head = self.head.next
            self.head.prev = None
            return

        # move to node at index = pos
        curr = self.head
        count = 0
        while curr is not None and count < pos:
            curr = curr.next
            count += 1

        if curr is None:
            print("Position out of bounds")
            return

        # delete tail
        if curr == self.tail:
            self.tail = self.tail.prev
            self.tail.next = None
            return

        # delete middle
        prev_node = curr.prev
        next_node = curr.next
        prev_node.next = next_node
        next_node.prev = prev_node


# usage
dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)
dll.append(40)

dll.delete_at(0)   # delete head
dll.delete_at(1)   # delete middle
dll.delete_at(10)  # out of bounds

dll.traverse()