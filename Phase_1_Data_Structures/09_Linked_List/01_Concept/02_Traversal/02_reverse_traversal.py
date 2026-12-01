"""
Reverse Traversal — Tail se Head tak
3 approaches: DLL, Recursive, Collect+Reverse

Time: O(n) all approaches
Space: O(1) DLL, O(n) recursive/collect
"""

# ============================================================
# SETUP
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class DLLNode:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None

def build_sll(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head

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


# ============================================================
# APPROACH 1: DLL — prev pointer use karo
# ============================================================

"""
DLL mein har node ke paas prev pointer hota hai.
Tail se shuru karke prev ko follow karo.

DLL structure:

  head                                       tail
    ↓                                          ↓
  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]

Reverse traversal — tail se head tak:

  curr = tail → [50]
  curr = curr.prev → [40]
  curr = curr.prev → [30]
  curr = curr.prev → [20]
  curr = curr.prev → [10]
  curr = curr.prev → None → stop

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
                                               ↑
                                              curr   print 50, curr = curr.prev

  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
                                    ↑
                                   curr   print 40, curr = curr.prev

  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
                              ↑
                             curr   print 30, curr = curr.prev

  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
                ↑
               curr   print 20, curr = curr.prev

  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|None]
    ↑
   curr   print 10, curr = curr.prev

  curr = None → stop

Output: 50 → 40 → 30 → 20 → 10 → None

Why O(1) space? — Extra memory nahi, sirf curr pointer.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

print("--- Approach 1: DLL Reverse Traversal ---")

head, tail = build_dll([10, 20, 30, 40, 50])

curr = tail
while curr:
    print(curr.val, end=" → ")
    curr = curr.prev
print("None")
# Output: 50 → 40 → 30 → 20 → 10 → None


# ============================================================
# APPROACH 2: Recursive (SLL)
# ============================================================

"""
Recursive approach — call stack hi reverse order maintain karta hai.

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

Key idea:
  - Pehle recursively aakhri node tak jao (base case: None)
  - Wapas aate waqt print karo
  - Call stack naturally reverse order deta hai

Call stack visualization:

  reverse_print(10)
    reverse_print(20)
      reverse_print(30)
        reverse_print(40)
          reverse_print(50)
            reverse_print(None) ← base case, return
          print 50  ← stack unwinds from here
        print 40
      print 30
    print 20
  print 10

  Stack frames (LIFO — last in first out):
  ┌─────────────────────┐
  │ reverse_print(None) │ ← base case, returns immediately
  ├─────────────────────┤
  │ reverse_print(50)   │ ← print 50
  ├─────────────────────┤
  │ reverse_print(40)   │ ← print 40
  ├─────────────────────┤
  │ reverse_print(30)   │ ← print 30
  ├─────────────────────┤
  │ reverse_print(20)   │ ← print 20
  ├─────────────────────┤
  │ reverse_print(10)   │ ← print 10
  └─────────────────────┘

Output: 50 → 40 → 30 → 20 → 10 → None

Why O(n) space? — n function calls = n stack frames.
"""

print("\n--- Approach 2: Recursive (SLL) ---")

def reverse_print_recursive(node):
    """
    Pehle recursively aage jao (base case: None)
    Wapas aate waqt print karo
    Call stack hi reverse order maintain karta hai
    """
    if not node:
        return
    reverse_print_recursive(node.next)
    print(node.val, end=" → ")

head = build_sll([10, 20, 30, 40, 50])
reverse_print_recursive(head)
print("None")
# Output: 50 → 40 → 30 → 20 → 10 → None


# ============================================================
# APPROACH 3: Collect then Reverse (SLL)
# ============================================================

"""
Collect + Reverse — saare values ek list mein store karo, phir ulta print karo.

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

Step 1 — Forward traversal se collect karo:
  curr=[10] → vals=[10]
  curr=[20] → vals=[10, 20]
  curr=[30] → vals=[10, 20, 30]
  curr=[40] → vals=[10, 20, 30, 40]
  curr=[50] → vals=[10, 20, 30, 40, 50]
  curr=None → stop

  vals = [10, 20, 30, 40, 50]
           0   1   2   3   4

Step 2 — reversed(vals) se print karo:
  50 → 40 → 30 → 20 → 10 → None

  vals reversed:
  [50, 40, 30, 20, 10]
    4   3   2   1   0   ← original indices

Output: 50 → 40 → 30 → 20 → 10 → None

Why O(n) space? — vals list mein n elements store hote hain.
"""

print("\n--- Approach 3: Collect + Reverse (SLL) ---")

def reverse_print_collect(head):
    """
    Saare values collect karo, phir reverse mein print karo
    Simple but O(n) extra space
    """
    vals = []
    curr = head
    while curr:
        vals.append(curr.val)
        curr = curr.next
    for val in reversed(vals):
        print(val, end=" → ")
    print("None")

head = build_sll([10, 20, 30, 40, 50])
reverse_print_collect(head)
# Output: 50 → 40 → 30 → 20 → 10 → None


# ============================================================
# COMPARISON
# ============================================================

"""
  Approach     │ Time │ Space │ Notes
  ─────────────┼──────┼───────┼──────────────────────────────
  DLL          │ O(n) │ O(1)  │ Best — tail pointer se start
  Recursive    │ O(n) │ O(n)  │ Call stack = n frames
  Collect+Rev  │ O(n) │ O(n)  │ Simple, extra list needed

  When to use which:
  - DLL        → frequent reverse traversal chahiye toh
  - Recursive  → code clean rakhna ho, small lists ke liye
  - Collect    → simplest to read/write, one-off use

  SLL mein backward directly possible NAHI hai —
  ya toh extra space lagega, ya structure change karna padega.
"""

print("\n--- Comparison ---")
print("DLL:         O(n) time, O(1) space — best for frequent reverse")
print("Recursive:   O(n) time, O(n) space — elegant but stack overhead")
print("Collect+Rev: O(n) time, O(n) space — simplest to write")


# ============================================================
# KEY TAKEAWAYS
# ============================================================

"""
SLL mein reverse traversal directly possible nahi:
  - No prev pointer → sirf forward ja sakte hain

3 workarounds:
  1. DLL use karo           → O(1) space, tail pointer chahiye
  2. Recursion use karo     → O(n) call stack
  3. Values collect karo    → O(n) extra list

Reverse traversal pattern (DLL):
  curr = tail
  while curr:
      # kaam karo curr.val se
      curr = curr.prev
"""


# ============================================================
# PRACTICE QUESTIONS
# ============================================================

"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1. Print SLL in reverse using a stack (list as stack)
    Input:  1 → 2 → 3 → 4 → 5 → None
    Output: 5 4 3 2 1

    Hint: vals.append() se push, vals.pop() se pop.

Q2. Print DLL in reverse (tail se head tak)
    Input:  None ← 10 ⇄ 20 ⇄ 30 ⇄ 40 → None
    Output: 40 → 30 → 20 → 10 → None

Q3. Recursive reverse print — draw the call stack for:
    Input:  A → B → C → None
    Expected call stack order (bottom to top):
      reverse(A) → reverse(B) → reverse(C) → reverse(None)
    Print order: C, B, A

Q4. Check if SLL is a palindrome using collect+reverse approach
    Input:  1 → 2 → 3 → 2 → 1 → None
    Output: True

    Input:  1 → 2 → 3 → None
    Output: False

    Hint: Collect karo → compare original list with reversed.

Q5. Print second half of the list in reverse
    Input:  1 → 2 → 3 → 4 → 5 → None
    Output: 5 4 3  (second half reversed)

Q6. Compare DLL and SLL reverse traversal space usage
    List of 1000 nodes:
    DLL reverse:         __ extra space
    Recursive SLL:       __ extra space
    Collect+Reverse SLL: __ extra space
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


# ============================================================
# DOUBLY CIRCULAR LINKED LIST — REVERSE TRAVERSAL
# ============================================================

"""
Doubly Circular LL — dono directions mein traverse kar sakte hain,
aur tail ka next head ko, head ka prev tail ko point karta hai.

Structure:

  head                                       tail
    ↓                                          ↓
  [•|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|•]⇄[•|50|•]
   ↑  ↑                                      ↑  ↑
   │  └──────────────── next ────────────────┘  │
   └─────────────────── prev ───────────────────┘
   (tail.next = head,  head.prev = tail)

Reverse traversal — tail se shuru karo, prev follow karo.
Termination: curr == tail (ek full round)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
curr = tail → print 50, curr = curr.prev
curr = [40] → print 40, curr = curr.prev
curr = [30] → print 30, curr = curr.prev
curr = [20] → print 20, curr = curr.prev
curr = [10] → print 10, curr = curr.prev
curr.prev = tail → curr == tail? YES → STOP

Output: 50 → 40 → 30 → 20 → 10 → (back to tail)
"""

print("\n--- Doubly Circular LL Reverse Traversal ---")

class DCNode:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None

def build_doubly_circular(arr):
    """Build doubly circular linked list, return (head, tail)"""
    if not arr:
        return None, None
    head = DCNode(arr[0])
    curr = head
    for val in arr[1:]:
        new_node = DCNode(val)
        new_node.prev = curr
        curr.next = new_node
        curr = new_node
    # Circle close karo
    tail = curr
    tail.next = head    # tail → head
    head.prev = tail    # head ← tail
    return head, tail

dc_head, dc_tail = build_doubly_circular([10, 20, 30, 40, 50])

# Reverse traversal: tail se shuru, prev follow karo
curr = dc_tail
while True:
    print(curr.val, end=" → ")
    curr = curr.prev
    if curr == dc_tail:   # ek full round complete
        break
print("(back to tail)")
# Output: 50 → 40 → 30 → 20 → 10 → (back to tail)


# ============================================================
# CIRCULAR SLL — REVERSE TRAVERSAL (collect + reverse)
# ============================================================

"""
Circular SLL mein reverse traversal — prev pointer nahi hota.
Workaround: values collect karo, phir ulta print karo.

Working on: head → 10 → 20 → 30 → (back to 10)

Step 1 — Collect:
  curr=[10] → vals=[10], curr.next=[20], curr.next != head → move
  curr=[20] → vals=[10,20], curr.next=[30], curr.next != head → move
  curr=[30] → vals=[10,20,30], curr.next=head → STOP

Step 2 — Reverse print:
  vals[::-1] = [30, 20, 10]
  Output: 30 → 20 → 10 → (back to tail)
"""

print("\n--- Circular SLL Reverse Traversal (collect) ---")

class CNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def build_circular_ll(arr):
    if not arr:
        return None
    head = CNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = CNode(val)
        curr = curr.next
    curr.next = head   # circle close
    return head

def reverse_circular(head):
    """Circular SLL ko reverse mein print karo"""
    if not head:
        return
    vals = []
    curr = head
    while True:
        vals.append(curr.val)
        curr = curr.next
        if curr == head:
            break
    for val in reversed(vals):
        print(val, end=" → ")
    print("(back to tail)")

c_head = build_circular_ll([10, 20, 30, 40, 50])
reverse_circular(c_head)
# Output: 50 → 40 → 30 → 20 → 10 → (back to tail)


# ============================================================
# COMPARISON — ALL REVERSE TRAVERSAL TYPES
# ============================================================

"""
  Type                    │ Time │ Space │ Notes
  ────────────────────────┼──────┼───────┼──────────────────────────────
  SLL — recursive         │ O(n) │ O(n)  │ Call stack n frames
  SLL — collect+reverse   │ O(n) │ O(n)  │ Extra list
  DLL — prev pointer      │ O(n) │ O(1)  │ Best for DLL
  Circular SLL — collect  │ O(n) │ O(n)  │ Ek hi option (no prev)
  Doubly Circular — prev  │ O(n) │ O(1)  │ Best, tail se start karo

  Termination conditions:
  - SLL / DLL        : curr == None
  - Circular SLL     : curr == head  (ek full round)
  - Doubly Circular  : curr == tail  (reverse mein ek full round)

  ⚠️ Circular list mein kabhi bhi "while curr" mat use karo
     — None kabhi nahi aayega, infinite loop hoga!
"""

print("\n--- Comparison ---")
print("SLL recursive:        O(n) time, O(n) space (call stack)")
print("SLL collect+reverse:  O(n) time, O(n) space (list)")
print("DLL prev pointer:     O(n) time, O(1) space — best")
print("Circular SLL:         O(n) time, O(n) space (collect needed)")
print("Doubly Circular:      O(n) time, O(1) space — best")
