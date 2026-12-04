# Linear Recurrence Relations & Fibonacci Derivation (लीनियर रिकरेंस और फाइबोनैचि)

## Introduction (परिचय)

Divide & Conquer mein hum problems ko divide karte the (jaise $n/2$). Lekin bohot saare algorithms mein problem size subtract hoti hai (jaise $n-1, n-2$). 

Aise recurrence relations ko hum **Linear Recurrence Relations** kehte hain!

> **Famous Example: Fibonacci Numbers**
>
> $$F(n) = F(n-1) + F(n-2)$$
>
> Naive recursive code ka time complexity interviews mein aksar poocha jata hai:  
> *"Is recursive Fibonacci $O(2^n)$ or something else? Can you prove it mathematically?"*
> Aaj hum iska exact mathematical derivation seekhenge jo Kunal Kushwaha ne lecture mein samjhaya hai! 🎯

---

## What is a Linear Recurrence Relation?

Ek recurrence relation linear kehlata hai jab har term $T(n-k)$ ki power 1 hoti hai aur koi cross-product nahi hota.

### Two Types of Linear Recurrences:
1. **Homogeneous Linear Recurrence:** Jahan right side par koi extra function nahi hota ($f(n) = 0$).  
   $$T(n) = c_1 T(n-1) + c_2 T(n-2) + \dots + c_k T(n-k)$$
2. **Non-Homogeneous Linear Recurrence:** Jahan right side par koi extra non-recursive function hota hai ($f(n) \ne 0$).  
   $$T(n) = c_1 T(n-1) + c_2 T(n-2) + \dots + f(n)$$

---

# Part 1: Homogeneous Linear Recurrences

## The Characteristic Equation Method

Jab relation homogeneous ho, toh hum maan lete hain ki solution ka form **$T(n) = r^n$** hai (jahan $r$ ek non-zero constant hai).

### General Order-2 Recurrence:
$$T(n) = c_1 T(n-1) + c_2 T(n-2)$$

1. Put $T(n) = r^n$:
   $$r^n = c_1 r^{n-1} + c_2 r^{n-2}$$

2. Dono sides ko $r^{n-2}$ se divide karo:
   $$r^2 = c_1 r + c_2$$
   $$r^2 - c_1 r - c_2 = 0 \quad \text{(Characteristic Equation!)}$$

3. Is quadratic equation ke roots nikalo ($r_1, r_2$):
   - **Case 1: Distinct Roots ($r_1 \ne r_2$):**  
     $$T(n) = C_1 (r_1)^n + C_2 (r_2)^n$$
   - **Case 2: Repeated Roots ($r_1 = r_2 = r$):**  
     $$T(n) = (C_1 + C_2 n) r^n$$

---

## 🏆 Case Study: Complete Derivation of Fibonacci (Binet's Formula)

Aao Fibonacci sequence ko step-by-step mathematically derive karein!

### The Problem:
$$F(n) = F(n-1) + F(n-2)$$
Base conditions:
$$F(0) = 0, \quad F(1) = 1$$

---

### Step 1: Characteristic Equation banana
Assume $F(n) = r^n$:
$$r^n = r^{n-1} + r^{n-2}$$
Divide by $r^{n-2}$:
$$r^2 - r - 1 = 0$$

---

### Step 2: Roots nikalna (Quadratic Formula)
Quadratic formula: $r = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$
Yahan $a = 1, b = -1, c = -1$:
$$r = \frac{-(-1) \pm \sqrt{(-1)^2 - 4(1)(-1)}}{2(1)} = \frac{1 \pm \sqrt{1 + 4}}{2} = \frac{1 \pm \sqrt{5}}{2}$$

Hume do roots mile:
1. **$r_1 = \phi = \frac{1 + \sqrt{5}}{2} \approx 1.6180339887...$** $\to$ **The Golden Ratio!** ✨
2. **$r_2 = \psi = \frac{1 - \sqrt{5}}{2} \approx -0.6180339887...$**

---

### Step 3: General Solution likhna
$$F(n) = C_1 \left(\frac{1 + \sqrt{5}}{2}\right)^n + C_2 \left(\frac{1 - \sqrt{5}}{2}\right)^n$$

---

### Step 4: Base conditions se $C_1$ aur $C_2$ find karna

**For $n = 0$ ($F(0) = 0$):**
$$F(0) = C_1 (r_1)^0 + C_2 (r_2)^0 = C_1 + C_2 = 0 \implies C_2 = -C_1$$

**For $n = 1$ ($F(1) = 1$):**
$$F(1) = C_1 \left(\frac{1 + \sqrt{5}}{2}\right) + C_2 \left(\frac{1 - \sqrt{5}}{2}\right) = 1$$

Substitute $C_2 = -C_1$:
$$C_1 \left(\frac{1 + \sqrt{5}}{2}\right) - C_1 \left(\frac{1 - \sqrt{5}}{2}\right) = 1$$
$$C_1 \left[ \frac{(1 + \sqrt{5}) - (1 - \sqrt{5})}{2} \right] = 1$$
$$C_1 \left[ \frac{2\sqrt{5}}{2} \right] = 1 \implies C_1 \sqrt{5} = 1 \implies C_1 = \frac{1}{\sqrt{5}}$$

Since $C_2 = -C_1$:
$$C_2 = -\frac{1}{\sqrt{5}}$$

---

### Step 5: Binet's Formula! 🎉

$$F(n) = \frac{1}{\sqrt{5}} \left[ \left(\frac{1 + \sqrt{5}}{2}\right)^n - \left(\frac{1 - \sqrt{5}}{2}\right)^n \right]$$

---

## 💡 What is the TRUE Time Complexity of Recursive Fibonacci?

Jab hum standard recursive code likhte hain:
```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```

Har recursive call 2 aur calls generate karti hai. Iska time complexity $T(n) = T(n-1) + T(n-2) + O(1)$ hota hai.

Binet's formula se dekho:
- $r_1 = \frac{1+\sqrt{5}}{2} \approx 1.618$ (Base $> 1$, grows exponentially!)
- $r_2 = \frac{1-\sqrt{5}}{2} \approx -0.618$ (Since $|r_2| < 1$, as $n \to \infty$, $r_2^n \to 0$!)

Iska matlab bade $n$ ke liye second term negligible ho jata hai:
$$F(n) \approx \frac{1}{\sqrt{5}} \left(\frac{1 + \sqrt{5}}{2}\right)^n$$

> **Exact Time Complexity:**  
> $$T(n) = \Theta\left(\left(\frac{1 + \sqrt{5}}{2}\right)^n\right) \approx \mathbf{\Theta(1.618^n)}$$
> 
> **Interview Answer:**  
> - Loose upper bound: $O(2^n)$ (loosely accepted)
> - **Accurate / Exact bound:** **$\Theta(1.618^n)$ or $\Theta(\phi^n)$**!  
> Agar interview mein bolenge ki *exact base golden ratio $\phi \approx 1.618$ hota hai*, interviewer impress ho jayega! 🚀

---

## How to Calculate Fibonacci in $O(\log n)$ and $O(1)$?

Recursive Fibonacci $O(1.618^n)$ time leta hai jo $n = 45$ par hi freeze ho jata hai. Hum isse optimize kar sakte hain:

### Method 1: Binet's Formula in Python ($O(1)$ Time)
```python
import math

def fib_binet(n):
    sqrt5 = math.sqrt(5)
    phi = (1 + sqrt5) / 2
    # Second term (-0.618)^n is so small for n >= 0 that rounding is exact!
    return round((phi ** n) / sqrt5)

# Example:
print([fib_binet(i) for i in range(10)])
# Output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```
*(Note: Floating-point precision limitation occurs around $n > 70$).*

### Method 2: Matrix Exponentiation ($O(\log n)$ Time)
$$\begin{pmatrix} F(n+1) & F(n) \\ F(n) & F(n-1) \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^n$$
Binary exponentiation se matrix power $\log n$ mein calculate ho sakti hai!

---

# Part 2: Non-Homogeneous Linear Recurrences

Jab recurrence mein koi extra term $f(n)$ aa jaye:
$$T(n) = c_1 T(n-1) + c_2 T(n-2) + f(n)$$

### Total Solution Formula:
$$\text{Total Solution } T(n) = T_h(n) + T_p(n)$$
- **$T_h(n)$ (Homogeneous Solution):** $f(n) = 0$ rakh kar solve karo (characteristic equation se).
- **$T_p(n)$ (Particular Solution):** $f(n)$ ke shape ke according ek guess bana kar solve karo.

---

### Particular Solution Guess Rules:

| Form of $f(n)$ | Guess for $T_p(n)$ |
| :--- | :--- |
| Constant $c$ | $A$ (or $A \cdot n$ if 1 is a characteristic root) |
| Linear $a \cdot n + b$ | $A \cdot n + B$ |
| Polynomial of degree $d$ | $A_d n^d + A_{d-1} n^{d-1} + \dots + A_0$ |
| Exponential $s^n$ | $A \cdot s^n$ (or $A \cdot n^k s^n$ if $s$ is a root of multiplicity $k$) |

---

### Solved Example: Non-Homogeneous Recurrence
$$T(n) - 2T(n-1) = 3^n \quad \text{with } T(0) = 5$$

#### Step 1: Find Homogeneous Solution $T_h(n)$
Set right-hand side to 0:
$$T(n) - 2T(n-1) = 0$$
Characteristic equation: $r - 2 = 0 \implies r = 2$
$$T_h(n) = C \cdot 2^n$$

#### Step 2: Guess Particular Solution $T_p(n)$
Since $f(n) = 3^n$ and 3 is NOT a characteristic root (root is 2):
$$\text{Guess: } T_p(n) = A \cdot 3^n$$

Substitute $T_p(n)$ into original recurrence:
$$A \cdot 3^n - 2(A \cdot 3^{n-1}) = 3^n$$
Divide by $3^{n-1}$:
$$3A - 2A = 3 \implies A = 3$$
So, $T_p(n) = 3 \cdot 3^n = 3^{n+1}$.

#### Step 3: Combine for Total Solution
$$T(n) = T_h(n) + T_p(n) = C \cdot 2^n + 3^{n+1}$$

#### Step 4: Use Initial Condition ($T(0) = 5$)
$$T(0) = C \cdot 2^0 + 3^1 = C + 3 = 5 \implies C = 2$$

#### Final Closed-Form Answer:
$$T(n) = 2 \cdot 2^n + 3^{n+1} = 2^{n+1} + 3^{n+1}$$
$$\text{Time Complexity: } \mathbf{\Theta(3^n)}$$

---

## Summary Checklist for Linear Recurrences

1. **Agar Divide & Conquer hai ($n/b$):** Use Master Theorem or Akra-Bazzi ([08_Recurrence_Relations_&_Master_Theorem.md](08_Recurrence_Relations_&_Master_Theorem.md)).
2. **Agar subtraction hai ($n-1, n-2$):** Use Characteristic Equation method.
3. **Fibonacci time complexity:** Exactly $\Theta(1.618^n)$, loosely $O(2^n)$.
4. **Fibonacci closed form:** Binet's Formula allows calculating in $O(1)$ or $O(\log n)$ without recursion.

---

_Previous: [Recurrence Relations & Master Theorem](08_Recurrence_Relations_&_Master_Theorem.md)_  
_Next: [Complexity Classes (P vs NP) & Module Summary](10_NP_Completeness_&_Summary.md)_
