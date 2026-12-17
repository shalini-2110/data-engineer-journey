
class Solution:

    def merge_lists(self, l1, l2):
        node = ListNode(0)
        ans = node

        while l1 and l2:
            if l1.val < l2.val:
                node.next = l1
                l1 = l1.next
            else:
                node.next = l2
                l2 = l2.next

            node = node.next

        if l1:
            node.next = l1
        else:
            node.next = l2

        return ans.next

    def mergeKLists(self, lists):
        if not lists:
            return None

        result = lists[0]

        for i in range(1, len(lists)):
            result = self.merge_lists(result, lists[i])

        return result
