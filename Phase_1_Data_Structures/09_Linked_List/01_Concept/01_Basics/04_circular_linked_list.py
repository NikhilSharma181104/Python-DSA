"""
Circular Linked List — Implementation
Last node ka next → head (loop)

Use cases:
  - Round-robin scheduling
  - Music playlist (loop)
  - Circular buffer

Time:
  - Insert at head/tail: O(1) with tail pointer
  - Delete: O(n)
  - Traverse: O(n) — careful with termination condition
Space: O(n)
"""

# ============================================================
# NODE CLASS
# ============================================================

"""
CLL Node — SLL jaisa, but last node ka next → head (not None)

  SLL:  [10 | •]──→ [20 | •]──→ [30 | None]
                                       ↑
                                    ends here

  CLL:  [10 | •]──→ [20 | •]──→ [30 | •]──┐
          ↑                                │
          └────────────────────────────────┘
                  last node wraps back to head!

Simplified circular notation:

  head
    ↓
  [10]──→[20]──→[30]──→(back to head)
"""

class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None


# ============================================================
# CIRCULAR LINKED LIST CLASS
# ============================================================

"""
CircularLinkedList internally:

  self.tail → last node  (tail pointer rakhte hain)
  self.head → tail.next  (head = tail.next, property se)
  self.size → total node count

  Why tail pointer?
    - tail se head bhi O(1) mein milta hai (tail.next = head)
    - Insert at head aur tail dono O(1) ho jaate hain

  Memory layout:

    tail
      ↓
    [10]──→[20]──→[30]──→[40]──┐
      ↑                        │
      └────────────────────────┘
      head = tail.next = [10]

  Single node case:
    tail
      ↓
    [10]──┐
      ↑   │
      └───┘   (node points to itself)
"""

class CircularLinkedList:
    def __init__(self):
        self.tail = None   # tail pointer rakhte hain — head = tail.next
        self.size = 0

    @property
    def head(self):
        return self.tail.next if self.tail else None

    # --------------------------------------------------------
    # DISPLAY
    # --------------------------------------------------------

    """
    display() — list ke saare nodes print karo

    Working on: [10]──→[20]──→[30]──→(back to head)

    curr = tail.next  (start from head = 10)
    Loop until curr comes back to head:

      curr=[10] → append "10" → move
      curr=[20] → append "20" → move
      curr=[30] → append "30" → move
      curr=[10] → back to head → STOP

    Output: 10 → 20 → 30 → (back to head)

    IMPORTANT: Termination condition = curr == tail.next (head)
    Agar None check karo toh infinite loop ho jaayega!
    """

    def display(self):
        if not self.tail:
            print("Empty list")
            return
        nodes = []
        curr = self.tail.next   # start from head
        while True:
            nodes.append(str(curr.val))
            curr = curr.next
            if curr == self.tail.next:   # back to head
                break
        print(" → ".join(nodes) + " → (back to head)")

    def to_list(self):
        if not self.tail:
            return []
        result = []
        curr = self.tail.next
        while True:
            result.append(curr.val)
            curr = curr.next
            if curr == self.tail.next:
                break
        return result

    # --------------------------------------------------------
    # INSERT AT HEAD  —  O(1)
    # --------------------------------------------------------

    """
    insert_at_head(val) — new node ko list ke shuruaat mein daalo

    Before:
      tail
        ↓
      [10]──→[20]──→[30]──┐
        ↑                  │
        └──────────────────┘

    Step 1 — new node banao:
      new_node → [5 | None]

    Step 2 — new_node.next = tail.next  (5 → old head = 10):
      new_node → [5 | •]──→ [10]

    Step 3 — tail.next = new_node  (tail = 30, 30 → 5):
      [10]──→[20]──→[30]──→[5]──→[10]...
      Wait — now head = tail.next = 5 ✓

    After:
      tail
        ↓
      [5]──→[10]──→[20]──→[30]──┐
        ↑                        │
        └────────────────────────┘
      head = tail.next = [5]

    Why O(1)? — tail pointer se head direct milta hai, koi traversal nahi.
    """

    def insert_at_head(self, val):
        """O(1) — new node ko head bana do (tail.next = new_node)"""
        new_node = ListNode(val)
        if not self.tail:
            new_node.next = new_node   # points to itself
            self.tail = new_node
        else:
            new_node.next = self.tail.next   # new_node → old head
            self.tail.next = new_node        # tail → new head
        self.size += 1

    # --------------------------------------------------------
    # INSERT AT TAIL  —  O(1)
    # --------------------------------------------------------

    """
    insert_at_tail(val) — new node ko list ke end mein daalo

    Before:
      tail
        ↓
      [10]──→[20]──→[30]──┐
        ↑                  │
        └──────────────────┘

    Step 1 — new node banao:
      new_node → [40 | None]

    Step 2 — new_node.next = tail.next  (40 → head = 10):
      new_node → [40 | •]──→ [10]

    Step 3 — tail.next = new_node  (old tail = 30, 30 → 40):
      [10]──→[20]──→[30]──→[40]──→[10]...

    Step 4 — tail = new_node  (update tail to 40):
      tail
        ↓
      [10]──→[20]──→[30]──→[40]──┐
        ↑                         │
        └─────────────────────────┘

    Why O(1)? — tail pointer directly update kiya, koi traversal nahi.
    """

    def insert_at_tail(self, val):
        """O(1) — new node ko tail bana do"""
        new_node = ListNode(val)
        if not self.tail:
            new_node.next = new_node
            self.tail = new_node
        else:
            new_node.next = self.tail.next   # new_node → head
            self.tail.next = new_node        # old tail → new_node
            self.tail = new_node             # update tail
        self.size += 1

    # --------------------------------------------------------
    # INSERT AT INDEX  —  O(n)
    # --------------------------------------------------------

    """
    insert_at_index(index, val) — kisi bhi position par insert karo

    Before: [10]──→[20]──→[30]──→(back to head)
    insert_at_index(2, 25)  →  index 2 par 25 daalo

    Step 1 — new node banao:
      new_node → [25 | None]

    Step 2 — (index-1) = 1 steps chalke, curr = node at index 1 (value 20):
      [10]──→[20]──→[30]──→(back to head)
                ↑
               curr  (index 1)

    Step 3 — new_node.next = curr.next  (25 → 30):
      new_node → [25 | •]──→ [30]

    Step 4 — curr.next = new_node  (20 → 25):
      [10]──→[20]──→[25]──→[30]──→(back to head)

    After:
      tail
        ↓
      [10]──→[20]──→[25]──→[30]──┐
        ↑                         │
        └─────────────────────────┘
    """

    def insert_at_index(self, index, val):
        """O(n) — index wale node se pehle insert karo"""
        if index < 0 or index > self.size:
            print(f"Index {index} out of range")
            return
        if index == 0:
            self.insert_at_head(val)
            return
        if index == self.size:
            self.insert_at_tail(val)
            return
        new_node = ListNode(val)
        curr = self.tail.next   # start from head
        for _ in range(index - 1):
            curr = curr.next
        new_node.next = curr.next
        curr.next = new_node
        self.size += 1

    # --------------------------------------------------------
    # DELETE AT HEAD  —  O(1)
    # --------------------------------------------------------

    """
    delete_at_head() — pehle node ko remove karo

    Before:
      tail
        ↓
      [10]──→[20]──→[30]──┐
        ↑                  │
        └──────────────────┘
      head = tail.next = [10]

    Step 1 — tail.next = tail.next.next  (tail → old head's next = 20):
      tail
        ↓
      [20]──→[30]──┐
        ↑           │
        └───────────┘
      [10] is now unreferenced → garbage collected

    After:
      tail
        ↓
      [20]──→[30]──┐
        ↑           │
        └───────────┘
      head = tail.next = [20]

    Why O(1)? — Sirf tail.next update kiya.
    """

    def delete_at_head(self):
        """O(1) — tail.next ko aage shift karo"""
        if not self.tail:
            print("List is empty")
            return
        val = self.tail.next.val
        if self.tail.next == self.tail:   # only one node
            self.tail = None
        else:
            self.tail.next = self.tail.next.next
        self.size -= 1
        return val

    # --------------------------------------------------------
    # DELETE AT TAIL  —  O(n)
    # --------------------------------------------------------

    """
    delete_at_tail() — aakhri node ko remove karo

    Before:
      tail
        ↓
      [10]──→[20]──→[30]──┐
        ↑                  │
        └──────────────────┘

    CLL mein tail delete O(n) hai — kyunki tail.prev nahi hota.
    Tail se ek pehle wala node dhundna padta hai (traverse).

    Step 1 — traverse karo, curr = node just before tail (value 20):
      [10]──→[20]──→[30]──→(back to head)
                ↑
               curr  (curr.next == tail)

    Step 2 — curr.next = tail.next  (20 → head = 10, skip 30):
      [10]──→[20]──┐
        ↑           │
        └───────────┘
      [30] is now unreferenced → garbage collected

    Step 3 — tail = curr  (naya tail = 20):
      tail
        ↓
      [10]──→[20]──┐
        ↑           │
        └───────────┘

    Why O(n)? — CLL mein prev pointer nahi — tail ke pehle wale
    node tak pahunchne ke liye traverse karna padta hai.
    (DLL mein tail.prev hota — O(1) hota)
    """

    def delete_at_tail(self):
        """O(n) — tail ke pehle wala node dhundo, phir tail update karo"""
        if not self.tail:
            print("List is empty")
            return
        val = self.tail.val
        if self.tail.next == self.tail:   # only one node
            self.tail = None
            self.size -= 1
            return val
        curr = self.tail.next   # start from head
        while curr.next != self.tail:
            curr = curr.next
        curr.next = self.tail.next   # curr → head (skip old tail)
        self.tail = curr             # update tail
        self.size -= 1
        return val

    # --------------------------------------------------------
    # DELETE AT INDEX  —  O(n)
    # --------------------------------------------------------

    """
    delete_at_index(index) — index wala node remove karo

    Before: [10]──→[20]──→[30]──→[40]──→(back to head)
    delete_at_index(2)  →  index 2 (value 30) remove karo

    Step 1 — (index-1) = 1 steps chalke, curr = node at index 1 (value 20):
      [10]──→[20]──→[30]──→[40]──→(back to head)
                ↑
               curr  (index 1)

    Step 2 — curr.next = curr.next.next  (20 → 40, skip 30):
      [10]──→[20]──→[40]──→(back to head)
      [30] is now unreferenced → garbage collected

    After:
      tail
        ↓
      [10]──→[20]──→[40]──┐
        ↑                  │
        └──────────────────┘

    Special case — deleting tail node (index = size-1):
      tail pointer bhi update karna padega.
    """

    def delete_at_index(self, index):
        """O(n) — index wale node ko bypass karo"""
        if index < 0 or index >= self.size:
            print(f"Index {index} out of range")
            return
        if index == 0:
            return self.delete_at_head()
        if index == self.size - 1:
            return self.delete_at_tail()
        curr = self.tail.next   # start from head
        for _ in range(index - 1):
            curr = curr.next
        val = curr.next.val
        curr.next = curr.next.next
        self.size -= 1
        return val

    # --------------------------------------------------------
    # DELETE BY VALUE  —  O(n)
    # --------------------------------------------------------

    """
    delete_by_value(val) — specific value wala node remove karo

    Before: [10]──→[20]──→[30]──→[40]──→(back to head)
    delete_by_value(20)

    Traverse karo, prev aur curr track karo:

      prev=[40](tail), curr=[10](head)  →  10==20? No  → move
      prev=[10],       curr=[20]        →  20==20? YES → found

    Step — prev.next = curr.next  (10 → 30, skip 20):
      [10]──→[30]──→[40]──→(back to head)
      [20] is now unreferenced → garbage collected

    After: [10]──→[30]──→[40]──→(back to head)

    Special cases:
      - Deleting head: tail.next = curr.next
      - Deleting tail: prev.next = tail.next (head), tail = prev
      - Only one node: tail = None
    """

    def delete_by_value(self, val):
        """O(n) — value dhundo aur node ko bypass karo"""
        if not self.tail:
            return False
        curr = self.tail.next   # start from head
        prev = self.tail

        for _ in range(self.size):
            if curr.val == val:
                if curr == self.tail and curr == self.tail.next:
                    # only one node
                    self.tail = None
                elif curr == self.tail.next:
                    # deleting head
                    self.tail.next = curr.next
                elif curr == self.tail:
                    # deleting tail
                    prev.next = self.tail.next
                    self.tail = prev
                else:
                    prev.next = curr.next
                self.size -= 1
                return True
            prev = curr
            curr = curr.next
        return False

    # --------------------------------------------------------
    # UTILITY
    # --------------------------------------------------------

    def length(self):
        return self.size

    def is_empty(self):
        return self.tail is None


# ============================================================
# TESTS
# ============================================================

print("--- Insert Operations ---")
cll = CircularLinkedList()
cll.insert_at_tail(10)
cll.insert_at_tail(20)
cll.insert_at_tail(30)
cll.display()                          # 10 → 20 → 30 → (back to head)

cll.insert_at_head(5)
cll.display()                          # 5 → 10 → 20 → 30 → (back to head)
print("Size:", cll.length())           # 4

cll.insert_at_index(2, 15)
cll.display()                          # 5 → 10 → 15 → 20 → 30 → (back to head)
print("Size:", cll.length())           # 5

print("\n--- Delete Operations ---")
cll.delete_at_head()
cll.display()                          # 10 → 15 → 20 → 30 → (back to head)

cll.delete_at_tail()
cll.display()                          # 10 → 15 → 20 → (back to head)

cll.delete_at_index(1)
cll.display()                          # 10 → 20 → (back to head)

cll.delete_by_value(20)
cll.display()                          # 10 → (back to head)

print("\n--- Circular Nature ---")
cll2 = CircularLinkedList()
for v in [1, 2, 3, 4, 5]:
    cll2.insert_at_tail(v)
cll2.display()

"""
Round-robin traversal — circular nature ka demonstration

  List: [1]──→[2]──→[3]──→[4]──→[5]──┐
          ↑                            │
          └────────────────────────────┘

  Step 1: curr=1  →  Step 2: curr=2  →  Step 3: curr=3
  Step 4: curr=4  →  Step 5: curr=5  →  Step 6: curr=1  (wrap!)
  Step 7: curr=2  →  Step 8: curr=3

  curr.next kabhi None nahi hota — isliye manually steps count karo.
"""

print("\nRound-robin traversal (8 steps):")
curr = cll2.head
for i in range(8):
    print(f"  Step {i+1}: {curr.val}")
    curr = curr.next


# ============================================================
# PRACTICE QUESTIONS
# ============================================================

"""
Is file mein jo CLL operations cover kiye — unpe based questions.
Khud try karo pehle, phir solution dekho.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1. Insert at tail
    Input:  1 → 2 → 3 → (back to head),  insert 4
    Output: 1 → 2 → 3 → 4 → (back to head)

Q2. Insert at head
    Input:  10 → 20 → 30 → (back to head),  insert 5
    Output: 5 → 10 → 20 → 30 → (back to head)

Q3. Delete the head node
    Input:  1 → 2 → 3 → (back to head)
    Output: 2 → 3 → (back to head)

Q4. Delete a node by value
    Input:  10 → 20 → 30 → 40 → (back to head),  val=20
    Output: 10 → 30 → 40 → (back to head)

    Edge case: val=10 (head)
    Output: 20 → 30 → 40 → (back to head)

Q5. Find the length
    Input:  5 → 10 → 15 → (back to head)
    Output: 3

Q6. Search for a value
    Input:  1 → 2 → 3 → 4 → (back to head),  val=3
    Output: True (or index 2)

Q7. Print all nodes (without infinite loop)
    Input:  A → B → C → (back to head)
    Output: A B C

    Hint: Termination condition = curr == head (not None check)

Q8. Simulate a round-robin scheduler
    Tasks: [P1, P2, P3] in a circular list
    Run each task for 1 turn, cycle 3 times
    Output: P1 P2 P3 P1 P2 P3 P1 P2 P3

Q9. Find the Nth node from the head in a CLL
    Input:  10 → 20 → 30 → 40 → (back to head),  n=3
    Output: 30  (1-indexed)

Q10. Check if a CLL has only one node
     Input:  [5] → (back to itself)
     Output: True

     Input:  1 → 2 → (back to head)
     Output: False

     Hint: tail.next == tail

Q11. Insert at a given index
     Input:  10 → 20 → 30 → (back to head),  index=2, val=25
     Output: 10 → 20 → 25 → 30 → (back to head)

Q12. Delete the tail node
     Input:  10 → 20 → 30 → (back to head)
     Output: 10 → 20 → (back to head)

     Why is this O(n) in CLL but O(1) in DLL?
     (Hint: CLL mein prev pointer nahi — tail ke pehle
      wale node tak traverse karna padta hai)

Q13. Delete at a given index
     Input:  10 → 20 → 30 → 40 → (back to head),  index=2
     Output: 10 → 20 → 40 → (back to head)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
