"""
Doubly Linked List — Full Implementation
Har node mein prev + next dono pointers

Time:
  - Insert at head/tail: O(1)
  - Insert at index: O(n)
  - Delete at head/tail: O(1)
  - Delete by value: O(n)
Space: O(n)
"""

# ============================================================
# NODE CLASS
# ============================================================

"""
DLL Node — do pointers: prev aur next

  ┌──────┬───────┬──────┐
  │ prev │  val  │ next │
  └──────┴───────┴──────┘
     ↑                ↑
  previous node    next node

  None ←[prev | 10 | next]⇄[prev | 20 | next]⇄[prev | 30 | next]→ None

  SLL vs DLL:
    SLL:  [10 | •]──→ [20 | •]──→ [30 | None]   (1 pointer)
    DLL:  [None|10|•]⇄[•|20|•]⇄[•|30|None]      (2 pointers)
"""

class DLLNode:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None


# ============================================================
# DOUBLY LINKED LIST CLASS
# ============================================================

"""
DoublyLinkedList internally:

  self.head → first node
  self.tail → last node   ← DLL advantage: O(1) tail access
  self.size → total node count

  head                                    tail
    ↓                                       ↓
  [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|None]
"""

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # --------------------------------------------------------
    # DISPLAY
    # --------------------------------------------------------

    """
    display_forward() — head se tail tak print karo

      head → [10] ⇄ [20] ⇄ [30] ⇄ [40] ← tail
      Output: None ← 10 ⇄ 20 ⇄ 30 ⇄ 40 → None

    display_backward() — tail se head tak print karo (DLL advantage)

      tail → [40] ⇄ [30] ⇄ [20] ⇄ [10] ← head
      Output: None ← 40 ⇄ 30 ⇄ 20 ⇄ 10 → None

    SLL mein backward traversal possible nahi — DLL mein possible hai!
    """

    def display_forward(self):
        """Head se tail tak print karo"""
        nodes = []
        curr = self.head
        while curr:
            nodes.append(str(curr.val))
            curr = curr.next
        print("Forward:  None ← " + " ⇄ ".join(nodes) + " → None")

    def display_backward(self):
        """Tail se head tak print karo"""
        nodes = []
        curr = self.tail
        while curr:
            nodes.append(str(curr.val))
            curr = curr.prev
        print("Backward: None ← " + " ⇄ ".join(nodes) + " → None")

    # --------------------------------------------------------
    # INSERT AT HEAD  —  O(1)
    # --------------------------------------------------------

    """
    insert_at_head(val) — new node ko list ke shuruaat mein daalo

    Before:
      head                    tail
        ↓                       ↓
      [None|20|•]⇄[•|30|None]

    Step 1 — new node banao:
      new_node → [None|10|None]

    Step 2 — new_node.next = head  (10 → 20):
      new_node → [None|10|•]──→ [None|20|•]⇄[•|30|None]

    Step 3 — head.prev = new_node  (20 ← 10):
      new_node → [None|10|•]⇄[•|20|•]⇄[•|30|None]

    Step 4 — head = new_node:
      head
        ↓
      [None|10|•]⇄[•|20|•]⇄[•|30|None]
                                  ↑
                                 tail

    After:
      head                    tail
        ↓                       ↓
      [None|10|•]⇄[•|20|•]⇄[•|30|None]
    """

    def insert_at_head(self, val):
        """O(1) — new node ko head bana do"""
        new_node = DLLNode(val)
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size += 1

    # --------------------------------------------------------
    # INSERT AT TAIL  —  O(1)
    # --------------------------------------------------------

    """
    insert_at_tail(val) — new node ko list ke end mein daalo

    Before:
      head                    tail
        ↓                       ↓
      [None|10|•]⇄[•|20|None]

    Step 1 — new node banao:
      new_node → [None|30|None]

    Step 2 — new_node.prev = tail  (30 ← 20):
      new_node → [•|30|None]  (prev points to 20)

    Step 3 — tail.next = new_node  (20 → 30):
      [None|10|•]⇄[•|20|•]──→ [•|30|None]

    Step 4 — tail = new_node:
      head                         tail
        ↓                            ↓
      [None|10|•]⇄[•|20|•]⇄[•|30|None]

    Why O(1)? — tail pointer hai, direct access — koi traversal nahi!
    (SLL mein tail insert O(n) tha — DLL mein O(1) hai)
    """

    def insert_at_tail(self, val):
        """O(1) — tail pointer hai, direct insert"""
        new_node = DLLNode(val)
        if not self.tail:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    # --------------------------------------------------------
    # INSERT AT INDEX  —  O(n)
    # --------------------------------------------------------

    """
    insert_at_index(index, val) — kisi bhi position par insert karo

    Before: [None|10|•]⇄[•|20|•]⇄[•|30|None]
    insert_at_index(2, 25)  →  index 2 par 25 daalo

    Step 1 — new node banao:
      new_node → [None|25|None]

    Step 2 — index steps chalke, curr = node at index 2 (value 30):
      [None|10|•]⇄[•|20|•]⇄[•|30|None]
                               ↑
                              curr  (index 2)

    Step 3 — prev_node = curr.prev  (node at index 1 = 20):
      prev_node → [•|20|•]

    Step 4 — 4 pointer updates (order matters!):
      prev_node.next = new_node   →  20 → 25
      new_node.prev  = prev_node  →  20 ← 25
      new_node.next  = curr       →  25 → 30
      curr.prev      = new_node   →  25 ← 30

    After: [None|10|•]⇄[•|20|•]⇄[•|25|•]⇄[•|30|None]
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
        new_node = DLLNode(val)
        curr = self.head
        for _ in range(index):
            curr = curr.next
        prev_node = curr.prev
        prev_node.next = new_node
        new_node.prev = prev_node
        new_node.next = curr
        curr.prev = new_node
        self.size += 1

    # --------------------------------------------------------
    # DELETE AT HEAD  —  O(1)
    # --------------------------------------------------------

    """
    delete_at_head() — pehle node ko remove karo

    Before:
      head                         tail
        ↓                            ↓
      [None|10|•]⇄[•|20|•]⇄[•|30|None]

    Step 1 — head = head.next  (head ko aage shift karo):
      head                    tail
        ↓                       ↓
      [•|20|•]⇄[•|30|None]
      [10] is now unreferenced → garbage collected

    Step 2 — head.prev = None  (naya head ka prev clear karo):
      head                    tail
        ↓                       ↓
      [None|20|•]⇄[•|30|None]

    Why O(1)? — Sirf head pointer update kiya.
    """

    def delete_at_head(self):
        """O(1) — head ko aage shift karo"""
        if not self.head:
            print("List is empty")
            return
        val = self.head.val
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        self.size -= 1
        return val

    # --------------------------------------------------------
    # DELETE AT TAIL  —  O(1)
    # --------------------------------------------------------

    """
    delete_at_tail() — aakhri node ko remove karo

    Before:
      head                         tail
        ↓                            ↓
      [None|10|•]⇄[•|20|•]⇄[•|30|None]

    Step 1 — tail = tail.prev  (tail ko peeche shift karo):
      head              tail
        ↓                 ↓
      [None|10|•]⇄[•|20|•]
      [30] is now unreferenced → garbage collected

    Step 2 — tail.next = None  (naya tail ka next clear karo):
      head              tail
        ↓                 ↓
      [None|10|•]⇄[•|20|None]

    Why O(1)? — tail pointer hai, direct access — koi traversal nahi!
    (SLL mein tail delete O(n) tha — DLL mein O(1) hai)
    """

    def delete_at_tail(self):
        """O(1) — tail pointer hai, direct delete"""
        if not self.tail:
            print("List is empty")
            return
        val = self.tail.val
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        self.size -= 1
        return val

    # --------------------------------------------------------
    # DELETE BY VALUE  —  O(n)
    # --------------------------------------------------------

    """
    delete_by_value(val) — specific value wala node remove karo

    Before: [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|None]
    delete_by_value(20)

    Step 1 — traverse karo, curr = node with val 20:
      [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|None]
                    ↑
                   curr  (curr.val == 20 → found)

    Step 2 — 2 pointer updates (bypass curr):
      curr.prev.next = curr.next   →  10 → 30
      curr.next.prev = curr.prev   →  10 ← 30

    After: [None|10|•]⇄[•|30|•]⇄[•|40|None]
    [20] is now unreferenced → garbage collected

    DLL advantage: prev pointer hone se, sirf curr chahiye —
    SLL mein prev node bhi track karna padta tha!
    """

    def delete_by_value(self, val):
        """O(n) — value dhundo aur node ko bypass karo"""
        curr = self.head
        while curr:
            if curr.val == val:
                if curr == self.head:
                    self.delete_at_head()
                elif curr == self.tail:
                    self.delete_at_tail()
                else:
                    curr.prev.next = curr.next
                    curr.next.prev = curr.prev
                    self.size -= 1
                return True
            curr = curr.next
        return False  # not found

    # --------------------------------------------------------
    # DELETE AT INDEX  —  O(n)
    # --------------------------------------------------------

    """
    delete_at_index(index) — index wala node remove karo

    Before: [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|None]
    delete_at_index(2)  →  index 2 (value 30) remove karo

    Step 1 — index steps chalke, curr = node at index 2 (value 30):
      [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|None]
                               ↑
                              curr  (index 2)

    Step 2 — 2 pointer updates (curr ko bypass karo):
      curr.prev.next = curr.next   →  20 → 40
      curr.next.prev = curr.prev   →  20 ← 40

    After: [None|10|•]⇄[•|20|•]⇄[•|40|None]
    [30] is now unreferenced → garbage collected

    DLL advantage: prev pointer hone se sirf curr chahiye —
    SLL mein prev node bhi track karna padta tha!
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
        curr = self.head
        for _ in range(index):
            curr = curr.next
        curr.prev.next = curr.next
        curr.next.prev = curr.prev
        self.size -= 1
        return curr.val

    # --------------------------------------------------------
    # SEARCH  —  O(n)
    # --------------------------------------------------------

    """
    search(val) — value ka index dhundo

    Working on: [None|10|•]⇄[•|20|•]⇄[•|30|•]⇄[•|40|None]
    search(30):

      index=0  curr=[10]  10==30? No  → move forward
      index=1  curr=[20]  20==30? No  → move forward
      index=2  curr=[30]  30==30? YES → return 2

      [10]⇄[20]⇄[30]⇄[40]
       0    1    2
                 ↑
            found! return 2
    """

    def search(self, val):
        """O(n) — value ka index return karo"""
        curr = self.head
        index = 0
        while curr:
            if curr.val == val:
                return index
            curr = curr.next
            index += 1
        return -1

    # --------------------------------------------------------
    # UTILITY
    # --------------------------------------------------------

    def length(self):
        return self.size

    def is_empty(self):
        return self.head is None


# ============================================================
# TESTS
# ============================================================

print("--- Insert Operations ---")
dll = DoublyLinkedList()
dll.insert_at_tail(20)
dll.insert_at_tail(30)
dll.insert_at_tail(40)
dll.insert_at_head(10)
dll.display_forward()                  # None ← 10 ⇄ 20 ⇄ 30 ⇄ 40 → None
dll.display_backward()                 # None ← 40 ⇄ 30 ⇄ 20 ⇄ 10 → None

dll.insert_at_index(2, 25)
dll.display_forward()                  # None ← 10 ⇄ 20 ⇄ 25 ⇄ 30 ⇄ 40 → None
print("Size:", dll.length())           # 5

print("\n--- Delete Operations ---")
dll.delete_at_head()
dll.display_forward()                  # None ← 20 ⇄ 25 ⇄ 30 ⇄ 40 → None

dll.delete_at_tail()
dll.display_forward()                  # None ← 20 ⇄ 25 ⇄ 30 → None

dll.delete_by_value(25)
dll.display_forward()                  # None ← 20 ⇄ 30 → None

print("\n--- Delete at Index ---")
dll3 = DoublyLinkedList()
for v in [10, 20, 30, 40]:
    dll3.insert_at_tail(v)
dll3.display_forward()                 # None ← 10 ⇄ 20 ⇄ 30 ⇄ 40 → None
dll3.delete_at_index(2)
dll3.display_forward()                 # None ← 10 ⇄ 20 ⇄ 40 → None
dll3.delete_at_index(0)
dll3.display_forward()                 # None ← 20 ⇄ 40 → None
dll3.delete_at_index(1)
dll3.display_forward()                 # None ← 20 → None

print("\n--- Search ---")
dll2 = DoublyLinkedList()
for v in [10, 20, 30, 40, 50]:
    dll2.insert_at_tail(v)
dll2.display_forward()

print("Search 30:", dll2.search(30))   # 2
print("Search 99:", dll2.search(99))   # -1

print("\n--- DLL Advantage: O(1) tail delete ---")
print("Tail before:", dll2.tail.val)   # 50
dll2.delete_at_tail()
print("Tail after:", dll2.tail.val)    # 40
dll2.display_forward()


# ============================================================
# PRACTICE QUESTIONS
# ============================================================

"""
Is file mein jo DLL operations cover kiye — unpe based questions.
Khud try karo pehle, phir solution dekho.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1. Insert at head
    Input:  None ← 20 ⇄ 30 → None,  insert 10
    Output: None ← 10 ⇄ 20 ⇄ 30 → None

Q2. Insert at tail
    Input:  None ← 10 ⇄ 20 → None,  insert 30
    Output: None ← 10 ⇄ 20 ⇄ 30 → None

Q3. Insert at a given index
    Input:  None ← 10 ⇄ 20 ⇄ 40 → None,  index=2, val=30
    Output: None ← 10 ⇄ 20 ⇄ 30 ⇄ 40 → None

Q4. Delete the head node — O(1)
    Input:  None ← 10 ⇄ 20 ⇄ 30 → None
    Output: None ← 20 ⇄ 30 → None

Q5. Delete the tail node — O(1)
    Input:  None ← 10 ⇄ 20 ⇄ 30 → None
    Output: None ← 10 ⇄ 20 → None

    Why is this O(1) in DLL but O(n) in SLL?

Q6. Delete a node by value
    Input:  None ← 10 ⇄ 20 ⇄ 30 ⇄ 40 → None,  val=20
    Output: None ← 10 ⇄ 30 ⇄ 40 → None

Q7. Traverse forward and backward
    Input:  None ← 1 ⇄ 2 ⇄ 3 ⇄ 4 ⇄ 5 → None
    Forward output:  1 2 3 4 5
    Backward output: 5 4 3 2 1

Q8. Search for a value
    Input:  None ← 10 ⇄ 20 ⇄ 30 → None,  val=20
    Output: index 1

Q9. Find the length
    Input:  None ← 5 ⇄ 10 ⇄ 15 ⇄ 20 → None
    Output: 4

Q10. Check if DLL is a palindrome
     Input:  None ← 1 ⇄ 2 ⇄ 3 ⇄ 2 ⇄ 1 → None
     Output: True

     Input:  None ← 1 ⇄ 2 ⇄ 3 → None
     Output: False

     Hint: head se aur tail se dono taraf simultaneously
           traverse karo — values compare karte jao.

Q11. Delete at a given index
     Input:  None ← 10 ⇄ 20 ⇄ 30 ⇄ 40 → None,  index=2
     Output: None ← 10 ⇄ 20 ⇄ 40 → None

     Why is this easier in DLL than SLL?
     (Hint: DLL mein curr se hi prev access ho jata hai —
      SLL mein (index-1) par rukna padta tha)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
