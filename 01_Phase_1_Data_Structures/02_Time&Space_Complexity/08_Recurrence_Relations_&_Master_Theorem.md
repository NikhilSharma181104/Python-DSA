# Recurrence Relations, Master Theorem & Akra-Bazzi Method (रिकरेंस रिलेशंस, मास्टर थ्योरम और अकरा-बाज़ी)

## Introduction (परिचय)

Jab hum recursive algorithms (jaise Merge Sort, Binary Search, Quick Sort) likhte hain, toh unka time complexity normal loops ki tarah direct count karna aasan nahi hota.

Recursive algorithms ka time complexity nikalne ke liye hum **Recurrence Relations** ka use karte hain!

> **Recurrence Relation kya hai?**  
> Ek aisi mathematical equation jo ek function ko uske chhote inputs ke terms mein define karti hai.
> 
> Example:  
> $T(n) = 2T(n/2) + O(n)$ (Merge Sort)  
> Matlab: $n$ size ki problem solve karne ke liye, do $n/2$ size ki sub-problems solve karni padengi, aur unhe merge karne ke liye $O(n)$ work lagega.

---

## The 4 Methods to Solve Recurrence Relations

```
                  Methods to Solve Recurrence Relations
                                    │
       ┌──────────────────┬─────────┴─────────┬──────────────────┐
       ▼                  ▼                   ▼                  ▼
1. Recursion Tree    2. Substitution     3. Master Theorem   4. Akra-Bazzi
   (Visual & Intuitive) (Induction Proof) (Quick Formula)     (Universal Power)
```

1. **Recursion Tree Method** (Visual approach) 🌳
2. **Substitution / Guess Method** (Mathematical induction & formal proof) ✍️
3. **Master Theorem** (Quick formula for Divide & Conquer) ⚡
4. **Akra-Bazzi Method** (The universal & most powerful formula) 🚀

---

## 1. Recursion Tree Method 🌳

Is method mein hum recursive calls ko ek tree ke roop mein draw karte hain, har level ka work calculate karte hain, aur sabhi levels ke work ko add kar dete hain.

### Example: Merge Sort
$$T(n) = 2T(n/2) + cn$$

```
Level 0:                    cn                          = cn
                          /    \
Level 1:             c(n/2)     c(n/2)                  = 2 * (cn/2) = cn
                     /   \       /   \
Level 2:          c(n/4) c(n/4) c(n/4) c(n/4)           = 4 * (cn/4) = cn
                    ...    ...    ...    ...
Level k (leaves):   c      c      c  ...   c            = 2^k * c    = cn
```

### Calculation Steps:
1. **Work at Level 0:** $cn$
2. **Work at Level 1:** $2 \times c(n/2) = cn$
3. **Work at Level 2:** $4 \times c(n/4) = cn$
4. **Work at Level $i$:** $2^i \times c(n/2^i) = cn$
5. **Tree ki total height:**  
   Problem size har step par half ho rahi hai: $n \to n/2 \to n/4 \to \dots \to 1$  
   $\frac{n}{2^k} = 1 \implies 2^k = n \implies k = \log_2 n$  
   Total levels $= \log_2 n + 1$
6. **Total Time Complexity:**  
   $$\text{Total Work} = \sum_{i=0}^{\log_2 n} (\text{Work at Level } i) = cn \times (\log_2 n + 1) = \mathbf{\Theta(n \log n)}$$

---

### Example 2 (Leaves Dominate): $T(n) = 4T(n/2) + cn$
Yahan har level par sub-problems 4 guna badh rahe hain, jabki size half ho raha hai:

```
Level 0:               cn                               = cn
                   /  |  |  \
Level 1:      c(n/2) ... (4 nodes)                      = 4 * c(n/2) = 2cn
Level 2:      c(n/4) ... (16 nodes)                     = 16 * c(n/4) = 4cn
...
Level i:      4^i nodes, each c(n/2^i)                  = 2^i * cn
Level log2(n): 4^(log2 n) = n^2 leaves, each c          = c * n^2
```

- **Total Work:**
  $$\text{Total} = cn \left(1 + 2 + 4 + \dots + 2^{\log_2 n - 1}\right) + \Theta(n^2)$$
  Geometric series mein **last term (leaves)** dominate karti hai:
  $$\sum_{i=0}^{\log_2 n - 1} 2^i = 2^{\log_2 n} - 1 = n - 1$$
  $$\text{Total Work} = cn(n - 1) + \Theta(n^2) = \mathbf{\Theta(n^2)}$$

---

### Example 3 (Root Dominates): $T(n) = 2T(n/2) + cn^2$
```
Level 0:               cn^2                             = cn^2
                     /      \
Level 1:       c(n/2)^2    c(n/2)^2                     = 2 * c(n^2/4) = (1/2)cn^2
Level 2:     4 nodes, each c(n/4)^2                     = 4 * c(n^2/16) = (1/4)cn^2
...
```

- **Total Work:**
  $$\text{Total} = cn^2 \left(1 + \frac{1}{2} + \frac{1}{4} + \dots \right)$$
  Decreasing geometric series ($\sum_{i=0}^{\infty} (1/2)^i = 2$) mein **first term (root)** dominate karti hai:
  $$\text{Total Work} \le 2cn^2 \implies \mathbf{\Theta(n^2)}$$

---

## 2. Substitution / Guess Method (Mathematical Induction) ✍️

Substitution method do steps mein kaam karta hai:
1. **Step 1: Guess the solution form** (using intuition or recursion tree).
2. **Step 2: Use Mathematical Induction** to find the constants $c$ and verify that the solution holds for all $n \ge n_0$.

---

### Worked Example 1: Merge Sort
$$T(n) = 2T(\lfloor n/2 \rfloor) + n$$

1. **Guess:** $T(n) \le c n \log_2 n$ for some constant $c > 0$.
2. **Induction Hypothesis:** Assume this holds for all $m < n$. Specifically:
   $$T(\lfloor n/2 \rfloor) \le c \lfloor n/2 \rfloor \log_2 (\lfloor n/2 \rfloor) \le c \frac{n}{2} \log_2\left(\frac{n}{2}\right)$$
3. **Inductive Step:**
   $$T(n) \le 2 \left( c \frac{n}{2} \log_2\left(\frac{n}{2}\right) \right) + n$$
   $$T(n) \le c n (\log_2 n - \log_2 2) + n = c n \log_2 n - c n + n$$
   $$T(n) \le c n \log_2 n - (c - 1)n$$
   Hume prove karna hai ki $T(n) \le c n \log_2 n$. Ye tab sach hoga jab:
   $$-(c - 1)n \le 0 \implies c - 1 \ge 0 \implies \mathbf{c \ge 1}$$
4. **Base Case:** Pick $n_0 = 2$. Choose $c \ge 1$ such that $T(2) \le c (2 \log_2 2) = 2c$.  
   Proof successful! $\implies \mathbf{T(n) = O(n \log n)}$.

---

### 💡 The Crucial "Subtracting Lower-Order Term" Trick
Kabhi kabhi direct induction constant ki wajah se fail ho jati hai.

**Problem:** Solve $T(n) = 2T(n/2) + 1$.  
Agar hum guess karein $T(n) \le cn$:
$$T(n) \le 2(c \cdot n/2) + 1 = cn + 1 \not\le cn \quad \text{❌ (FAILED! Extra +1 bacha reh gaya)}$$

**The Fix:** Guess mein ek **lower-order term subtract karo**:
$$\text{Guess: } T(n) \le cn - d \quad (\text{where } d > 0)$$
Inductive step:
$$T(n) \le 2\left(c \frac{n}{2} - d\right) + 1 = cn - 2d + 1$$
Hume chahiye $cn - 2d + 1 \le cn - d$:
$$-2d + 1 \le -d \implies \mathbf{d \ge 1}$$
Proof easily pass ho gaya! $\implies \mathbf{T(n) = O(n)}$.

---

### Worked Example 2: Polynomial Root-Dominated Recurrence
$$T(n) = 2T(\lfloor n/2 \rfloor) + n^2$$

1. **Guess:** $T(n) \le cn^2$ for some constant $c > 0$.
2. **Induction Hypothesis:** Assume $T(m) \le cm^2$ for all $m < n$.
3. **Inductive Step:**
   $$T(n) \le 2c\left(\frac{n}{2}\right)^2 + n^2 = \frac{c}{2}n^2 + n^2 = \left(\frac{c}{2} + 1\right)n^2$$
   Hume chahiye $\left(\frac{c}{2} + 1\right)n^2 \le cn^2$:
   $$\frac{c}{2} + 1 \le c \implies \mathbf{c \ge 2}$$
4. **Base Case:** Choose $c \ge 2$ large enough for $n_0 = 1$.  
   Proof successful! $\implies \mathbf{T(n) = O(n^2)}$.

---

### Worked Example 3: Change of Variables Trick (Square-Root Split) 💡
$$T(n) = 2T(\sqrt{n}) + \log_2 n$$
*(Master Theorem direct nahi lag sakta kyunki $\sqrt{n}$ divide nahi ho raha — variable change karo!)*

1. **Substitute $n = 2^m$** (so $m = \log_2 n$, aur $\sqrt{n} = 2^{m/2}$):
   $$T(2^m) = 2T(2^{m/2}) + m$$
2. **Rename $S(m) = T(2^m)$:**
   $$S(m) = 2S(m/2) + m$$
3. **Solve for $S(m)$** (same as Merge Sort):
   $$S(m) = \Theta(m \log m)$$
4. **Substitute back $m = \log_2 n$:**
   $$T(n) = \mathbf{\Theta(\log n \cdot \log \log n)}$$

---

## 3. Master Theorem (मास्टर थ्योरम) ⚡

Master Theorem Divide-and-Conquer algorithms ke recurrence relations ko direct solve karne ka shortcut formula hai.

### Standard Form:
$$T(n) = a T\left(\frac{n}{b}\right) + f(n)$$

Jahan:
- $n$ = Input size
- $a \ge 1$ = Sub-problems ki sankhya (number of recursive calls)
- $b > 1$ = Sub-problem ka division factor (input kitne guna chhota ho raha hai)
- $f(n)$ = Divide aur combine karne ka cost (non-recursive work)

---

### The 3 Standard Cases of Master Theorem

Hum compare karte hain **$f(n)$** ko **$n^{\log_b a}$** se (jahan $n^{\log_b a}$ tree ke leaves ka count hai):

| Case | Condition | Intuition | Time Complexity |
| :--- | :--- | :--- | :--- |
| **Case 1: Leaves Dominate** | $f(n) = O(n^{\log_b a - \epsilon})$ for $\epsilon > 0$ | Tree ke bottom (leaves) par zyada kaam ho raha hai | $T(n) = \mathbf{\Theta(n^{\log_b a})}$ |
| **Case 2: Balanced Work** | $f(n) = \Theta(n^{\log_b a} \log^k n)$ where $k \ge 0$ | Har level par lagbhag barabar kaam ho raha hai | $T(n) = \mathbf{\Theta(n^{\log_b a} \log^{k+1} n)}$ |
| **Case 3: Root Dominates** | $f(n) = \Omega(n^{\log_b a + \epsilon})$ for $\epsilon > 0$ & regularity* | Top root node par sabse zyada kaam ho raha hai | $T(n) = \mathbf{\Theta(f(n))}$ |

*\*Regularity condition for Case 3: $a f(n/b) \le c f(n)$ for some constant $c < 1$ and all large $n$.*

---

### 🚀 Master Theorem Extended (When $k < 0$ in Case 2)

Standard textbooks sirf $k \ge 0$ cover karti hain. Lekin agar logarithmic power negative ho ($k < 0$), tab:

$$f(n) = \Theta(n^{\log_b a} \log^k n)$$

| Condition on $k$ | Resulting Time Complexity | Example Recurrence |
| :--- | :--- | :--- |
| **$k > -1$** | $T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$ | $T(n) = 2T(n/2) + n \implies \Theta(n \log n)$ |
| **$k = -1$** | $T(n) = \mathbf{\Theta(n^{\log_b a} \log \log n)}$ | $T(n) = 2T(n/2) + \frac{n}{\log n} \implies \mathbf{\Theta(n \log \log n)}$ |
| **$k < -1$** | $T(n) = \mathbf{\Theta(n^{\log_b a})}$ | $T(n) = 2T(n/2) + \frac{n}{\log^2 n} \implies \mathbf{\Theta(n)}$ |

---

### 🔢 How to Calculate $k$ in Case 2? ($k$ kaise nikalte hain?)

Case 2 mein **$k$** ka matlab hota hai **$\log n$ ki power (exponent)** jab hum $f(n)$ ko $n^{\log_b a} \log^k n$ ki form mein likhte hain:

$$f(n) = \Theta\left(n^{\log_b a} \cdot \log^k n\right)$$

**Steps to find $k$:**
1. Pehle **$n^{\log_b a}$** calculate karo.
2. Ab $f(n)$ ko $n^{\log_b a}$ se divide karke (ya match karke) dekho ki $\log n$ ki power kya bachti hai:
   $$\frac{f(n)}{n^{\log_b a}} = \Theta(\log^k n)$$
3. Jo power $\log n$ par aaye, wahi **$k$** hai!  
   *(Agar koi $\log n$ term na ho, toh $\log^0 n = 1$ hota hai, isliye **$k = 0$** hoga.)*

| Recurrence | $n^{\log_b a}$ | Rewrite $f(n)$ as $n^{\log_b a} \log^k n$ | Value of $k$ | Final Complexity |
| :--- | :--- | :--- | :--- | :--- |
| $T(n) = 2T(n/2) + n$ | $n$ | $n \cdot \log^0 n$ | **$k = 0$** | $\Theta(n \log n)$ |
| $T(n) = 2T(n/2) + n \log n$ | $n$ | $n \cdot \log^1 n$ | **$k = 1$** | $\Theta(n \log^2 n)$ |
| $T(n) = 2T(n/2) + n \log^3 n$ | $n$ | $n \cdot \log^3 n$ | **$k = 3$** | $\Theta(n \log^4 n)$ |
| $T(n) = T(n/2) + 1$ | $1$ | $1 \cdot \log^0 n$ | **$k = 0$** | $\Theta(\log n)$ |
| $T(n) = 2T(n/2) + \frac{n}{\log n}$ | $n$ | $n \cdot \log^{-1} n$ | **$k = -1$** | $\Theta(n \log \log n)$ |
| $T(n) = 2T(n/2) + \frac{n}{\log^2 n}$ | $n$ | $n \cdot \log^{-2} n$ | **$k = -2$** | $\Theta(n)$ *(since $k < -1$)* |

> **Note (Other Textbook Notation):** Kuch books/lectures mein Master Theorem ko $f(n) = \Theta(n^k \log^p n)$ ki form mein likha jata hai. Wahan **$k$**, $n$ ki power hoti hai (jise $\log_b a$ se compare karte hain) aur **$p$**, $\log n$ ki power hoti hai. Is note mein standard CLRS notation use hui hai jahan **$k$** $\log n$ ki power hai.

---

### Master Theorem Solved Examples

#### Example 1: Binary Search
$$T(n) = T(n/2) + O(1)$$
- $a = 1, b = 2, f(n) = O(1) = n^0$
- $n^{\log_b a} = n^{\log_2 1} = n^0 = 1$
- Since $f(n) = \Theta(n^{\log_b a}) = \Theta(1)$, applies **Case 2** ($k = 0$):
- **Result:** $T(n) = \Theta(1 \cdot \log^{0+1} n) = \mathbf{\Theta(\log n)}$

#### Example 2: Merge Sort
$$T(n) = 2T(n/2) + O(n)$$
- $a = 2, b = 2, f(n) = O(n) = n^1$
- $n^{\log_b a} = n^{\log_2 2} = n^1 = n$
- Since $f(n) = \Theta(n^{\log_b a}) = \Theta(n)$, applies **Case 2** ($k = 0$):
- **Result:** $T(n) = \mathbf{\Theta(n \log n)}$

#### Example 3: Strassen's Matrix Multiplication
$$T(n) = 7T(n/2) + O(n^2)$$
- $a = 7, b = 2, f(n) = n^2$
- $n^{\log_b a} = n^{\log_2 7} \approx n^{2.807}$
- Compare: $n^2$ vs $n^{2.807}$. Leaves dominate! ($2 < 2.807 \implies$ **Case 1** with $\epsilon \approx 0.807$):
- **Result:** $T(n) = \mathbf{\Theta(n^{\log_2 7})} \approx \mathbf{\Theta(n^{2.81})}$

---

### Master Theorem for Decreasing/Subtracting Recurrences 📉

Agar problem divide hone ke bajaye subtract ho rahi ho:
$$T(n) = a T(n - b) + f(n)$$

| Case | Condition | Time Complexity | Real-World Example |
| :--- | :--- | :--- | :--- |
| **Case 1** | $a = 1$ | $T(n) = O(n \cdot f(n))$ | $T(n) = T(n-1) + 1 \implies O(n)$ (Linear search) |
| **Case 2** | $a > 1$ | $T(n) = O(a^{n/b} \cdot f(n))$ | $T(n) = 2T(n-1) + 1 \implies O(2^n)$ (Tower of Hanoi) |
| **Case 3** | $a < 1$ | $T(n) = O(f(n))$ | Rarely occurs in algorithms |

---

### Limitations of Master Theorem (Master Theorem kab fail hota hai?) ⚠️

1. **$a$ must be constant:** Agar $a$ constant na ho (e.g., $T(n) = 2^n T(n/2) + n$), Master Theorem fail!
2. **$a < 1$ nahi chalega:** Sub-problems $\ge 1$ honi chahiye.
3. **Sub-problem sizes unequal hon:** Jaise $T(n) = T(n/3) + T(2n/3) + n$ (Master Theorem cannot solve this!).
4. **$f(n)$ is not polynomial:** Jaise $f(n) = 2^n$ ya $f(n) = n!$ ya $f(n) = \sin(n)$.
5. **Non-polynomial gap:** Jab $f(n) = \frac{n}{\log n}$, yahan gap polynomial ($\epsilon$) nahi balki logarithmic hai.

> **Solution for these limitations?**  
> 👉 **Akra-Bazzi Method!** (The universal & most powerful formula).

---

## 4. Akra-Bazzi Method (The Universal Method) 🚀

Akra-Bazzi method (Mohamad Akra & Louay Bazzi, 1998) Master Theorem ka generalized version hai. Ye unequal sub-problems, non-polynomial gaps, aur ceiling/floor rounding ko bhi aaram se handle karta hai!

### Complete Mathematical Form (With Perturbations):
$$T(x) = \sum_{i=1}^{k} a_i T(b_i x + h_i(x)) + g(x)$$

Jahan:
1. $a_i > 0$ (coefficients / number of subproblems).
2. $0 < b_i < 1$ (fractions, e.g., $b_i = 1/2, 1/3, 2/3$).
3. **$h_i(x)$ = Small Perturbation Function:**  
   Shart: $|h_i(x)| = O\left(\frac{x}{\log^2 x}\right)$.  
   **Game-Changer Insight:** Iska matlab hai ki **floors ($\lfloor x/2 \rfloor$), ceilings ($\lceil x/2 \rceil$), ya chhote constant shifts ($+5, -3$) complexity par koi farq nahi daalte!** Aap unhe direct $b_i x$ likh kar solve kar sakte hain.
4. **$g(x)$ = Non-recursive work function:** Satisfies polynomial growth condition ($|g'(x)| \le c x^m$).

---

### The Akra-Bazzi Master Formula:

$$T(x) = \Theta\left( x^p \left( 1 + \int_{x_0}^{x} \frac{g(u)}{u^{p+1}} \, du \right) \right)$$

*(Lower bound $x_0 \ge 1$ ek aisa constant point hota hai jahan $g(u)$ well-defined ho, e.g., $x_0 = 2$ if $g(u)$ contains $\log u$).*

---

### 🔍 Proof: Why $p$ is Always Unique & Always Exists
Characteristic equation hoti hai:
$$\sum_{i=1}^{k} a_i (b_i)^p = 1$$

Maan lo function $H(p) = \sum_{i=1}^{k} a_i (b_i)^p$:
- Har $0 < b_i < 1$ ke liye:
  - As $p \to -\infty$, $b_i^p \to +\infty$
  - As $p \to +\infty$, $b_i^p \to 0$
- Kyunki $a_i > 0$, $H(p)$ **strictly decreasing** function hai!
- By the **Intermediate Value Theorem**, $H(p) = 1$ ka **poore universe mein sirf aur sirf EK (Unique) real root $p$** hota hai!

---

### Akra-Bazzi Integration Cheat Sheet 📑

| Form of $g(u)$ | Integral $\int \frac{g(u)}{u^{p+1}} du$ | Resulting Complexity $T(x)$ |
| :--- | :--- | :--- |
| **$g(u) = u^p$** | $\int \frac{1}{u} du = \ln x$ | $\mathbf{\Theta(x^p \log x)}$ |
| **$g(u) = u^p \log^k u$** ($k \ne -1$) | $\int \frac{\log^k u}{u} du = \frac{\log^{k+1} x}{k+1}$ | $\mathbf{\Theta(x^p \log^{k+1} x)}$ |
| **$g(u) = \frac{u^p}{\log u}$** ($k = -1$) | $\int \frac{1}{u \ln u} du = \ln(\ln x)$ | $\mathbf{\Theta(x^p \log \log x)}$ |
| **$g(u) = u^c$ ($c > p$)** (Root dominates) | $\int u^{c - p - 1} du = O(x^{c - p})$ | $\mathbf{\Theta(x^c)}$ |
| **$g(u) = u^c$ ($c < p$)** (Leaves dominate) | Integral converges to a constant | $\mathbf{\Theta(x^p)}$ |

---

### Solved Examples (Akra-Bazzi in Action)

#### Example 1: Merge Sort
$$T(x) = 2T(x/2) + x$$
- $a_1 = 2, b_1 = \frac{1}{2}, g(x) = x$
- **Step 1: Find $p$:**
  $$2 \left(\frac{1}{2}\right)^p = 1 \implies \left(\frac{1}{2}\right)^p = \frac{1}{2} \implies \mathbf{p = 1}$$
- **Step 2: Solve Integral:**
  $$\int_{1}^{x} \frac{u}{u^{1+1}} \, du = \int_{1}^{x} \frac{1}{u} \, du = \ln x$$
- **Step 3: Combine:**
  $$T(x) = \Theta\left( x^1 (1 + \ln x) \right) = \mathbf{\Theta(x \log x)}$$

---

#### Example 2: Binary Search
$$T(x) = T(x/2) + c$$
- $a_1 = 1, b_1 = \frac{1}{2}, g(x) = c$
- **Step 1: Find $p$:**
  $$1 \times \left(\frac{1}{2}\right)^p = 1 \implies \mathbf{p = 0}$$
- **Step 2: Solve Integral:**
  $$\int_{1}^{x} \frac{c}{u^{0+1}} \, du = c \int_{1}^{x} \frac{1}{u} \, du = c \ln x$$
- **Step 3: Combine:**
  $$T(x) = \Theta\left( x^0 (1 + c \ln x) \right) = \mathbf{\Theta(\log x)}$$

---

#### Example 3: Unequal Branching (Where Master Theorem FAILS!) 💡
$$T(x) = T(x/3) + T(2x/3) + x$$
*Notice: Subproblems are $x/3$ and $2x/3$. Master Theorem cannot handle unequal splits!*

- $a_1 = 1, b_1 = \frac{1}{3}; \quad a_2 = 1, b_2 = \frac{2}{3}; \quad g(x) = x$
- **Step 1: Find $p$:**
  $$\left(\frac{1}{3}\right)^p + \left(\frac{2}{3}\right)^p = 1$$
  Notice that for $p = 1$:
  $$\frac{1}{3} + \frac{2}{3} = 1 \implies \mathbf{p = 1}$$
- **Step 2: Solve Integral:**
  $$\int_{1}^{x} \frac{u}{u^{1+1}} \, du = \int_{1}^{x} \frac{1}{u} \, du = \ln x$$
- **Step 3: Combine:**
  $$T(x) = \Theta\left( x^1 (1 + \ln x) \right) = \mathbf{\Theta(x \log x)}$$
🔥 *Solved effortlessly in 3 lines using Akra-Bazzi!*

---

#### Example 4: Non-Polynomial Gap (Master Theorem Fails!) 🎯
$$T(x) = 2T(x/2) + \frac{x}{\log x}$$
*Master Theorem yahan fail ho jata hai kyunki non-polynomial logarithmic denominator hai.*

- $a_1 = 2, b_1 = \frac{1}{2}, g(x) = \frac{x}{\ln x}$
- **Step 1: Find $p$:**
  $$2(1/2)^p = 1 \implies \mathbf{p = 1}$$
- **Step 2: Solve Integral (let lower limit $x_0 = 2$):**
  $$\int_{2}^{x} \frac{u / \ln u}{u^{1+1}} \, du = \int_{2}^{x} \frac{1}{u \ln u} \, du$$
  Substitute $t = \ln u \implies dt = \frac{1}{u} du$:
  $$= \int \frac{1}{t} \, dt = \ln t = \mathbf{\ln(\ln x)}$$
- **Step 3: Combine:**
  $$T(x) = \Theta\left( x^1 (1 + \ln(\ln x)) \right) = \mathbf{\Theta(x \log \log x)}$$

---

#### Example 5: Median of Medians (Deterministic $O(n)$ Selection) 🏆
Algorithm array ko 5-5 ke groups mein divide karta hai. Recurrence relation:
$$T(n) \le T\left(\frac{n}{5}\right) + T\left(\frac{7n}{10}\right) + cn$$

- $a_1 = 1, b_1 = \frac{1}{5}; \quad a_2 = 1, b_2 = \frac{7}{10}; \quad g(n) = cn$
- **Step 1: Find $p$:**
  $$\left(\frac{1}{5}\right)^p + \left(\frac{7}{10}\right)^p = 1$$
  Test $p = 1$:
  $$\frac{1}{5} + \frac{7}{10} = 0.2 + 0.7 = \mathbf{0.9 < 1}$$
  Kyunki $p=1$ par sum $0.9 < 1$ hai aur function strictly decreasing hai, iska matlab:
  $$\mathbf{p < 1} \quad (\text{actual } p \approx 0.8397)$$
- **Step 2: Solve Integral:**
  $$\int_{1}^{x} \frac{c u}{u^{p+1}} \, du = c \int_{1}^{x} u^{-p} \, du = \frac{c}{1 - p} \left[ u^{1 - p} \right]_1^x = O(x^{1 - p})$$
- **Step 3: Combine:**
  $$T(x) = \Theta\left( x^p \left( 1 + O(x^{1 - p}) \right) \right) = \Theta(x^p + x^1)$$
  Since $p < 1$, dominant term $x^1$ hai:
  $$T(n) = \mathbf{\Theta(n)}$$
🎯 **Mathematically proves in 4 lines that Median-of-Medians runs in guaranteed Linear $O(n)$ Time!**

---

#### Example 6: Floor Rounding + Log Power ($k = 1$)
$$T(n) = 2T(\lfloor n/2 \rfloor) + n \log n$$
- $a_1 = 2, b_1 = \frac{1}{2}$, perturbation $h_1(n) = \lfloor n/2 \rfloor - n/2$ satisfies $|h_1(n)| \le 1 = O\!\left(\frac{n}{\log^2 n}\right)$ (so floor can be ignored!), and $g(n) = n \ln n$.
- **Step 1: Find $p$:**
  $$2\left(\frac{1}{2}\right)^p = 1 \implies \mathbf{p = 1}$$
- **Step 2: Solve Integral (with $x_0 = 2$):**
  $$\int_{2}^{n} \frac{u \ln u}{u^{1+1}} \, du = \int_{2}^{n} \frac{\ln u}{u} \, du$$
  Substitute $t = \ln u \implies dt = \frac{1}{u} du$:
  $$= \int_{\ln 2}^{\ln n} t \, dt = \frac{1}{2}(\ln^2 n - \ln^2 2) = \Theta(\log^2 n)$$
- **Step 3: Combine:**
  $$T(n) = \Theta\left(n^1 \left(1 + \log^2 n\right)\right) = \mathbf{\Theta(n \log^2 n)}$$
*(Matches Master Theorem Case 2 with $k = 1 \implies \Theta(n \log^{1+1} n)$!)*

---

## Comparison Table: Which Method When?

| Feature | Recursion Tree | Substitution Method | Master Theorem | Akra-Bazzi Method |
| :--- | :--- | :--- | :--- | :--- |
| **Best For** | Visual intuition | Formal proofs & induction | Standard equal splits | Unequal splits & advanced recurrences |
| **Unequal Splits ($T(n/3) + T(2n/3)$)** | Feasible but tedious | Hard | ❌ Fails completely | ✅ Solves cleanly |
| **Floors & Ceilings ($\lfloor n/2 \rfloor$)** | Approximate | Needs base checks | Assumes smooth $n$ | ✅ Mathematically immune |
| **Non-Polynomial Gap ($n/\log n$)** | Messy sum | Guessing is hard | ❌ Fails | ✅ $\ln(\ln x)$ integral |
| **Speed in Exam/Interview** | Medium | Slow | ⚡ Fastest (if applies) | 🚀 Very fast (with calculus) |

---

## Summary Cheat Sheet

1. **Equal Subproblems ($T(n) = aT(n/b) + f(n)$):** Pehle **Master Theorem** check karo.
2. **Unequal Subproblems ($T(n/5) + T(7n/10)$) ya $\log$ gap ($n/\log n$):** Direct **Akra-Bazzi Method** lagao!
3. **Subtraction Recurrence ($T(n-1) + f(n)$):** Use **Decreasing Recurrences Theorem** or **Characteristic Equations** ([09_Linear_Recurrences_&_Fibonacci.md](09_Linear_Recurrences_&_Fibonacci.md)).
4. **Induction Proof zaroori ho:** Use **Substitution Method** with the subtraction trick ($cn - d$).

---

_Previous: [Practice Problems](07_Practice_Problems.md)_  
_Next: [Linear Recurrence Relations & Fibonacci](09_Linear_Recurrences_&_Fibonacci.md)_
