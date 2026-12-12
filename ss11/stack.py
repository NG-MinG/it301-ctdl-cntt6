# class Node:
#   def __init__(self, data, next=None):
#     self.data = data
#     self.next = next


# class LinkedList:
#   def __init__(self):
#     self.head = None
#     self.tail = None

#   def add(self, value):
#     new_node = Node(value)
#     if self.head is None:
#       self.head = new_node
#       self.tail = new_node
#     else:
#       self.tail.next = new_node
#       self.tail = new_node

#   def remove(self, value):
#     while self.head.data == value:
#       self.head = self.head.next

#     current = self.head
#     while current and current.next and current.next.data != value:
#       current = current.next

#     if current.next == self.tail:
#       self.tail = current

#     if current.next is not None:
#       current.next = current.next.next

#   def printlist(self):
#     current = self.head
#     while current is not None:
#       print(current.data)
#       current = current.next


# linkedlist = LinkedList()
# linkedlist.add(1)
# linkedlist.add(2)
# linkedlist.add(3)
# linkedlist.add(4)

# linkedlist.remove(3)

# linkedlist.printlist()


# class ListStack:
#   def __init__(self):
#     self.my_list = []

#   def push(self, value):
#     self.my_list.append(value)

#   def pop(self):
#     if self.is_empty():
#         raise IndexError("Danh sách rỗng")
#     return self.my_list.pop()

#   def peek(self):
#     if self.is_empty():
#         raise IndexError("Danh sách rỗng")
#     return self.my_list[-1]

#   def is_empty(self):
#     return len(self.my_list) == 0


class Node:
  def __init__(self, data, next=None):
    self.data = data
    self.next = next

class LinkedList:
  def __init__(self):
    self.head = None

  def remove_first(self):
    self.head = self.head.next

  def add_first(self, value):
    new_node = Node(value)
    new_node.next = self.head
    self.head = new_node

  def get_first(self):
    return self.head.data

  def is_empty(self):
    return self.head is None

class LinkedStack:

    def __init__(self):
      self.linkedlist = LinkedList()

    def push(self, value):
      self.linkedlist.add_first(value)

    def pop(self):
      first_value = self.linkedlist.get_first()
      self.linkedlist.remove_first()
      return first_value

    def peek(self):
      return self.linkedlist.get_first()

    def is_empty(self):
      return self.linkedlist.is_empty()
