"""
Linked List — What is it?
Node class, SLL structure, basic concepts

Time: O(n) traversal, O(1) head insert
Space: O(n)
"""

# ============================================================
# PART 1 — NODE CLASS
# ============================================================

"""
Linked List ka building block = Node

Node mein hota hai:
  - val  : actual data (jo store karna hai)
  - next : pointer/reference to next node (None if last)

Visual structure of ONE node:

  ┌──────────┬──────────┐
  │  val: 10 │  next: • │
  └──────────┴──────────┘
                  │
                  └──→ points to next node (ya None if last)

Simplified notation (used throughout this file):

  [val: 10 | next: None]

  •    = reference/pointer to the next node
  None = end of list — koi aur node nahi
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


# ============================================================
# PART 2 — NODE CREATION (Unlinked Nodes)
# ============================================================

"""
Jab hum nodes banate hain, woh initially unlinked hote hain.
Har node apne aap mein exist karta hai — kisi se connected nahi.

Code:
    n1 = ListNode(10)
    n2 = ListNode(20)
    n3 = ListNode(30)
    n4 = ListNode(40)

Memory visualization (4 separate, unlinked nodes):

    n1 → [val:10 | next:None]

    n2 → [val:20 | next:None]

    n3 → [val:30 | next:None]

    n4 → [val:40 | next:None]

Abhi tak koi chain nahi bani — sirf 4 alag-alag nodes hain.
"""

n1 = ListNode(10)
n2 = ListNode(20)
n3 = ListNode(30)
n4 = ListNode(40)


# ============================================================
# PART 3 — LINKING NODES (Step by Step)
# ============================================================

"""
Ab hum nodes ko ek chain mein connect karte hain.
Har step ke baad diagram dekho — kaise chain banti hai.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STEP 1 — n1.next = n2
  n1 ka next pointer ab n2 ko point karta hai.

  n1 → [10 | •]──→ [20 | None]

  n3 → [30 | None]   ← still unlinked
  n4 → [40 | None]   ← still unlinked

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STEP 2 — n2.next = n3
  n2 ka next pointer ab n3 ko point karta hai.

  n1 → [10 | •]──→ [20 | •]──→ [30 | None]

  n4 → [40 | None]   ← still unlinked

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STEP 3 — n3.next = n4
  n3 ka next pointer ab n4 ko point karta hai.
  Chain complete!

  n1 → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
                                                  ↑
                                              end of list
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

n1.next = n2   # Step 1
n2.next = n3   # Step 2
n3.next = n4   # Step 3
# n4.next = None  ← already None by default


# ============================================================
# PART 4 — HEAD POINTER
# ============================================================

"""
head = entry point of the linked list

    head = n1

Visualization:

    head
      ↓
    [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
      n1            n2            n3            n4

"head is the entry point to the linked list."

IMPORTANT:
  - head sirf pehle node ko point karta hai
  - Baaki sab nodes chain ke through accessible hain
  - head ko kabhi lose mat karo — warna poori list lost ho jaati hai
  - Agar head = None → list empty hai
"""

head = n1


# ============================================================
# PART 5 — TRAVERSAL (Step by Step with curr movement)
# ============================================================

"""
Traversal = list ke har node ko ek ek karke visit karna.

Code:
    curr = head
    while curr:
        print(curr.val)
        curr = curr.next

curr ek pointer hai jo ek node se dusre node par move karta hai.
Har iteration mein curr ek step aage badhta hai.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STEP 1 — curr = head  →  curr points to node 10
  Print: 10

  head
    ↓
  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
    ↑
   curr

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STEP 2 — curr = curr.next  →  curr moves to node 20
  Print: 20

  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
                ↑
               curr

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STEP 3 — curr = curr.next  →  curr moves to node 30
  Print: 30

  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
                              ↑
                             curr

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STEP 4 — curr = curr.next  →  curr moves to node 40
  Print: 40

  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
                                          ↑
                                         curr

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STEP 5 — curr = curr.next  →  curr = None
  None is falsy → while loop stops

  curr = None  ← loop ends here

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
KEY NOTES:
  •    = reference to next node
  None = end of list
  curr moves one node at a time
  Linked list traversal always starts from head
"""

curr = head
while curr:
    print(curr.val, end=" → ")
    curr = curr.next
print("None")
# Output: 10 → 20 → 30 → 40 → None


# ============================================================
# PART 6 — FINAL OUTPUT (what traversal prints)
# ============================================================

"""
Final printed output of the traversal above:

  10 → 20 → 30 → 40 → None

Reading it:
  10   → first node  (head)
  20   → second node
  30   → third node
  40   → fourth node (tail)
  None → end of list
"""


# ============================================================
# PART 7 — BEGINNER ANNOTATIONS (Qick Reference)
# ============================================================

"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BEGINNER CHEAT SHEET — Singly Linked List
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Symbol  │ Meaning
  ────────┼──────────────────────────────────────────────────
    •     │ Reference (pointer) to the next node
   None   │ End of the list — koi aur node nahi
   head   │ Entry point — list yahan se shuru hoti hai
   curr   │ Traversal pointer — ek node se dusre par jaata hai

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Rule                           │ Why it matters
  ───────────────────────────────┼──────────────────────────────
  Always start from head         │ Linked list ka koi index nahi
  curr moves one step at a time  │ Random access possible nahi
  Stop when curr is None         │ None = list ka end
  Never lose head reference      │ Warna poori list lost ho jaati

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Full List Visual:

  head
    ↓
  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
    n1            n2            n3            n4

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


# ============================================================
# HELPER: list → linked list
# ============================================================

"""
build_ll([10, 20, 30]) — Python list se linked list banao

How it works internally:

  Input: [10, 20, 30]

  Step 1 — head node banao:
    head → [10 | None]
    curr → [10 | None]

  Step 2 — val=20, curr.next = new node:
    head → [10 | •]──→ [20 | None]
                         ↑
                        curr

  Step 3 — val=30, curr.next = new node:
    head → [10 | •]──→ [20 | •]──→ [30 | None]
                                      ↑
                                     curr

  Return: head  →  [10 | •]──→ [20 | •]──→ [30 | None]
"""

def build_ll(arr):
    """Python list se linked list banao"""
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head


# ============================================================
# HELPER: linked list → list (for printing)
# ============================================================

"""
ll_to_list(head) — linked list ko Python list mein convert karo

How it works:

  Input:  head → [10 | •]──→ [20 | •]──→ [30 | None]

  curr = head
  Iteration 1: result = [10],       curr moves to 20
  Iteration 2: result = [10, 20],   curr moves to 30
  Iteration 3: result = [10, 20, 30], curr = None → stop

  Output: [10, 20, 30]
"""

def ll_to_list(head):
    """Linked list ko Python list mein convert karo"""
    result = []
    curr = head
    while curr:
        result.append(curr.val)
        curr = curr.next
    return result


# ============================================================
# HELPER: print linked list
# ============================================================

"""
print_ll(head, label="") — linked list ko readable format mein print karo

  Input:  head → [10 | •]──→ [20 | •]──→ [30 | None]
  Output: 10 → 20 → 30 → None

  With label:
  Output: My List: 10 → 20 → 30 → None
"""

def print_ll(head, label=""):
    """Linked list ko readable format mein print karo"""
    nodes = ll_to_list(head)
    chain = " → ".join(map(str, nodes)) + " → None"
    if label:
        print(f"{label}: {chain}")
    else:
        print(chain)


# ============================================================
# TEST HELPERS
# ============================================================

head = build_ll([10, 20, 30, 40, 50])
print_ll(head, "Built from list")
# Output: Built from list: 10 → 20 → 30 → 40 → 50 → None

print("As Python list:", ll_to_list(head))
# Output: As Python list: [10, 20, 30, 40, 50]


# ============================================================
# BASIC PROPERTIES
# ============================================================

"""
Working on: head → [1 | •]──→ [2 | •]──→ [3 | •]──→ [4 | •]──→ [5 | None]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
get_length — count karo kitne nodes hain

  curr starts at head, count = 0
  [1]→[2]→[3]→[4]→[5]→None
   ↑
  count=1 → count=2 → count=3 → count=4 → count=5 → stop
  Return: 5

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Head — pehla node

  head → [1 | •]──→ ...
  head.val = 1

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Tail — aakhri node (curr.next == None tak traverse karo)

  [1]──→[2]──→[3]──→[4]──→[5]──→None
                              ↑
                         curr.next is None → stop
  curr.val = 5

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
get_at(head, index) — index par value dhundo

  get_at(head, 2):
  Start at head, move 2 steps forward:
  [1]──→[2]──→[3]──→[4]──→[5]
   0     1     2
                ↑
           return 3

  get_at(head, 9):
  Index 9 exist nahi karta → return None
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

head = build_ll([1, 2, 3, 4, 5])

def get_length(head):
    count = 0
    curr = head
    while curr:
        count += 1
        curr = curr.next
    return count

print("Length:", get_length(head))     # 5

# Head and tail
print("Head:", head.val)               # 1

curr = head
while curr.next:
    curr = curr.next
print("Tail:", curr.val)               # 5

# Access by index
def get_at(head, index):
    curr = head
    for _ in range(index):
        if curr is None:
            return None
        curr = curr.next
    return curr.val if curr else None

print("Index 0:", get_at(head, 0))   # 1
print("Index 2:", get_at(head, 2))   # 3
print("Index 4:", get_at(head, 4))   # 5
print("Index 9:", get_at(head, 9))   # None (out of bounds)


# ============================================================
# SEARCH
# ============================================================

"""
search(head, target) — target value ka index dhundo

Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | •]──→ [50 | None]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
search(head, 30):

  index=0  curr=[10]  10 == 30? No  → move
  index=1  curr=[20]  20 == 30? No  → move
  index=2  curr=[30]  30 == 30? YES → return 2

  [10]──→[20]──→[30]──→[40]──→[50]
   0      1      2
                 ↑
            found at index 2

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
search(head, 99):

  Traverse all 5 nodes — 99 nahi mila
  curr = None → loop ends
  Return: -1  (not found)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def search(head, target):
    """Target value dhundo — return index or -1"""
    curr = head
    index = 0
    while curr:
        if curr.val == target:
            return index
        curr = curr.next
        index += 1
    return -1

head = build_ll([10, 20, 30, 40, 50])
print("Search 30:", search(head, 30))   # 2
print("Search 99:", search(head, 99))   # -1


# ============================================================
# KEY TAKEAWAYS
# ============================================================

"""
Linked List:
- Nodes pointers se connected hain
- Random access nahi — O(n) traversal
- Head insert/delete O(1)
- Python mein class-based implementation

Node class:
  class ListNode:
      def __init__(self, val=0, next=None):
          self.val = val
          self.next = next

Helpers yaad rakho:
  build_ll(arr)    → list se LL banao
  ll_to_list(head) → LL se list banao
  print_ll(head)   → readable print
"""


# ============================================================
# PRACTICE QESTIONS
# ============================================================

"""
Is file mein jo concepts cover kiye — unpe based qestions.
Khud try karo pehle, phir solution dekho.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q. Print all node values
    Input:  1 → 2 → 3 → 4 → 5 → None
    Output: 1 2 3 4 5

Q. Find the length of a linked list
    Input:  10 → 20 → 30 → None
    Output: 3

Q. Search for a value — return True/False
    Input:  1 → 2 → 3 → 4 → None,  target = 3
    Output: True

    Input:  1 → 2 → 3 → 4 → None,  target = 9
    Output: False

Q. Find the value at a given index (0-based)
    Input:  10 → 20 → 30 → 40 → None,  index = 2
    Output: 30

    Input:  10 → 20 → 30 → None,  index = 5
    Output: None  (out of bounds)

Q. Find the Nth node from the END
    Input:  1 → 2 → 3 → 4 → 5 → None,  n = 2
    Output: 4   (2nd from end)

    Hint: Two pointer — fast aur slow.
          Fast ko pehle n steps aage bhejo,
          phir dono ko saath chalao.
          Jab fast = None, slow = answer.

Q. Find the middle node
    Input:  1 → 2 → 3 → 4 → 5 → None
    Output: 3   (middle node)

    Input:  1 → 2 → 3 → 4 → None
    Output: 3   (second middle for even length)

    Hint: Fast/slow pointer —
          fast 2 steps, slow 1 step.
          Jab fast = None, slow = middle.

Q. Count occurrences of a value
    Input:  1 → 2 → 2 → 3 → 2 → None,  target = 2
    Output: 3

Q. Check if linked list is empty
    Input:  head = None
    Output: True

Q. Get the tail node value
    Input:  5 → 10 → 15 → 20 → None
    Output: 20

Q0. Print linked list in reverse using a stack
     Input:  1 → 2 → 3 → 4 → None
     Output: 4 3 2 1

     Hint: Traverse karo aur values stack mein push karo,
           phir pop karte jao.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
