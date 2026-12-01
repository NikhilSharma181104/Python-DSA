"""
Stack Using Linked List — Class Implementation
LL-based stack — top = head of linked list

Time: O(1) all operations, no amortized cost
Space: O(n)

Why LL-based?
  - No resizing needed (unlike dynamic array)
  - True O(1) push/pop (array has amortized O(1))
  - Trade-off: more memory per element (pointer overhead)
"""

# ============================================
# NODE CLASS
# ============================================

class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# ============================================
# STACK CLASS (LL-BASED)
# ============================================

class StackLL:
    """
    Linked list based stack.
    Head of LL = top of stack.

    Push: new node head ke aage insert karo
    Pop: head node remove karo

    Visual:
      top → [30] → [20] → [10] → None
               head
    """

    def __init__(self):
        self._top = None   # head node = top of stack
        self._size = 0

    # ----------------------------------------
    # PUSH
    # ----------------------------------------

    def push(self, val):
        """
        New node ko head (top) pe insert karo.
        Time: O(1) — no resizing ever
        """
        new_node = Node(val, self._top)  # new_node → old top
        self._top = new_node             # top = new_node
        self._size += 1

    # ----------------------------------------
    # POP
    # ----------------------------------------

    def pop(self):
        """
        Head (top) node remove karke value return karo.
        Time: O(1)
        """
        if self.is_empty():
            raise IndexError("pop from empty stack")
        val = self._top.val
        self._top = self._top.next   # top ko aage shift karo
        self._size -= 1
        return val

    # ----------------------------------------
    # PEEK
    # ----------------------------------------

    def peek(self):
        """
        Top element return karo (remove nahi karo).
        Time: O(1)
        """
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._top.val

    # ----------------------------------------
    # IS EMPTY
    # ----------------------------------------

    def is_empty(self):
        return self._top is None

    # ----------------------------------------
    # SIZE
    # ----------------------------------------

    def size(self):
        return self._size

    # ----------------------------------------
    # DISPLAY
    # ----------------------------------------

    def display(self):
        """Top se bottom tak print karo"""
        if self.is_empty():
            print("Stack: [empty]")
            return
        print("Stack (top → bottom):")
        curr = self._top
        first = True
        while curr:
            marker = " ← top" if first else ""
            print(f"  {curr.val}{marker}")
            curr = curr.next
            first = False
        print("  (bottom)")


# ============================================
# COMPARISON: List vs LL Stack
# ============================================

"""
                List-based          LL-based
Push            O(1) amortized      O(1) guaranteed
Pop             O(1)                O(1)
Peek            O(1)                O(1)
Memory          Contiguous block    Scattered nodes
Overhead        Low                 Pointer per node
Resize needed   Yes (rarely)        Never
Cache friendly  ✅ Yes              ❌ No

For most DSA problems → List-based is preferred.
LL-based is useful when:
  - True O(1) guarantee needed
  - Memory is very fragmented
"""


# ============================================
# TESTS
# ============================================

print("--- LL Stack Operations ---")
s = StackLL()
print("Empty?", s.is_empty())   # True

s.push(10)
s.push(20)
s.push(30)
s.display()
# Stack (top → bottom):
#   30 ← top
#   20
#   10
#   (bottom)

print("\nPeek:", s.peek())      # 30
print("Pop:", s.pop())          # 30
print("Pop:", s.pop())          # 20
s.display()
# Stack (top → bottom):
#   10 ← top
#   (bottom)
print("Size:", s.size())        # 1

print("\n--- Edge Cases ---")
s2 = StackLL()
try:
    s2.pop()
except IndexError as e:
    print("Pop empty →", e)


# ============================================
# SAME INTERFACE AS LIST STACK
# ============================================

print("\n--- Same API as list-based Stack ---")

# Both stacks have identical interface
list_stack = []   # Python list stack
ll_stack = StackLL()

for val in [5, 10, 15, 20]:
    list_stack.append(val)  # push
    ll_stack.push(val)

print("List stack top:", list_stack[-1])   # 20
print("LL stack top:  ", ll_stack.peek())  # 20

print("List stack pop:", list_stack.pop()) # 20
print("LL stack pop:  ", ll_stack.pop())   # 20

print("List stack size:", len(list_stack)) # 3
print("LL stack size:  ", ll_stack.size()) # 3
