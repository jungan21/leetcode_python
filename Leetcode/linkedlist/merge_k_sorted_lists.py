# https://leetcode.com/problems/merge-k-sorted-lists/
from Leetcode.linkedlist.listnode import ListNode


class Solution(object):
    def mergeKLists_solution1(self, lists):
        if not lists:
            return None
        return self.solution1_helper(lists, 0, len(lists) - 1)

    def solution1_helper(self, lists, start, end):
        if start == end:
            return lists[start]

        mid = start + (end - start) // 2

        left = self.helper(lists, start, mid)
        right = self.helper(lists, mid + 1, end)

        return self.mergeTwoLists(left, right)

    # Solution2: 2 by 2 merge
    def mergeKLists_solution2(self, lists):
        if not lists:
            return None

        while len(lists) > 1:
            new_lists = []
            for index in range(0, len(lists) - 1, 2):
                merged_list = self.mergeTwoLists(lists[index], lists[index + 1])
                new_lists.append(merged_list)

            if len(lists) % 2 == 1:
                new_lists.append(lists[len(lists) - 1])

            lists = new_lists

        return lists[0]

    # Solution3: priority queue
    def mergeKLists_solution3(self, lists):
        if not lists:
            return None

        while len(lists) > 1:
            new_lists = []
            for index in range(0, len(lists) - 1, 2):
                merged_list = self.mergeTwoLists(lists[index], lists[index + 1])
                new_lists.append(merged_list)

            if len(lists) % 2 == 1:
                new_lists.append(lists[len(lists) - 1])

            lists = new_lists

        return lists[0]

    def mergeTwoLists(self, l1, l2):
        dummy = ListNode(0)
        tmp = dummy
        while l1 != None and l2 != None:
            if l1.val < l2.val:
                tmp.next = l1
                l1 = l1.next
            else:
                tmp.next = l2
                l2 = l2.next
            tmp = tmp.next
        if l1 != None:
            tmp.next = l1
        else:
            tmp.next = l2
        return dummy.next