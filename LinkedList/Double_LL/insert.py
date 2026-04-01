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

    def insert_at(self, val, pos):
        if pos < 0:
            print("Position out of bounds")
            return

        new_node = DNode(val)

        # insert at head
        if pos == 0:
            if self.head is None:
                self.head = self.tail = new_node
            else:
                new_node.next = self.head
                self.head.prev = new_node
                self.head = new_node
            return

        # move to the node at index = pos
        curr = self.head
        count = 0
        while curr is not None and count < pos:
            curr = curr.next
            count += 1

        # if pos is at end -> append
        if curr is None:
            self.append(val)
            return

        # insert before curr (middle insert)
        prev_node = curr.prev
        new_node.prev = prev_node
        new_node.next = curr
        prev_node.next = new_node
        curr.prev = new_node


# usage
dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)

dll.insert_at(5, 0)     # 5,10,20,30
dll.insert_at(15, 2)    # 5,10,15,20,30
dll.insert_at(99, 10)   # out of range -> appends at end

dll.traverse()