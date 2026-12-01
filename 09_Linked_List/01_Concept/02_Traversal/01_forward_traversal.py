"""
Forward Traversal — Head se Tail tak
Standard linked list traversal

Time: O(n)
Space: O(1)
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


# ============================================================
# BASIC FORWARD TRAVERSAL
# ============================================================

"""
Forward traversal = head se shuru karke, None tak jaana.

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

Code:
    curr = head
    while curr:
        print(curr.val)
        curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Start — curr = head

  head
    ↓
  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]
    ↑
   curr   print 10, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]
                ↑
               curr   print 20, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]
                              ↑
                             curr   print 30, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]
                                          ↑
                                         curr   print 40, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]
                                                       ↑
                                                      curr   print 50, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
End — curr = None → while loop stops

Output: 10 → 20 → 30 → 40 → 50 → None
"""

print("--- Basic Forward Traversal ---")

head = build_ll([10, 20, 30, 40, 50])

curr = head
while curr:
    print(curr.val, end=" → ")
    curr = curr.next
print("None")


# ============================================================
# TRAVERSAL WITH INDEX
# ============================================================

"""
Index ke saath traversal — har node ki position track karo.

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

  index=0  curr=[10]  → print "index 0: 10"
  index=1  curr=[20]  → print "index 1: 20"
  index=2  curr=[30]  → print "index 2: 30"
  index=3  curr=[40]  → print "index 3: 40"
  index=4  curr=[50]  → print "index 4: 50"
  curr=None → stop

  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]
     0            1            2            3            4
   index        index        index        index        index

NOTE: Linked list mein index directly access nahi hota —
      har baar head se count karna padta hai. (Array ki tarah O(1) nahi)
"""

print("\n--- Traversal with Index ---")

curr = head
index = 0
while curr:
    print(f"  index {index}: {curr.val}")
    curr = curr.next
    index += 1


# ============================================================
# FOR LOOP STYLE (using generator)
# ============================================================

"""
Generator style — linked list ko iterable jaisa use karo.

traverse(head) ek generator function hai:
  - yield curr.val   → caller ko value deta hai, execution rok leta hai
  - curr = curr.next → agla call aane par yahan se continue karta hai

Working on: head → [10 | •]──→ [20 | •]──→ [30 | None]

  Call 1:  curr=[10], yield 10  → caller ko 10 milta hai
  Call 2:  curr=[20], yield 20  → caller ko 20 milta hai
  Call 3:  curr=[30], yield 30  → caller ko 30 milta hai
  Call 4:  curr=None → generator khatam

Usage:
  for val in traverse(head):
      ...
  → Same as: 10, 20, 30 in order
"""

print("\n--- Generator Style ---")

def traverse(head):
    """Linked list ko iterable banao"""
    curr = head
    while curr:
        yield curr.val
        curr = curr.next

for val in traverse(head):
    print(val, end=" ")
print()


# ============================================================
# FIND TAIL
# ============================================================

"""
find_tail(head) — aakhri node dhundo

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

Traversal condition: curr.next != None (not curr != None)
  → curr.next == None par ruk jaao — yahi tail hai

  curr=[10]  curr.next=[20]  → move
  curr=[20]  curr.next=[30]  → move
  curr=[30]  curr.next=[40]  → move
  curr=[40]  curr.next=[50]  → move
  curr=[50]  curr.next=None  → STOP → return curr

  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]
                                                       ↑
                                                  curr.next is None → tail

Return: ListNode(50)
"""

print("\n--- Find Tail ---")

def find_tail(head):
    if not head:
        return None
    curr = head
    while curr.next:
        curr = curr.next
    return curr

tail = find_tail(head)
print("Tail:", tail.val)   # 50


# ============================================================
# COUNT NODES
# ============================================================

"""
count_nodes(head) — kitne nodes hain

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

  count=0  curr=[10] → count=1, move
  count=1  curr=[20] → count=2, move
  count=2  curr=[30] → count=3, move
  count=3  curr=[40] → count=4, move
  count=4  curr=[50] → count=5, move
  curr=None → stop

  [10]──→[20]──→[30]──→[40]──→[50]──→None
   +1     +1     +1     +1     +1
                                      count = 5

Return: 5
"""

print("\n--- Count Nodes ---")

def count_nodes(head):
    count = 0
    curr = head
    while curr:
        count += 1
        curr = curr.next
    return count

print("Count:", count_nodes(head))   # 5


# ============================================================
# SUM OF ALL NODES
# ============================================================

"""
sum_nodes(head) — saare node values ka total

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

  total=0   curr=[10] → total=10,  move
  total=10  curr=[20] → total=30,  move
  total=30  curr=[30] → total=60,  move
  total=60  curr=[40] → total=100, move
  total=100 curr=[50] → total=150, move
  curr=None → stop

  [10]──→[20]──→[30]──→[40]──→[50]
  10 + 20 + 30 + 40 + 50 = 150

Return: 150
"""

print("\n--- Sum ---")

def sum_nodes(head):
    total = 0
    curr = head
    while curr:
        total += curr.val
        curr = curr.next
    return total

print("Sum:", sum_nodes(head))   # 150


# ============================================================
# MIN AND MAX
# ============================================================

"""
min_max(head) — sabse chhota aur sabse bada value dhundo

Working on: head → [30 | •]──→ [10 | •]──→ [50 | •]──→ [20 | •]──→ [40 | None]

  Start: min_val = max_val = head.val = 30

  curr=[10]  10 < 30? YES → min_val=10  |  10 > 30? No
  curr=[50]  50 < 10? No               |  50 > 30? YES → max_val=50
  curr=[20]  20 < 10? No               |  20 > 50? No
  curr=[40]  40 < 10? No               |  40 > 50? No
  curr=None → stop

  [30]──→[10]──→[50]──→[20]──→[40]
          ↑       ↑
        min=10  max=50

Return: min=10, max=50
"""

print("\n--- Min / Max ---")

def min_max(head):
    if not head:
        return None, None
    min_val = max_val = head.val
    curr = head.next
    while curr:
        if curr.val < min_val:
            min_val = curr.val
        if curr.val > max_val:
            max_val = curr.val
        curr = curr.next
    return min_val, max_val

head2 = build_ll([30, 10, 50, 20, 40])
mn, mx = min_max(head2)
print("Min:", mn, "Max:", mx)   # Min: 10 Max: 50


# ============================================================
# KEY TAKEAWAYS
# ============================================================

"""
Forward Traversal pattern:
  curr = head
  while curr:
      # kaam karo curr.val se
      curr = curr.next

  - Hamesha head se shuru karo
  - curr = curr.next se ek step aage badhte hain
  - curr == None → list khatam

Variation:
  - Tail dhundna: while curr.next  (curr.next pe rok)
  - Index track: ek alag counter maintain karo

Traversal se jo operations ho sakte hain:
  count, sum, min, max, search, print — sab O(n)
"""


# ============================================================
# PRACTICE QUESTIONS
# ============================================================

"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1. Print all values with their index
    Input:  10 → 20 → 30 → None
    Output:
      index 0: 10
      index 1: 20
      index 2: 30

Q2. Find the sum of all nodes
    Input:  1 → 2 → 3 → 4 → 5 → None
    Output: 15

Q3. Find min and max in one traversal
    Input:  40 → 10 → 30 → 20 → 50 → None
    Output: Min=10, Max=50

Q4. Count how many nodes are greater than a given value
    Input:  10 → 20 → 30 → 40 → None,  threshold=25
    Output: 2  (30 and 40)

Q5. Find the tail node value
    Input:  5 → 10 → 15 → 20 → None
    Output: 20

Q6. Find the average of all node values
    Input:  10 → 20 → 30 → None
    Output: 20.0

Q7. Check if a value exists — return True/False
    Input:  1 → 2 → 3 → 4 → None,  val=3
    Output: True

Q8. Get value at a specific index (0-based)
    Input:  10 → 20 → 30 → 40 → None,  index=2
    Output: 30

Q9. Count nodes with even values
    Input:  1 → 2 → 3 → 4 → 5 → 6 → None
    Output: 3  (2, 4, 6)

Q10. Print every alternate node (index 0, 2, 4 ...)
     Input:  10 → 20 → 30 → 40 → 50 → None
     Output: 10 30 50

     Hint: index % 2 == 0 wale nodes print karo.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


# ============================================================
# DOUBLY LINKED LIST — FORWARD TRAVERSAL
# ============================================================

"""
DLL Forward Traversal — head se tail tak, next pointer follow karo.

DLL mein har node ke paas do pointers hote hain:
  - prev → pichla node
  - next → agla node

DLL Structure:

  head                                       tail
    ↓                                          ↓
  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]

Forward traversal SLL jaisi hi hai — curr.next follow karo.
Fark sirf ye hai ki node ke paas prev bhi hota hai.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Start — curr = head

  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
       ↑
      curr   print 10, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
                    ↑
                   curr   print 20, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
                              ↑
                             curr   print 30, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
                                        ↑
                                       curr   print 40, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
                                                   ↑
                                                  curr   print 50, curr = curr.next

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
End — curr = None → while loop stops

Output: 10 → 20 → 30 → 40 → 50 → None
"""

print("\n--- DLL Forward Traversal ---")

class DLLNode:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None

def build_dll(arr):
    """Build doubly linked list, return (head, tail)"""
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

curr = dll_head
while curr:
    print(curr.val, end=" → ")
    curr = curr.next
print("None")
# Output: 10 → 20 → 30 → 40 → 50 → None


# ============================================================
# DLL — TRAVERSAL WITH prev POINTER VERIFICATION
# ============================================================

"""
DLL ka extra benefit — har node se pichla node bhi access kar sakte hain.

Working on:
  [None|10|•]⇄[•|20|•]⇄[•|30|•]

  curr=[10]:  curr.prev = None   (head ke paas prev nahi)
              curr.next = [20]
  curr=[20]:  curr.prev = [10]   ✓
              curr.next = [30]
  curr=[30]:  curr.prev = [20]   ✓
              curr.next = None   (tail ke paas next nahi)

Yahan hum forward traverse karte hue curr.prev bhi print karte hain:
"""

print("\n--- DLL Traversal with prev/next info ---")

curr = dll_head
while curr:
    prev_val = curr.prev.val if curr.prev else "None"
    next_val = curr.next.val if curr.next else "None"
    print(f"  val={curr.val}  prev={prev_val}  next={next_val}")
    curr = curr.next


# ============================================================
# CIRCULAR LINKED LIST — FORWARD TRAVERSAL
# ============================================================

"""
Circular LL Forward Traversal — tail ka next head ko point karta hai.

Structure:

  head
    ↓
  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | •]──┐
    ↑                                                           │
    └───────────────────────────────────────────────────────────┘

  Tail (50) ka next pointer head (10) ko point karta hai — circle ban jaata hai.

⚠️ WARNING: "while curr" mat likhna — infinite loop hoga!
   Termination condition: curr == head (ek full round ke baad)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Traversal (do-while style):

  curr = head → print 10, curr = curr.next
  curr = [20] → print 20, curr = curr.next
  curr = [30] → print 30, curr = curr.next
  curr = [40] → print 40, curr = curr.next
  curr = [50] → print 50, curr = curr.next
  curr = head  → curr == head? YES → STOP

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Code pattern:

  if not head:
      return
  curr = head
  while True:
      print(curr.val)
      curr = curr.next
      if curr == head:    ← ek full round complete
          break

Output: 10 → 20 → 30 → 40 → 50 → (back to 10)
"""

print("\n--- Circular LL Forward Traversal ---")

class CNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def build_circular_ll(arr):
    """Build circular linked list, return head"""
    if not arr:
        return None
    head = CNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = CNode(val)
        curr = curr.next
    curr.next = head    # tail → head (circle close karo)
    return head

c_head = build_circular_ll([10, 20, 30, 40, 50])

if c_head:
    curr = c_head
    while True:
        print(curr.val, end=" → ")
        curr = curr.next
        if curr == c_head:   # ek full round complete ho gaya
            break
    print("(back to head)")
# Output: 10 → 20 → 30 → 40 → 50 → (back to head)


# ============================================================
# CIRCULAR LL — COUNT NODES
# ============================================================

"""
Circular LL mein count karna — SLL se thoda alag, termination different hai.

Working on: head → 10 → 20 → 30 → (back to 10)

  count=0  curr=[10]
  count=1  curr=[20]
  count=2  curr=[30]
  count=3  curr.next == head → STOP

  Return: 3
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


# ============================================================
# CIRCULAR LL — FIND TAIL
# ============================================================

"""
Circular LL mein tail dhundna — woh node jiska next = head.

Working on: head → 10 → 20 → 30 → (back to 10)

  curr=[10]  curr.next=[20]  curr.next == head? No  → move
  curr=[20]  curr.next=[30]  curr.next == head? No  → move
  curr=[30]  curr.next=[10]  curr.next == head? YES → return curr

  [10]──→[20]──→[30]──┐
   ↑                   │
   └───────────────────┘
                  ↑
                tail = [30]  (next points back to head)
"""

print("\n--- Circular LL Find Tail ---")

def find_tail_circular(head):
    if not head:
        return None
    curr = head
    while curr.next != head:
        curr = curr.next
    return curr

tail_node = find_tail_circular(c_head)
print("Tail:", tail_node.val)   # 50
