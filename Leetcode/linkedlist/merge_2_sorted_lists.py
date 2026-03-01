from Leetcode.linkedlist.listnode import ListNode


class Solution(object):
    def mergeTwoLists(self, l1, l2):
        if not l1 and not l2:
            return None
        elif not l1:
            return l2
        elif not l2:
            return l1

        dummyHead = ListNode(0)
        cur = dummyHead
        while l1 and l2:  # while l1 != None and l2 != None:
            if l1.val < l2.val:
                cur.next = l1
                l1 = l1.next
            else:
                cur.next = l2
                l2 = l2.next
            cur = cur.next

        if l1:  # if l1 != None:
            cur.next = l1

        if l2:  # if l2 != None:
            cur.next = l2

        return dummyHead.next
