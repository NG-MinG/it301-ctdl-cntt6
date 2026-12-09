class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class Linkedlist:
    def __init__(self, head=None, tail=None):
        self.head = head
        self.tail = tail

    def add_first(self, new_node: Node):
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    def add_last(self, new_node: Node):
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def add_to(self, new_node: Node, index: int):
        i = 0
        self.current = self.head
        while self.current is not None:
            if i == index - 1:
                tmp = self.current.next
                self.current.next = new_node
                new_node.next = tmp
            i += 1
            self.current = self.current.next

    def printlist(self):
        self.current = self.head
        while self.current is not None:
            print(self.current.data)
            self.current = self.current.next

    def remove_node(self, data):
        self.current = self.head
        while self.current.next is not None:
            if (self.current.next.data == data):
                if self.current.next == self.tail:
                    self.tail = self.current
                self.current.next = self.current.next.next
            else:
                self.current = self.current.next

linkedlist = Linkedlist()
linkedlist.add_first(Node(1))
linkedlist.add_last(Node(2))
linkedlist.add_last(Node(3))
linkedlist.add_last(Node(4))
linkedlist.add_last(Node(3))

linkedlist.remove_node(3)
linkedlist.printlist()
