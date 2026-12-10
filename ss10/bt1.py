
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        cur = head 
        pre = None
        while cur is not None:
            if cur.val == val:
                if pre is None:
                    head = cur.next
                else:
                    pre.next = cur.next
            else:
                pre = cur
            cur = cur.next
        return head
        