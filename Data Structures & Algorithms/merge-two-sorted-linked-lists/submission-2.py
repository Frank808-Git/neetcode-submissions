# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        elif not list2:
            return list1

        curr1 = list1
        curr2 = list2

        start = ListNode()
        end = start

        while(curr1 and curr2):
            if curr1.val <= curr2.val:
                end.next = curr1
                curr1 = curr1.next
            else:
                end.next = curr2
                curr2 = curr2.next
            end = end.next
        
        end.next = curr1 or curr2
        
        return start.next

