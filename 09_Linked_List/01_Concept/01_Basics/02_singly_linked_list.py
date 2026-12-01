"""
Singly Linked List - Full Implementation
Insert, Delete, Search, Display, Reverse

Time:
  - Insert at head: O(1)
  - Insert at tail: O(n) without tail pointer
  - Insert at index: O(n)
  - Delete: O(n)
  - Search: O(n)
Space: O(n)
"""

# ============================================================
# NODE CLASS
# ============================================================

"""
SLL Node - sirf ek pointer (next)

  ┌───────┬──────┐
  │  val  │ next │──→ next node (ya None)
  └───────┴──────┘

  [10 | •]──→ [20 | •]──→ [30 | None]
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ============================================================
# SINGLY LINKED LIST CLASS
# ============================================================

"""
SinglyLinkedList internally:

  self.head → first node
  self.size → total node count

  head
    ↓
  [10 | •]──→ [20 | •]──→ [30 | None]
"""

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    # --------------------------------------------------------
    # DISPLAY
    # --------------------------------------------------------

    """
    display() - har node ka val print karo

      head → [10 | •]──→ [20 | •]──→ [30 | None]

      curr visits: 10 → 20 → 30 → None
      Output: 10 → 20 → 30 → None
    """

    def display(self):
        nodes = []
        curr = self.head
        while curr:
            nodes.append(str(curr.val))
            curr = curr.next
        print(" → ".join(nodes) + " → None")

    def to_list(self):
        result = []
        curr = self.head
        while curr:
            result.append(curr.val)
            curr = curr.next
        return result

    # --------------------------------------------------------
    # INSERT AT HEAD  -  O(1)
    # --------------------------------------------------------

    """
    insert_at_head(val) - new node ko list ke shuruaat mein daalo

    Before: head → [20 | •]──→ [30 | None]

    Step 1 - new node banao:
      new_node → [10 | None]

    Step 2 - new_node.next = head (old head ko point karo):
      new_node → [10 | •]──→ [20 | •]──→ [30 | None]

    Step 3 - head = new_node (head update karo):
      head → [10 | •]──→ [20 | •]──→ [30 | None]

    After: head → [10 | •]──→ [20 | •]──→ [30 | None]

    Why O(1)? - Koi traversal nahi, sirf pointers update kiye.
    """

    def insert_at_head(self, val):
        """O(1) - new node ko head bana do"""
        new_node = ListNode(val)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    # --------------------------------------------------------
    # INSERT AT TAIL  -  O(n)
    # --------------------------------------------------------

    """
    insert_at_tail(val) - new node ko list ke end mein daalo

    Before: head → [10 | •]──→ [20 | •]──→ [30 | None]

    Step 1 - new node banao:
      new_node → [40 | None]

    Step 2 - last node tak traverse karo (curr.next == None):
      [10 | •]──→ [20 | •]──→ [30 | None]
                                  ↑
                                 curr  (curr.next is None → stop)

    Step 3 - curr.next = new_node:
      [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]

    After: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]

    Why O(n)? - Tail tak pahunchne ke liye poori list traverse karni padti hai.
    """

    def insert_at_tail(self, val):
        """O(n) - last node tak traverse karo"""
        new_node = ListNode(val)
        if not self.head:
            self.head = new_node
            self.size += 1
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        self.size += 1

    # --------------------------------------------------------
    # INSERT AT INDEX  -  O(n)
    # --------------------------------------------------------

    """
    insert_at_index(index, val) - kisi bhi position par insert karo

    Before: head → [10 | •]──→ [20 | •]──→ [30 | None]
    insert_at_index(2, 25)  →  index 2 par 25 daalo

    Step 1 - new node banao:
      new_node → [25 | None]

    Step 2 - (index-1) = 1 steps chalke, curr = node at index 1:
      [10 | •]──→ [20 | •]──→ [30 | None]
                    ↑
                   curr  (index 1)

    Step 3 - new_node.next = curr.next  (25 → 30):
      new_node → [25 | •]──→ [30 | None]

    Step 4 - curr.next = new_node  (20 → 25):
      [10 | •]──→ [20 | •]──→ [25 | •]──→ [30 | None]

    After: head → [10 | •]──→ [20 | •]──→ [25 | •]──→ [30 | None]

    NOTE: Step 3 pehle karo, Step 4 baad mein -
          warna [30] ka reference kho jaayega!
    """

    def insert_at_index(self, index, val):
        """O(n) - index se pehle wale node tak jao, wahan insert karo"""
        if index < 0 or index > self.size:
            print(f"Index {index} out of range (size={self.size})")
            return
        if index == 0:
            self.insert_at_head(val)
            return
        new_node = ListNode(val)
        curr = self.head
        for _ in range(index - 1):
            curr = curr.next
        new_node.next = curr.next   # Step 3 first
        curr.next = new_node        # Step 4 second
        self.size += 1

    # --------------------------------------------------------
    # DELETE AT HEAD  -  O(1)
    # --------------------------------------------------------

    """
    delete_at_head() - pehle node ko remove karo

    Before: head → [10 | •]──→ [20 | •]──→ [30 | None]

    Step 1 - head = head.next  (head ko aage shift karo):
      head → [20 | •]──→ [30 | None]
      [10] is now unreferenced → garbage collected

    After: head → [20 | •]──→ [30 | None]

    Why O(1)? - Sirf head pointer update kiya, koi traversal nahi.
    """

    def delete_at_head(self):
        """O(1) - head ko aage shift karo"""
        if not self.head:
            print("List is empty")
            return
        val = self.head.val
        self.head = self.head.next
        self.size -= 1
        return val

    # --------------------------------------------------------
    # DELETE AT TAIL  -  O(n)
    # --------------------------------------------------------

    """
    delete_at_tail() - aakhri node ko remove karo

    Before: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]

    Step 1 - second-last node tak traverse karo (curr.next.next == None):
      [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
                                  ↑
                                 curr  (curr.next.next is None → stop)

    Step 2 - curr.next = None  (30 ka link tod do):
      [10 | •]──→ [20 | •]──→ [30 | None]
      [40] is now unreferenced → garbage collected

    After: head → [10 | •]──→ [20 | •]──→ [30 | None]

    Why O(n)? - Second-last node tak traverse karna padta hai.
    """

    def delete_at_tail(self):
        """O(n) - second last node tak jao, uska next = None"""
        if not self.head:
            print("List is empty")
            return
        if not self.head.next:
            val = self.head.val
            self.head = None
            self.size -= 1
            return val
        curr = self.head
        while curr.next.next:
            curr = curr.next
        val = curr.next.val
        curr.next = None
        self.size -= 1
        return val

    # --------------------------------------------------------
    # DELETE BY VALUE  -  O(n)
    # --------------------------------------------------------

    """
    delete_by_value(val) - specific value wala node remove karo

    Before: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
    delete_by_value(20)

    Step 1 - traverse karo, target se pehle wale node par ruko:
      [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
        ↑
       curr  (curr.next.val == 20 → found)

    Step 2 - curr.next = curr.next.next  (20 ko skip karo):
      [10 | •]──→ [30 | •]──→ [40 | None]
      [20] is now unreferenced → garbage collected

    After: head → [10 | •]──→ [30 | •]──→ [40 | None]

    Edge case - deleting head:
      head.val == target → head = head.next  (same as delete_at_head)
    """

    def delete_by_value(self, val):
        """O(n) - value dhundo aur us node ko skip karo"""
        if not self.head:
            return False
        if self.head.val == val:
            self.head = self.head.next
            self.size -= 1
            return True
        curr = self.head
        while curr.next:
            if curr.next.val == val:
                curr.next = curr.next.next
                self.size -= 1
                return True
            curr = curr.next
        return False  # not found

    # --------------------------------------------------------
    # DELETE AT INDEX  -  O(n)
    # --------------------------------------------------------

    """
    delete_at_index(index) - index wala node remove karo

    Before: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
    delete_at_index(2)  →  index 2 (value 30) remove karo

    Step 1 - (index-1) = 1 steps chalke, curr = node at index 1:
      [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
                    ↑
                   curr  (index 1)

    Step 2 - curr.next = curr.next.next  (30 ko skip karo):
      [10 | •]──→ [20 | •]──→ [40 | None]
      [30] is now unreferenced → garbage collected

    After: head → [10 | •]──→ [20 | •]──→ [40 | None]
    """

    def delete_at_index(self, index):
        """O(n) - index wale node ko skip karo"""
        if index < 0 or index >= self.size:
            print(f"Index {index} out of range")
            return
        if index == 0:
            return self.delete_at_head()
        curr = self.head
        for _ in range(index - 1):
            curr = curr.next
        val = curr.next.val
        curr.next = curr.next.next
        self.size -= 1
        return val

    # --------------------------------------------------------
    # SEARCH  -  O(n)
    # --------------------------------------------------------

    """
    search(val) - value ka index dhundo

    Working on: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
    search(30):

      index=0  curr=[10]  10==30? No  → move
      index=1  curr=[20]  20==30? No  → move
      index=2  curr=[30]  30==30? YES → return 2

      [10]──→[20]──→[30]──→[40]
       0      1      2
                     ↑
                found! return 2

    search(99):
      Traverse all nodes - 99 nahi mila → return -1
    """

    def search(self, val):
        """O(n) - value ka index return karo, -1 if not found"""
        curr = self.head
        index = 0
        while curr:
            if curr.val == val:
                return index
            curr = curr.next
            index += 1
        return -1

    def contains(self, val):
        return self.search(val) != -1

    # --------------------------------------------------------
    # REVERSE  -  O(n)
    # --------------------------------------------------------

    """
    reverse() - list ko in-place reverse karo using 3 pointers

    Before: head → [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]

    3 pointers: prev, curr, nxt

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    Initial state:
      prev = None
      curr = head → [10]

      None  [10 | •]──→ [20 | •]──→ [30 | •]──→ [40 | None]
       ↑      ↑
      prev   curr

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    Iteration 1 - curr = [10]:
      nxt  = curr.next  →  [20]
      curr.next = prev  →  [10 | None]   (10 now points back to None)
      prev = curr       →  prev = [10]
      curr = nxt        →  curr = [20]

      None ←[10]  [20 | •]──→ [30 | •]──→ [40 | None]
              ↑     ↑
             prev  curr

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    Iteration 2 - curr = [20]:
      nxt  = [30]
      curr.next = prev  →  [20 | •]──→ [10]
      prev = [20],  curr = [30]

      None ←[10]←[20]  [30 | •]──→ [40 | None]
                  ↑      ↑
                 prev   curr

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    Iteration 3 - curr = [30]:
      nxt  = [40]
      curr.next = prev  →  [30 | •]──→ [20]
      prev = [30],  curr = [40]

      None ←[10]←[20]←[30]  [40 | None]
                        ↑      ↑
                       prev   curr

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    Iteration 4 - curr = [40]:
      nxt  = None
      curr.next = prev  →  [40 | •]──→ [30]
      prev = [40],  curr = None

      None ←[10]←[20]←[30]←[40]
                              ↑
                             prev

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    curr = None → loop ends
    head = prev  →  head = [40]

    After: head → [40 | •]──→ [30 | •]──→ [20 | •]──→ [10 | None]
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """

    def reverse(self):
        """O(n) - prev/curr/next pointers se in-place reverse"""
        prev = None
        curr = self.head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.head = prev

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
sll = SinglyLinkedList()
sll.insert_at_tail(20)
sll.insert_at_tail(30)
sll.insert_at_tail(40)
sll.insert_at_head(10)
sll.display()                          # 10 → 20 → 30 → 40 → None

sll.insert_at_index(2, 25)
sll.display()                          # 10 → 20 → 25 → 30 → 40 → None
print("Size:", sll.length())           # 5

print("\n--- Delete Operations ---")
sll.delete_at_head()
sll.display()                          # 20 → 25 → 30 → 40 → None

sll.delete_at_tail()
sll.display()                          # 20 → 25 → 30 → None

sll.delete_by_value(25)
sll.display()                          # 20 → 30 → None

sll.delete_at_index(1)
sll.display()                          # 20 → None

print("\n--- Search Operations ---")
sll = SinglyLinkedList()
for v in [10, 20, 30, 40, 50]:
    sll.insert_at_tail(v)
sll.display()

print("Search 30:", sll.search(30))    # 2
print("Search 99:", sll.search(99))    # -1
print("Contains 40:", sll.contains(40))  # True
print("Contains 99:", sll.contains(99))  # False

print("\n--- Reverse ---")
sll.display()                          # 10 → 20 → 30 → 40 → 50 → None
sll.reverse()
sll.display()                          # 50 → 40 → 30 → 20 → 10 → None


# ============================================================
# PRACTICE QUESTIONS
# ============================================================

"""
Is file mein jo operations cover kiye - unpe based questions.
Khud try karo pehle, phir solution dekho.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1. Insert at head
    Input:  2 → 3 → 4 → None,  insert 1
    Output: 1 → 2 → 3 → 4 → None

Q2. Insert at tail
    Input:  1 → 2 → 3 → None,  insert 4
    Output: 1 → 2 → 3 → 4 → None

Q3. Insert at a given index
    Input:  1 → 2 → 4 → None,  index=2, val=3
    Output: 1 → 2 → 3 → 4 → None

Q4. Delete the head node
    Input:  10 → 20 → 30 → None
    Output: 20 → 30 → None

Q5. Delete the tail node
    Input:  10 → 20 → 30 → None
    Output: 10 → 20 → None

Q6. Delete a node by value
    Input:  1 → 2 → 3 → 4 → None,  val=3
    Output: 1 → 2 → 4 → None

    Edge case: val=1 (head)
    Output: 2 → 3 → 4 → None

Q7. Delete node at a given index
    Input:  10 → 20 → 30 → 40 → None,  index=2
    Output: 10 → 20 → 40 → None

Q8. Reverse the linked list
    Input:  1 → 2 → 3 → 4 → 5 → None
    Output: 5 → 4 → 3 → 2 → 1 → None

Q9. Search and return index
    Input:  10 → 20 → 30 → 40 → None,  val=30
    Output: 2

    Input:  10 → 20 → 30 → None,  val=99
    Output: -1

Q10. Delete all occurrences of a value
     Input:  1 → 2 → 2 → 3 → 2 → None,  val=2
     Output: 1 → 3 → None

     Hint: delete_by_value ek baar mein sirf pehla occurrence
           delete karta hai - loop mein call karo.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
