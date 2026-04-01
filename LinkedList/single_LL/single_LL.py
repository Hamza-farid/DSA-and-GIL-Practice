# Node class represents a single element in the linked list
class Node:
    def __init__(self, val):
        self.val = val        # Store data
        self.next = None      # Pointer to next node


# Singly Linked List class
class SinglyLinkedList:
    def __init__(self) -> None:
        self.head = None      # Initially list is empty


    # 🔹 Append a node at the end
    def append(self, data):
        new_node = Node(data)   # Create new node

        if not self.head:       # If list is empty
            self.head = new_node
        else:
            current = self.head
            while current.next:   # Traverse to last node
                current = current.next
            current.next = new_node   # Attach new node at end


    # 🔹 Traverse (print) the list
    def traverse(self):
        if not self.head:
            print("List is empty")
        else:
            current = self.head
            while current:
                print(current.val, end=" → ")  # Print value
                current = current.next        # Move to next node
            print("None\n")  # End of list


    # 🔹 Insert at a specific position
    def insert_at(self, val, pos):
        new_node = Node(val)

        if pos == 0:   # Insert at head
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head
            prev_node = None
            count = 0

            # Traverse to position
            while current is not None and count < pos:
                prev_node = current
                current = current.next
                count += 1

            prev_node.next = new_node   # Link previous to new node
            new_node.next = current     # Link new node to next node


    # 🔹 Delete a node by value
    def delete(self, val):
        curr = self.head

        if curr is not None:
            if curr.val == val:     # If head needs to be deleted
                self.head = curr.next
                return
            else:
                found = False
                prev = None

                # Traverse to find value
                while curr is not None:
                    if curr.val == val:
                        found = True
                        break
                    prev = curr
                    curr = curr.next

                if found:
                    prev.next = curr.next   # Remove node
                    return
                else:
                    print("Value not found in the list")


    # 🔁 Reverse the linked list (MAIN FUNCTION YOU ASKED)
    def reverse(self):
        prev = None              # Initially previous is None
        curr = self.head         # Start from head

        while curr is not None:
            front = curr.next    # Store next node (IMPORTANT STEP)
            curr.next = prev     # Reverse the link
            prev = curr          # Move prev forward
            curr = front         # Move curr forward

        self.head = prev         # Update head to new first node


# ------------------- TESTING -------------------

sll = SinglyLinkedList()

# Adding elements
sll.append(10)
sll.append(20)
sll.append(30)
sll.append(40)

print("Original List:")
sll.traverse()

# Reverse list
sll.reverse()

print("Reversed List:")
sll.traverse()