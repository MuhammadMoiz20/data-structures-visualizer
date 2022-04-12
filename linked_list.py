
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node


    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements
    
    def insert(self, data, position):
        new_node = Node(data)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        for _ in range(position - 1):
            if current is None:
                raise IndexError('Position out of bounds')
            current = current.next
        new_node.next = current.next
        current.next = new_node


    def delete(self, data):
        current = self.head
        previous = None
        while current:
            if current.data == data:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                return True
            previous = current
            current = current.next
        return False

# Backfill update on 2022-03-11 09:54:53
# Authored by backfill-2022.sh
# Backfill update on 2022-03-11 14:05:29
# Authored by backfill-2022.sh
# Backfill update on 2022-03-11 17:57:31
# Authored by backfill-2022.sh
# Backfill update on 2022-04-09 11:18:37
# Authored by backfill-2022.sh
# Backfill update on 2022-04-09 15:33:19
# Authored by backfill-2022.sh
# Backfill update on 2022-04-09 19:48:53
# Authored by backfill-2022.sh
