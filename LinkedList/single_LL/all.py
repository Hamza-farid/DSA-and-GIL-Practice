class Node:
    def __init__(self,val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self) -> None:
        self.head = None

    def insert_at(self,val,pos):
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
    def reverse_traverse(self):
        curr = self.head         # Start with the head node as the current node
        prev = None              # Previous node is initially None (end of reversed list)
        while curr:              # Loop through the list until all nodes are processed
            front = curr.next    # Save the next node (so we don't lose the rest of the list)
            curr.next = prev     # Reverse the link: point current node to previous node
            prev = curr          # Move previous to current node (advance for next iteration)
            curr = front         # Move current to the next node (advance in original list)
        self.head = prev  # Update head to the new front of the list

    def append(self,val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def delete_at(self,pos):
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
    def traverse(self):
        if not self.head:
            print("List is empty")
        else:
            current = self.head
            while current:
                print(current.val)
                current = current.next
            # print()

    def print_at_pos(self,pos):
        if not self.head:
            print("List is empty")
            return
        current = self.head
        count = 0
        while current is not None and count < pos:
            current = current.next
            count += 1
        if current is None:
            print("Position out of bounds")
            return
        print(current.val)

n1 = LinkedList()
n1.append(10)
n1.append(20)
n1.append(30)
n1.traverse()
print("-------------------")
n1.reverse_traverse()  # Reverse the list
n1.traverse()  # Traverse the reversed list
print("-------------------")
n1.insert_at(5,0)
n1.insert_at(15,2)
n1.traverse()
print("-------------------")
n1.print_at_pos(0)
n1.print_at_pos(2)