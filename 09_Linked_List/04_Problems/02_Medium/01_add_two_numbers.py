"""
Add Two Numbers
LeetCode 2 — https://leetcode.com/problems/add-two-numbers/

Numbers reverse order mein stored hain.
Input:  l1=[2,4,3], l2=[5,6,4]  (342 + 465)
Output: [7,0,8]  (807)

Input:  l1=[9,9,9,9,9,9,9], l2=[9,9,9,9]
Output: [8,9,9,9,0,0,0,1]
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_ll(arr):
    if not arr: return None
    head = ListNode(arr[0])
    curr = head
    for v in arr[1:]:
        curr.next = ListNode(v)
        curr = curr.next
    return head

def ll_to_list(head):
    res = []
    while head:
        res.append(head.val)
        head = head.next
    return res


def add_two_numbers(l1, l2):
    """
    Digit by digit add karo with carry.
    Dummy node se result list banao.

    Time: O(max(n, m))
    Space: O(max(n, m)) — result list
    """
    dummy = ListNode(0)
    curr = dummy
    carry = 0

    while l1 or l2 or carry:
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0

        total = val1 + val2 + carry
        carry = total // 10
        digit = total % 10

        curr.next = ListNode(digit)
        curr = curr.next

        if l1: l1 = l1.next
        if l2: l2 = l2.next

    return dummy.next


print("--- Add Two Numbers ---")
print(ll_to_list(add_two_numbers(build_ll([2, 4, 3]), build_ll([5, 6, 4]))))
# [7,0,8]  (342 + 465 = 807)

print(ll_to_list(add_two_numbers(build_ll([0]), build_ll([0]))))
# [0]

print(ll_to_list(add_two_numbers(build_ll([9, 9, 9, 9, 9, 9, 9]), build_ll([9, 9, 9, 9]))))
# [8,9,9,9,0,0,0,1]  (9999999 + 9999 = 10009998)
