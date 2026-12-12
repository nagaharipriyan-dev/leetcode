# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:

        def linked_list_num(ll: ListNode):
            num = 0

            place_value = 1
            current = ll
            while (current is not None):
                num += (place_value * current.val)
                place_value *= 10
                current = current.next
            
            return num
        
        def create_linked_list(num):
            
            if num == 0:
                return ListNode(0)

            temp = num
            dummy = ListNode(0)
            current = dummy
            while temp > 0:
                digit = temp % 10
                current.next = ListNode(digit)
                current = current.next
                temp //= 10
            
            return dummy.next

        num_1, num_2 = linked_list_num(l1), linked_list_num(l2)
        
        return create_linked_list(num_1 + num_2)
