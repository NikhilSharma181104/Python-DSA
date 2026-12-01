"""
Circular Buffer (Ring Buffer)
Producer-consumer simulation.

Producer data produce karta hai, Consumer consume karta hai.
Buffer overflow: buffer full → oldest data overwrite (or block).

Time: O(1) all operations, Space: O(capacity)
"""

# ============================================
# OVERWRITING CIRCULAR BUFFER
# ============================================

class CircularBuffer:
    """
    Jab buffer full ho → oldest element overwrite karo.
    Streaming data ke liye useful — last k values rakhna.
    """

    def __init__(self, capacity):
        self.capacity = capacity
        self.buffer = [None] * capacity
        self.head = 0    # read position (oldest)
        self.tail = 0    # write position
        self.full = False

    def write(self, data):
        """Data write karo. Agar full → oldest overwrite."""
        self.buffer[self.tail] = data
        if self.full:
            self.head = (self.head + 1) % self.capacity   # oldest skip
        self.tail = (self.tail + 1) % self.capacity
        self.full = (self.tail == self.head)

    def read(self):
        """Oldest data padhke remove karo."""
        if self.is_empty():
            return None
        data = self.buffer[self.head]
        self.buffer[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self.full = False
        return data

    def is_empty(self):
        return not self.full and self.head == self.tail

    def is_full(self):
        return self.full

    def size(self):
        if self.full:
            return self.capacity
        return (self.tail - self.head) % self.capacity

    def display(self):
        items = []
        idx = self.head
        for _ in range(self.size()):
            items.append(self.buffer[idx])
            idx = (idx + 1) % self.capacity
        print(f"  Buffer: {items} (size={self.size()}, full={self.full})")
        print(f"  Raw: {self.buffer}, head={self.head}, tail={self.tail}")


# ============================================
# TESTS
# ============================================

print("--- Circular Buffer (overwrite when full) ---")
cb = CircularBuffer(3)

for val in [1, 2, 3]:
    cb.write(val)
    cb.display()

print("Buffer full, writing 4 (overwrites 1):")
cb.write(4)
cb.display()

print("Buffer full, writing 5 (overwrites 2):")
cb.write(5)
cb.display()

print("\nReading:", cb.read())  # 3
print("Reading:", cb.read())   # 4
cb.display()

print("\n--- Producer-Consumer Simulation ---")
import random
random.seed(42)

buf = CircularBuffer(4)
log = []

# Producer produces 8 items, consumer consumes between each
for i in range(1, 9):
    buf.write(i)
    log.append(f"produce({i})")
    if i % 2 == 0:   # consumer reads every 2 produces
        val = buf.read()
        log.append(f"consume()={val}")

print("Events:", " → ".join(log))
print("Remaining:", end=" "); buf.display()
