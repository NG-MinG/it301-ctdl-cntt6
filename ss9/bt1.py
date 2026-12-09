#https://leetcode.com/problems/remove-linked-list-elements/description/
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        tmp = ListNode(0)
        head2 = tmp
        current = head

        while current is not None:
            if current.val != val:
                tmp.next = ListNode(current.val)
                tmp = tmp.next
            current = current.next
        return head2.next
        