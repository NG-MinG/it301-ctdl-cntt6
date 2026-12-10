class MyLinkedList:

    def __init__(self, val= None):
        self.head = None
        self.val = val
        self.tail = None
        self.next = None
        self.size = 0

    def get(self, index: int) -> int:
        count = 0
        curr = self.head
        while curr:
            if count == index:
                return curr.val
            curr = curr.next
            count += 1
        return -1

    def addAtHead(self, val: int) -> None:
        curr = self.head
        new_node = MyLinkedList(val)

        if curr is None:
            self.head = new_node
            self.tail = new_node
            self.size += 1
            return
        
        new_node.next = self.head
        self.head = new_node
        self.size += 1
        

    def addAtTail(self, val: int) -> None:
        curr = self.head
        new_node = MyLinkedList(val)

        if self.head is None:
            self.addAtHead(val)
            return 
        
        self.tail.next = new_node
        self.tail = new_node
        self.size += 1
        

    def addAtIndex(self, index: int, val: int) -> None:
        prev = None
        curr = self.head
        count = 0 
        new_node = MyLinkedList(val)
        
        if index == 0:
            self.addAtHead(val)
            return
        
        if index == self.size:
            self.addAtTail(val)
            return
        
        while curr: 
            if count == index:
                prev.next = new_node
                new_node.next = curr
                self.size += 1
                return
            else:
                prev = curr
            count += 1
            curr = curr.next

    def deleteAtIndex(self, index: int) -> None:
        prev = None 
        curr = self.head
        count = 0

        while curr: 
            if count == index:
                if self.head == curr:
                    self.head = curr.next
                    if self.head is None:
                        self.tail = None
                else:
                    prev.next = curr.next
                    if curr == self.tail:
                        self.tail = prev
                self.size -= 1
            else:
                prev = curr
            count += 1
            curr = curr.next


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
