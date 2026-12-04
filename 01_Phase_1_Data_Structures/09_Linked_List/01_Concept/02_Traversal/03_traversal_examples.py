"""
Traversal Examples — Common operations using traversal
Print, Search, Count, Sum, Min/Max, Nth node, Check sorted

Time: O(n) all
Space: O(1) most
"""

# ============================================================
# SETUP
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_ll(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head

def print_ll(head):
    nodes = []
    curr = head
    while curr:
        nodes.append(str(curr.val))
        curr = curr.next
    print(" → ".join(nodes) + " → None")


# ============================================================
# 1. PRINT ALL VALUES
# ============================================================

"""
print_ll(head) — har node ka val print karo

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

  curr=[10] → append "10"
  curr=[20] → append "20"
  curr=[30] → append "30"
  curr=[40] → append "40"
  curr=[50] → append "50"
  curr=None → join with " → " + " → None"

Output: 10 → 20 → 30 → 40 → 50 → None
"""

print("--- 1. Print ---")
head = build_ll([10, 20, 30, 40, 50])
print_ll(head)


# ============================================================
# 2. SEARCH — first occurrence
# ============================================================

"""
search(head, target) — pehla occurrence dhundo, index return karo

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
search(head, 30):

  index=0  curr=[10]  10==30? No  → move
  index=1  curr=[20]  20==30? No  → move
  index=2  curr=[30]  30==30? YES → return 2

  [10]──→[20]──→[30]──→[40]──→[50]
   0      1      2
                 ↑
            found at index 2

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
search(head, 99):

  Traverse all 5 nodes, 99 kabhi nahi mila
  curr=None → loop ends
  Return: -1
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

print("\n--- 2. Search ---")

def search(head, target):
    curr = head
    index = 0
    while curr:
        if curr.val == target:
            return index
        curr = curr.next
        index += 1
    return -1

print("Search 30:", search(head, 30))   # 2
print("Search 99:", search(head, 99))   # -1


# ============================================================
# 3. COUNT — total nodes
# ============================================================

"""
count(head) — kitne nodes hain list mein

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

  n=0  curr=[10] → n=1, move
  n=1  curr=[20] → n=2, move
  n=2  curr=[30] → n=3, move
  n=3  curr=[40] → n=4, move
  n=4  curr=[50] → n=5, move
  curr=None → return 5

  [10]──→[20]──→[30]──→[40]──→[50]──→None
   1      2      3      4      5

Return: 5
"""

print("\n--- 3. Count ---")

def count(head):
    n = 0
    curr = head
    while curr:
        n += 1
        curr = curr.next
    return n

print("Count:", count(head))   # 5


# ============================================================
# 4. SUM
# ============================================================

"""
total_sum(head) — saare node values ka total

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

  s=0    curr=[10] → s=10,  move
  s=10   curr=[20] → s=30,  move
  s=30   curr=[30] → s=60,  move
  s=60   curr=[40] → s=100, move
  s=100  curr=[50] → s=150, move
  curr=None → return 150

  10 + 20 + 30 + 40 + 50 = 150
"""

print("\n--- 4. Sum ---")

def total_sum(head):
    s = 0
    curr = head
    while curr:
        s += curr.val
        curr = curr.next
    return s

print("Sum:", total_sum(head))   # 150


# ============================================================
# 5. MIN AND MAX
# ============================================================

"""
find_min / find_max — sabse chhota aur sabse bada dhundo

Working on: head → [30 | •]──→ [10 | •]──→ [50 | •]──→ [20 | •]──→ [40 | None]

find_min:
  Start: mn = head.val = 30
  curr=[10]  10 < 30? YES → mn=10
  curr=[50]  50 < 10? No
  curr=[20]  20 < 10? No
  curr=[40]  40 < 10? No
  Return: 10

  [30]──→[10]──→[50]──→[20]──→[40]
          ↑
        mn=10 (smallest found)

find_max:
  Start: mx = head.val = 30
  curr=[10]  10 > 30? No
  curr=[50]  50 > 30? YES → mx=50
  curr=[20]  20 > 50? No
  curr=[40]  40 > 50? No
  Return: 50

  [30]──→[10]──→[50]──→[20]──→[40]
                  ↑
                mx=50 (largest found)
"""

print("\n--- 5. Min / Max ---")

def find_min(head):
    if not head:
        return None
    mn = head.val
    curr = head.next
    while curr:
        if curr.val < mn:
            mn = curr.val
        curr = curr.next
    return mn

def find_max(head):
    if not head:
        return None
    mx = head.val
    curr = head.next
    while curr:
        if curr.val > mx:
            mx = curr.val
        curr = curr.next
    return mx

head2 = build_ll([30, 10, 50, 20, 40])
print("Min:", find_min(head2))   # 10
print("Max:", find_max(head2))   # 50


# ============================================================
# 6. NTH NODE FROM START
# ============================================================

"""
get_nth(head, n) — n-th node dhundo (0-indexed)

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

get_nth(head, 2):
  n=2 steps chalte hain head se:

  Step 0: curr = head = [10]
  Step 1: curr = [20]
  Step 2: curr = [30]   ← stop, return curr.val = 30

  [10]──→[20]──→[30]──→[40]──→[50]
   0      1      2
                 ↑
            return 30

get_nth(head, 9):
  9 steps chalte hain par list mein sirf 5 nodes hain
  curr = None → return None
"""

print("\n--- 6. Nth Node from Start ---")

def get_nth(head, n):
    """0-indexed"""
    curr = head
    for _ in range(n):
        if not curr:
            return None
        curr = curr.next
    return curr.val if curr else None

head = build_ll([10, 20, 30, 40, 50])
print("0th:", get_nth(head, 0))   # 10
print("2nd:", get_nth(head, 2))   # 30
print("4th:", get_nth(head, 4))   # 50
print("9th:", get_nth(head, 9))   # None


# ============================================================
# 7. NTH NODE FROM END
# ============================================================

"""
get_nth_from_end(head, n) — end se n-th node dhundo

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

Two-pointer technique:
  1. fast ko pehle n steps aage bhejo
  2. phir slow aur fast ko saath chalao
  3. fast = None hone par, slow = n-th from end

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
get_nth_from_end(head, 2):

Phase 1 — fast ko 2 steps aage bhejo:
  fast = slow = head = [10]

  Step 1: fast → [20]
  Step 2: fast → [30]

  [10]──→[20]──→[30]──→[40]──→[50]──→None
    ↑              ↑
   slow           fast   (gap = 2)

Phase 2 — dono saath chalao jab tak fast = None:
  Move 1: slow=[20], fast=[40]

  [10]──→[20]──→[30]──→[40]──→[50]──→None
           ↑              ↑
          slow            fast

  Move 2: slow=[30], fast=[50]

  [10]──→[20]──→[30]──→[40]──→[50]──→None
                   ↑              ↑
                  slow            fast

  Move 3: slow=[40], fast=None → STOP

  [10]──→[20]──→[30]──→[40]──→[50]──→None
                          ↑
                         slow  ← 2nd from end!

Return: slow.val = 40
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Why does this work?
  fast aur slow ke beech hamesha n nodes ka gap rehta hai.
  Jab fast list ke bahar (None) hota hai,
  slow exactly n-th from end pe hota hai.
"""

print("\n--- 7. Nth Node from End ---")

def get_nth_from_end(head, n):
    """
    Two-pointer approach:
    fast ko n steps aage bhejo, phir slow aur fast saath chalao
    fast None pe pahunche to slow n-th from end pe hoga
    """
    fast = slow = head
    for _ in range(n):
        if not fast:
            return None
        fast = fast.next
    while fast:
        slow = slow.next
        fast = fast.next
    return slow.val if slow else None

head = build_ll([10, 20, 30, 40, 50])
print("1st from end:", get_nth_from_end(head, 1))   # 50
print("2nd from end:", get_nth_from_end(head, 2))   # 40
print("5th from end:", get_nth_from_end(head, 5))   # 10


# ============================================================
# 8. CHECK IF SORTED
# ============================================================

"""
is_sorted(head) — list sorted (ascending) hai ya nahi

Working on: head → [1 | •]──→ [2 | •]──→ [3 | •]──→ [4 | •]──→ [5 | None]

  Condition: har node ka val <= next node ka val

  curr=[1]  curr.next=[2]  1 > 2? No  → move
  curr=[2]  curr.next=[3]  2 > 3? No  → move
  curr=[3]  curr.next=[4]  3 > 4? No  → move
  curr=[4]  curr.next=[5]  4 > 5? No  → move
  curr=[5]  curr.next=None → stop
  Return: True  ✓

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Working on: head → [1 | •]──→ [3 | •]──→ [2 | •]──→ [4 | •]──→ [5 | None]

  curr=[1]  curr.next=[3]  1 > 3? No  → move
  curr=[3]  curr.next=[2]  3 > 2? YES → return False ✗

  [1]──→[3]──→[2]──→[4]──→[5]
          ↑
       3 > 2 → not sorted!
"""

print("\n--- 8. Check Sorted ---")

def is_sorted(head):
    if not head or not head.next:
        return True
    curr = head
    while curr.next:
        if curr.val > curr.next.val:
            return False
        curr = curr.next
    return True

print("Sorted [1,2,3,4,5]:", is_sorted(build_ll([1, 2, 3, 4, 5])))   # True
print("Sorted [1,3,2,4,5]:", is_sorted(build_ll([1, 3, 2, 4, 5])))   # False


# ============================================================
# 9. COUNT OCCURRENCES
# ============================================================

"""
count_occurrences(head, target) — target kitni baar aaya

Working on: head → [1 | •]──→ [2 | •]──→ [3 | •]──→ [2 | •]──→ [4 | •]──→ [2 | •]──→ [5 | None]
target = 2

  curr=[1]  1==2? No
  curr=[2]  2==2? YES → count=1
  curr=[3]  3==2? No
  curr=[2]  2==2? YES → count=2
  curr=[4]  4==2? No
  curr=[2]  2==2? YES → count=3
  curr=[5]  5==2? No
  curr=None → return 3

  [1]──→[2]──→[3]──→[2]──→[4]──→[2]──→[5]
         ↑           ↑           ↑
       count=1     count=2     count=3

Return: 3
"""

print("\n--- 9. Count Occurrences ---")

def count_occurrences(head, target):
    count = 0
    curr = head
    while curr:
        if curr.val == target:
            count += 1
        curr = curr.next
    return count

head3 = build_ll([1, 2, 3, 2, 4, 2, 5])
print("Count of 2:", count_occurrences(head3, 2))   # 3
print("Count of 9:", count_occurrences(head3, 9))   # 0


# ============================================================
# KEY TAKEAWAYS
# ============================================================

"""
Traversal se jo operations ho sakte hain (sab O(n)):

  Operation         │ Pattern
  ──────────────────┼─────────────────────────────────────────
  Print             │ visit every node, append val
  Search            │ compare val, return index or -1
  Count             │ increment counter per node
  Sum               │ accumulate total
  Min / Max         │ track running min/max
  Nth from start    │ move n steps from head
  Nth from end      │ two pointer with n-gap
  Check sorted      │ compare curr.val vs curr.next.val
  Count occurrences │ increment counter on match

Two-pointer pattern (Nth from end):
  1. fast ko n steps aage bhejo
  2. slow aur fast saath chalao
  3. fast=None → slow is the answer
"""


# ============================================================
# PRACTICE QUESTIONS
# ============================================================

"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1. Find the sum of all nodes
    Input:  1 → 2 → 3 → 4 → 5 → None
    Output: 15

Q2. Find the average of all node values
    Input:  10 → 20 → 30 → None
    Output: 20.0

Q3. Find the 3rd node from the end using two pointers
    Input:  10 → 20 → 30 → 40 → 50 → None
    Output: 30

    Draw the two-pointer movement step by step.

Q4. Check if the list is sorted in descending order
    Input:  50 → 40 → 30 → 20 → 10 → None
    Output: True

    Input:  50 → 40 → 35 → 20 → 25 → None
    Output: False

Q5. Count how many nodes have an even value
    Input:  1 → 2 → 3 → 4 → 5 → 6 → None
    Output: 3

Q6. Find the first node greater than a given value
    Input:  5 → 10 → 15 → 20 → None,  threshold=12
    Output: 15 (first node > 12)

Q7. Count occurrences of the maximum value
    Input:  1 → 3 → 2 → 3 → 3 → None
    Output: 3  (max=3, appears 3 times)

    Hint: Pehle max dhundo, phir count_occurrences call karo.

Q8. Check if all nodes have the same value
    Input:  5 → 5 → 5 → 5 → None
    Output: True

    Input:  5 → 5 → 4 → 5 → None
    Output: False

Q9. Find the middle node using fast/slow pointer
    Input:  1 → 2 → 3 → 4 → 5 → None
    Output: 3

    Input:  1 → 2 → 3 → 4 → None
    Output: 3  (second middle)

    Hint: fast 2 steps, slow 1 step.
          Jab fast=None ya fast.next=None, slow=middle.

Q10. Return the node just before the tail
     Input:  10 → 20 → 30 → 40 → None
     Output: 30  (second to last)

     Hint: while curr.next.next: move.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


# ============================================================
# DOUBLY LINKED LIST — TRAVERSAL EXAMPLES
# ============================================================

"""
DLL mein saare wahi operations ho sakte hain jo SLL mein hote hain,
plus kuch extra:
  - Reverse traversal O(1) space mein
  - Kisi bhi node se both directions mein move kar sakte hain
"""

class DLLNode:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None

def build_dll(arr):
    if not arr:
        return None, None
    head = DLLNode(arr[0])
    curr = head
    for val in arr[1:]:
        new_node = DLLNode(val)
        new_node.prev = curr
        curr.next = new_node
        curr = new_node
    return head, curr   # head, tail

dll_head, dll_tail = build_dll([10, 20, 30, 40, 50])


# ---- DLL Print Forward ----

"""
DLL forward print — SLL jaisi hi, curr.next follow karo.

  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
       ↑ start                                   ↑ end (None)

Output: 10 → 20 → 30 → 40 → 50 → None
"""

print("\n--- DLL Print Forward ---")

def print_dll_forward(head):
    curr = head
    while curr:
        print(curr.val, end=" → ")
        curr = curr.next
    print("None")

print_dll_forward(dll_head)


# ---- DLL Print Backward ----

"""
DLL backward print — tail se shuru, curr.prev follow karo.

  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
                                              ↑ start (tail)

  curr=[50] → print 50, curr=curr.prev
  curr=[40] → print 40, curr=curr.prev
  ...
  curr=[10] → print 10, curr=curr.prev
  curr=None → stop

Output: 50 → 40 → 30 → 20 → 10 → None
"""

print("\n--- DLL Print Backward ---")

def print_dll_backward(tail):
    curr = tail
    while curr:
        print(curr.val, end=" → ")
        curr = curr.prev
    print("None")

print_dll_backward(dll_tail)


# ---- DLL Search ----

"""
DLL search — SLL se same, forward traverse karo.
Extra benefit: agar node milta hai, ussi se prev/next dono access ho sakte hain.

Working on: [None|10|•]⇄[•|20|•]⇄[•|30|•]
target = 20

  curr=[10]  10==20? No  → move
  curr=[20]  20==20? YES → return curr (pura node return karo, sirf val nahi)

  Isse hum curr.prev = [10], curr.next = [30] bhi access kar sakte hain.
"""

print("\n--- DLL Search ---")

def search_dll(head, target):
    """Node return karo (not just index) — DLL ka fayda"""
    curr = head
    while curr:
        if curr.val == target:
            return curr   # pura node return karo
        curr = curr.next
    return None

node = search_dll(dll_head, 30)
if node:
    prev_val = node.prev.val if node.prev else "None"
    next_val = node.next.val if node.next else "None"
    print(f"Found: {node.val}  |  prev={prev_val}  next={next_val}")
# Found: 30  |  prev=20  next=40


# ============================================================
# CIRCULAR LINKED LIST — TRAVERSAL EXAMPLES
# ============================================================

"""
Circular LL — tail ka next head ko point karta hai.
Koi bhi node None nahi hota.

Structure:
  head
    ↓
  [10|•]──→[20|•]──→[30|•]──→[40|•]──→[50|•]
    ↑                                     │
    └─────────────────────────────────────┘

⚠️ Termination: curr == head  (while curr nahi, None kabhi nahi aayega)
"""

class CNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def build_circular(arr):
    if not arr:
        return None
    head = CNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = CNode(val)
        curr = curr.next
    curr.next = head   # circle close
    return head

c_head = build_circular([10, 20, 30, 40, 50])


# ---- Circular LL Print ----

"""
Print all nodes in circular LL.

  curr=head=[10] → print 10, move
  curr=[20]       → print 20, move
  curr=[30]       → print 30, move
  curr=[40]       → print 40, move
  curr=[50]       → print 50, move
  curr.next=head  → curr == head? YES → break

Output: 10 → 20 → 30 → 40 → 50 → (head)
"""

print("\n--- Circular LL Print ---")

def print_circular(head):
    if not head:
        return
    curr = head
    while True:
        print(curr.val, end=" → ")
        curr = curr.next
        if curr == head:
            break
    print("(head)")

print_circular(c_head)


# ---- Circular LL Count ----

"""
count_circular(head) — kitne nodes hain.

  count=0  curr=[10] → count=1, move
  ...
  count=4  curr=[50] → count=5, curr.next=head → break

  Return: 5
"""

print("\n--- Circular LL Count ---")

def count_circular(head):
    if not head:
        return 0
    count = 0
    curr = head
    while True:
        count += 1
        curr = curr.next
        if curr == head:
            break
    return count

print("Count:", count_circular(c_head))   # 5


# ---- Circular LL Sum ----

"""
sum_circular(head) — saare values ka total.

  total=0   curr=[10] → total=10,  move
  total=10  curr=[20] → total=30,  move
  total=30  curr=[30] → total=60,  move
  total=60  curr=[40] → total=100, move
  total=100 curr=[50] → total=150, curr.next=head → break

  Return: 150
"""

print("\n--- Circular LL Sum ---")

def sum_circular(head):
    if not head:
        return 0
    total = 0
    curr = head
    while True:
        total += curr.val
        curr = curr.next
        if curr == head:
            break
    return total

print("Sum:", sum_circular(c_head))   # 150


# ---- Circular LL Search ----

"""
search_circular(head, target) — target dhundo, index return karo.

Working on: head → 10 → 20 → 30 → 40 → 50 → (back to 10)
target = 30

  index=0  curr=[10]  10==30? No  → move
  index=1  curr=[20]  20==30? No  → move
  index=2  curr=[30]  30==30? YES → return 2

  Return: 2
"""

print("\n--- Circular LL Search ---")

def search_circular(head, target):
    if not head:
        return -1
    curr = head
    index = 0
    while True:
        if curr.val == target:
            return index
        curr = curr.next
        index += 1
        if curr == head:
            break
    return -1

print("Search 30:", search_circular(c_head, 30))   # 2
print("Search 99:", search_circular(c_head, 99))   # -1


# ---- Circular LL Find Tail ----

"""
find_tail_circular(head) — woh node jiska next = head.

  curr=[10]  curr.next=[20]  curr.next==head? No  → move
  curr=[20]  curr.next=[30]  curr.next==head? No  → move
  curr=[30]  curr.next=[40]  curr.next==head? No  → move
  curr=[40]  curr.next=[50]  curr.next==head? No  → move
  curr=[50]  curr.next=head  curr.next==head? YES → return curr

  Return: node with val=50
"""

print("\n--- Circular LL Find Tail ---")

def find_tail_circular(head):
    if not head:
        return None
    curr = head
    while curr.next != head:
        curr = curr.next
    return curr

tail = find_tail_circular(c_head)
print("Tail:", tail.val)   # 50


# ============================================================
# KEY TAKEAWAYS — DLL & CIRCULAR
# ============================================================

"""
DLL Traversal:
  Forward:   curr = head,  while curr,       curr = curr.next
  Backward:  curr = tail,  while curr,       curr = curr.prev
  Terminate: curr == None  (same as SLL)

Circular LL Traversal:
  Forward:   curr = head,  while True + break when curr == head
  Terminate: curr == head  (None kabhi nahi aata)

  ⚠️ NEVER use "while curr" for circular LL → infinite loop!

DLL vs SLL vs Circular — comparison:

  Type        │ prev ptr │ circular │ reverse traversal │ terminate on
  ────────────┼──────────┼──────────┼───────────────────┼─────────────
  SLL         │  No      │  No      │  O(n) extra space │  curr==None
  DLL         │  Yes     │  No      │  O(1) via prev    │  curr==None
  Circular SLL│  No      │  Yes     │  O(n) extra space │  curr==head
  Doubly Circ │  Yes     │  Yes     │  O(1) via prev    │  curr==head
"""


# ============================================================
# PRACTICE QUESTIONS — DLL & CIRCULAR
# ============================================================

"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DLL:

Q1. DLL ko forward aur backward dono print karo ek function mein.
    Input:  1 ⇄ 2 ⇄ 3 ⇄ 4 ⇄ 5
    Output:
      Forward:  1 → 2 → 3 → 4 → 5 → None
      Backward: 5 → 4 → 3 → 2 → 1 → None

Q2. DLL mein kisi node ko dhundo aur uske prev aur next dono print karo.
    Input:  10 ⇄ 20 ⇄ 30 ⇄ 40,  target=20
    Output: prev=10, val=20, next=30

Q3. DLL mein middle node dhundo using slow/fast pointers.
    Input:  1 ⇄ 2 ⇄ 3 ⇄ 4 ⇄ 5
    Output: 3

Q4. DLL ka sum backward traversal se nikalo (tail se start karo).
    Input:  10 ⇄ 20 ⇄ 30
    Output: 60

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Circular LL:

Q5. Circular LL mein max value dhundo.
    Input:  head → 30 → 10 → 50 → 20 → (back to 30)
    Output: 50

Q6. Circular LL mein koi value exist karti hai ya nahi — True/False return karo.
    Input:  head → 5 → 10 → 15 → (back to 5),  target=10
    Output: True

Q7. Circular LL mein koi node tail hai ya nahi check karo.
    Condition: tail.next == head
    Input:  head → 1 → 2 → 3 → (back to head), node=3
    Output: True (3 is tail)

Q8. Circular LL ko convert karo normal SLL mein.
    (tail.next = None set karo)
    Input:  head → 1 → 2 → 3 → (back to head)
    Output: head → 1 → 2 → 3 → None

Q9. Circular LL ke har node ka index print karo.
    Input:  head → 10 → 20 → 30 → (back to head)
    Output:
      index 0: 10
      index 1: 20
      index 2: 30

Q10. Circular LL mein n-th node find karo (0-indexed).
     Input:  head → 10 → 20 → 30 → 40 → (back to head), n=2
     Output: 30
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
