# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head
        next1 = None
        while cur is not None:
            print(f"before: {prev.val if prev is not None else 'null'} {cur.val if cur is not None else 'null'} {next1.val if next1 is not None else 'null'}")
            next1 = cur.next
            cur.next = prev
            prev = cur
            cur = next1
            print(f"after: {prev.val if prev is not None else 'null'} {cur.val if cur is not None else 'null'} {next1.val if next1 is not None else 'null'}")
        return prev

        