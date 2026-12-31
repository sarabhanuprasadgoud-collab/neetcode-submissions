# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        while len(lists) > 1:
            merged_lists = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if (i + 1) < len(lists) else None
                merged_lists.append(self.mergerSortedList(l1, l2))
            lists = merged_lists
        return lists[0]
        
    
    def mergerSortedList(self, list1: Optional[ListNode], list2: Optional[ListNode]):
        head, curr1, curr2 = ListNode(), list1, list2
        curr = head
        if curr1 and curr2:
            while curr1 and curr2:
                if curr1.val > curr2.val:
                    curr.next = curr2
                    curr2 = curr2.next
                else:
                    curr.next = curr1
                    curr1 = curr1.next
                curr = curr.next
            curr.next = curr1 or curr2
            return head.next
        elif curr1:
            return curr1
        else:
            return curr2