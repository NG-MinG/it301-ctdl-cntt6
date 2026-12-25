# https://leetcode.com/problems/remove-linked-list-elements/description/
# Cách dùng một biến chạy (current.next) kèm nút tạm đứng trước head.
# Nối lại chính các nút cũ, không tạo nút mới: O(n) thời gian, O(1) bộ nhớ phụ.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        dummy = ListNode(0, head)       # nút tạm giúp nút đầu cũng có nút đứng trước
        current = dummy
        while current.next is not None:
            if current.next.val == val:
                current.next = current.next.next    # nối tắt, current đứng yên để xét nút kế tiếp
            else:
                current = current.next
        return dummy.next


def build(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head):
    result = []
    while head is not None:
        result.append(head.val)
        head = head.next
    return result


if __name__ == "__main__":
    s = Solution()
    print(to_list(s.removeElements(build([1, 2, 6, 3, 4, 5, 6]), 6)))   # [1, 2, 3, 4, 5]
    print(to_list(s.removeElements(build([7, 7, 7, 7]), 7)))            # []
    print(to_list(s.removeElements(build([]), 1)))                      # []
