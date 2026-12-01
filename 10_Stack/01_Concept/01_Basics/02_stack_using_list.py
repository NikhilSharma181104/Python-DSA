"""
Stack Using List — Full Class Implementation
Array-based (Python list) stack

Time: O(1) all operations
Space: O(n)
"""

# ============================================
# STACK CLASS (ARRAY-BASED)
# ============================================

class Stack:
    """
    Array-based stack using Python list.
    List ka last element = top of stack.

    Internal:  [bottom, ..., top]
    Push → append to end
    Pop  → remove from end
    Peek → read last element
    """

    def __init__(self):
        self._data = []   # internal list

    # ----------------------------------------
    # PUSH
    # ----------------------------------------

    def push(self, val):
        """
        Top pe element daalo.
        Time: O(1) amortized
        """
        self._data.append(val)

    # ----------------------------------------
    # POP
    # ----------------------------------------

    def pop(self):
        """
        Top element remove karke return karo.
        Empty stack pe pop → IndexError raise karo.
        Time: O(1)
        """
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop()

    # ----------------------------------------
    # PEEK
    # ----------------------------------------

    def peek(self):
        """
        Top element return karo (remove nahi karo).
        Empty stack pe peek → IndexError raise karo.
        Time: O(1)
        """
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data[-1]

    # ----------------------------------------
    # IS EMPTY
    # ----------------------------------------

    def is_empty(self):
        """Stack khaali hai? Time: O(1)"""
        return len(self._data) == 0

    # ----------------------------------------
    # SIZE
    # ----------------------------------------

    def size(self):
        """Total elements. Time: O(1)"""
        return len(self._data)

    # ----------------------------------------
    # DISPLAY
    # ----------------------------------------

    def __repr__(self):
        if self.is_empty():
            return "Stack: [] (empty)"
        items = self._data.copy()
        items[-1] = f"{items[-1]} ← top"
        return f"Stack (bottom→top): {items}"

    def display(self):
        """Vertical format mein print karo"""
        if self.is_empty():
            print("Stack: [empty]")
            return
        print("Stack:")
        for i in range(len(self._data) - 1, -1, -1):
            marker = " ← top" if i == len(self._data) - 1 else ""
            print(f"  │ {self._data[i]}{marker}")
        print("  └────")


# ============================================
# TESTS
# ============================================

print("--- Stack Operations ---")
s = Stack()
print("Empty?", s.is_empty())   # True

s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.display()
print(s)
# Stack:
#   │ 40 ← top
#   │ 30
#   │ 20
#   │ 10
#   └────

print("\nPeek:", s.peek())       # 40
print("Size:", s.size())         # 4
print("Pop:", s.pop())           # 40
print("Pop:", s.pop())           # 30
print("Size after 2 pops:", s.size())  # 2
s.display()

print("\n--- Edge Cases ---")
s2 = Stack()
try:
    s2.pop()
except IndexError as e:
    print("Pop empty stack →", e)

try:
    s2.peek()
except IndexError as e:
    print("Peek empty stack →", e)


# ============================================
# STACK APPLICATIONS BUILT ON THIS CLASS
# ============================================

print("\n--- Application: Reverse a List ---")

def reverse_using_stack(arr):
    s = Stack()
    for x in arr:
        s.push(x)
    result = []
    while not s.is_empty():
        result.append(s.pop())
    return result

print(reverse_using_stack([1, 2, 3, 4, 5]))   # [5, 4, 3, 2, 1]


print("\n--- Application: Check Balanced Brackets ---")

def is_balanced(s_str):
    s = Stack()
    mapping = {')': '(', ']': '[', '}': '{'}
    for ch in s_str:
        if ch in '([{':
            s.push(ch)
        elif ch in ')]}':
            if s.is_empty() or s.peek() != mapping[ch]:
                return False
            s.pop()
    return s.is_empty()

print("'(())' →", is_balanced("(())"))       # True
print("'({[]})' →", is_balanced("({[]})"))   # True
print("'([)]' →", is_balanced("([)]"))       # False
print("'{{' →", is_balanced("{{"))           # False
