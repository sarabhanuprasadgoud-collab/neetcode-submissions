# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head
        while cur is not None:
            next1 = cur.next
            print('prev:', prev.val if prev is not None else 'null')
            print('cur:', cur.val if cur is not None else 'null')
            print('next:', next1.val if next1 is not None else 'null')
            cur.next = prev
            prev = cur
            cur = next1
        return prev

        