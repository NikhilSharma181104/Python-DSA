# Variable-Size Sliding Window

An overview of variable-size sliding window techniques, explaining when, why, and how the window boundaries change dynamically.

---

## 1. What is a Variable-Size Sliding Window?

In a **fixed-size** sliding window, the size $k$ is hardcoded and never changes. 

In a **variable-size** sliding window:
- The window length is **not fixed**.
- The window **stretches and compresses** like an accordion based on whether the elements currently inside satisfy a specific constraint (e.g., sum $\ge \text{target}$, at most $k$ zeros, all unique characters, etc.).
- The objective is almost always to find either:
  1. The **shortest / minimum** window that satisfies a condition.
  2. The **longest / maximum** window that satisfies a condition.

---

## 2. The Two Sub-Strategies

This directory is divided into two distinct subfolders based on how the window state is managed:

![Variable-Size Sliding Window](../assets/variable_size_sliding_window.jpg)

### 1. [01_Expand_Shrink](./01_Expand_Shrink/Expand_Shrink.md)
* **Mechanism:** Two pointers (`left`, `right`) tracking the window boundary with simple variables (counters, running sum).
* **When to use:** When adding an element always moves the condition in one direction, and removing an element moves it in the opposite direction.
* **Space Complexity:** $O(1)$ auxiliary space.
* **Included Problems:**
  - [01_minimum_size_subarray_sum.py](./01_Expand_Shrink/01_minimum_size_subarray_sum.py) — LeetCode 209 (Medium)
  - [02_longest_subarray_ones.py](./01_Expand_Shrink/02_longest_subarray_ones.py) — LeetCode 1004 (Medium)

### 2. [02_Monotonic_Window](./02_Monotonic_Window/Monotonic_Window.md)
* **Mechanism:** Two pointers coupled with a **Monotonic Deque** (`collections.deque`) or Prefix Sum array.
* **When to use:**
  - When you need to retrieve the **maximum or minimum element** within a window in $O(1)$ time.
  - When the array contains **negative numbers**, which breaks the monotonicity of running sums.
* **Space Complexity:** $O(k)$ to $O(n)$ auxiliary space.
* **Included Problems:**
  - [01_sliding_window_maximum.py](./02_Monotonic_Window/01_sliding_window_maximum.py) — LeetCode 239 (Hard)
  - [02_shortest_subarray_sum_k.py](./02_Monotonic_Window/02_shortest_subarray_sum_k.py) — LeetCode 862 (Hard)

---

## 3. How to Choose the Right Strategy

![Sliding Window Approach - Decision Guide](../assets/decision_guide.jpg)

---

## 4. Subfolder Documentation Links

For full code explanations, diagrams, step-by-step walkthroughs, and complexity analyses, explore:

- 📘 [Expand & Shrink Guide](./01_Expand_Shrink/Expand_Shrink.md)
- 📕 [Monotonic Window Guide](./02_Monotonic_Window/Monotonic_Window.md)
