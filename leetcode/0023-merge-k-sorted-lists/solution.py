
class Solution:
    def mergeKLists(self, lists):

        if not lists:
            return None

        result = lists[0]

        for i in range(1, len(lists)):
            l1 = result
            l2 = lists[i]

            dummy = ListNode(0)
            node = dummy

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

            result = dummy.next

        return result

        
