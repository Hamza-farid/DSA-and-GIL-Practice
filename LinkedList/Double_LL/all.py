class DNode:
    def __init__(self, val):
        self.val = val
        self.prev = None   # points to previous node
        self.next = None   # points to next node


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None   # keeping tail makes append easy/fast

    def append(self, val):
        new_node = DNode(val)

        # if list is empty
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        # connect at the end
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def traverse(self):
        # forward traversal
        curr = self.head
        if curr is None:
            print("List is empty")
            return

        while curr:
            print(curr.val)
            curr = curr.next

    def print_at_pos(self, pos):
        if pos < 0:
            print("Position out of bounds")
            return

        curr = self.head
        count = 0

        while curr is not None and count < pos:
            curr = curr.next
            count += 1

        if curr is None:
            print("Position out of bounds")
            return

        print(curr.val)

    def insert_at(self, val, pos):
        if pos < 0:
            print("Position out of bounds")
            return

        new_node = DNode(val)

        # insert at head
        if pos == 0:
            if self.head is None:
                self.head = new_node
                self.tail = new_node
            else:
                new_node.next = self.head
                self.head.prev = new_node
                self.head = new_node
            return

        # walk to the position
        curr = self.head
        count = 0
        while curr is not None and count < pos:
            curr = curr.next
            count += 1

        # if we reached end, insert at tail (append)
        if curr is None:
            self.append(val)
            return

        # insert before curr
        prev_node = curr.prev
        new_node.prev = prev_node
        new_node.next = curr
        prev_node.next = new_node
        curr.prev = new_node

    def delete_at(self, pos):
        if self.head is None:
            print("List is empty")
            return

        if pos < 0:
            print("Position out of bounds")
            return

        # delete head
        if pos == 0:
            # if only one node
            if self.head == self.tail:
                self.head = None
                self.tail = None
                return

            self.head = self.head.next
            self.head.prev = None
            return

        # walk to the node to delete
        curr = self.head
        count = 0
        while curr is not None and count < pos:
            curr = curr.next
            count += 1

        if curr is None:
            print("Position out of bounds")
            return

        # if deleting tail
        if curr == self.tail:
            self.tail = self.tail.prev
            self.tail.next = None
            return

        # delete in middle
        prev_node = curr.prev
        next_node = curr.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def reverse(self):
        # Reverse by swapping next/prev for every node
        curr = self.head
        while curr:
            front = curr.next      # save next
            curr.next = curr.prev  # swap
            curr.prev = front      # swap
            curr = front           # move forward (using old next)

        # swap head and tail
        self.head, self.tail = self.tail, self.head


# ----------------- usage -----------------
dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)
dll.traverse()
print("---- reverse ----")
dll.reverse()
dll.traverse()
print("---- insert ----")
dll.insert_at(5, 0)
dll.insert_at(15, 2)
dll.traverse()
print("---- delete ----")
dll.delete_at(1)
dll.traverse()
print("---- print_at_pos ----")
dll.print_at_pos(0)
dll.print_at_pos(2)