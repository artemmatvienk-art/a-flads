class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    
    def append(self, data):
        new = Node(data)
        if not self.head:
            self.head = new
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new

    
    def prepend(self, data):
        new = Node(data)
        new.next = self.head
        self.head = new

    
    def pop_first(self):
        if self.head:
            self.head = self.head.next


    def pop(self):
        if not self.head:
            return
        if not self.head.next:
            self.head = None
        else:
            current = self.head
            while current.next.next:
                current = current.next
            current.next = None

    
    def __str__(self):
        result = []
        current = self.head
        while current:
            result.append(str(current.data))
            current = current.next
        return " -> ".join(result) + " -> None"


list = LinkedList()
list.append(44)
list.append(61)
list.pop_first()
list.prepend(7)
list.append(12)
list.pop()
list.append(24)

print("Linked List:", list)