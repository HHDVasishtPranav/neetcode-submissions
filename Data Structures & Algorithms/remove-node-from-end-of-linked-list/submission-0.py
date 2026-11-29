# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # Step 1: Calculate length
        length = 0
        curr = head

        while curr:
            length += 1
            curr = curr.next

        # Step 2: Find position to remove (0-based)
        removepos = length - n

        # Step 3: Create dummy node
        dummy = ListNode(0)
        dummy.next = head

        # Step 4: Traverse to node before removal position
        temp = dummy

        for i in range(removepos):
            temp = temp.next

        # Step 5: Skip the node to remove
        temp.next = temp.next.next

        return dummy.next
