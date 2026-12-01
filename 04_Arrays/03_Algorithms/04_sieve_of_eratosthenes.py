"""
Sieve of Eratosthenes — Find All Primes up to N
Ancient algorithm (276 BC) for finding all prime numbers.

Input:  n = 30
Output: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

Core idea:
  Boolean array banao. 2 se shuru karo.
  Har prime ke multiples ko "not prime" mark karo.
  Jo bachte hain woh primes hain.

Time: O(n log log n)  ← nearly linear!
Space: O(n)
"""

# ============================================
# NAIVE (check each number)
# Time: O(n√n), Space: O(1)
# ============================================

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def primes_naive(n):
    return [i for i in range(2, n+1) if is_prime(i)]


# ============================================
# SIEVE OF ERATOSTHENES
# Time: O(n log log n), Space: O(n)
# ============================================

def sieve_of_eratosthenes(n):
    """
    Step 1: is_prime array banao, sab True se initialize karo.
    Step 2: 2 se sqrt(n) tak loop:
      Agar is_prime[i] True hai →
        i * i, i*(i+1), i*(i+2), ... sab mark as False
        (i*i se shuru karo — chhote multiples pehle mark ho chuke)
    Step 3: True wale indices → primes

    Why start from i*i?
      i ke saare chote multiples (2i, 3i, ..., (i-1)*i)
      pehle ke smaller primes ne already mark kar diye hain.

    Time: O(n log log n), Space: O(n)
    """
    if n < 2:
        return []

    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    i = 2
    while i * i <= n:
        if is_prime[i]:
            # i ke saare multiples mark karo starting from i*i
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
        i += 1

    return [i for i in range(2, n + 1) if is_prime[i]]


# ============================================
# SEGMENTED SIEVE (memory efficient for large n)
# ============================================

def segmented_sieve(n):
    """
    Agar n bahut bada ho → puri array ek baar mein fit nahi hogi.
    Segmented sieve: range ko segments mein process karo.

    Time: O(n log log n), Space: O(√n)
    """
    import math
    limit = int(math.sqrt(n)) + 1

    # Pehle sqrt(n) tak ke primes dhundo
    base_primes = sieve_of_eratosthenes(limit)
    result = list(base_primes)

    # Remaining range [limit+1, n] ko segments mein process karo
    seg_size = limit
    low = limit + 1

    while low <= n:
        high = min(low + seg_size - 1, n)
        sieve = [True] * (high - low + 1)

        for p in base_primes:
            # Pehla multiple of p jo [low, high] mein hai
            start = ((low + p - 1) // p) * p
            if start == p:
                start += p   # p itself is prime, skip
            for j in range(start, high + 1, p):
                sieve[j - low] = False

        for i in range(len(sieve)):
            if sieve[i]:
                result.append(low + i)

        low = high + 1

    return sorted(result)


# ============================================
# TRACE
# ============================================

print("--- Sieve of Eratosthenes Trace (n=30) ---")
n = 30
is_prime = [True] * (n + 1)
is_prime[0] = is_prime[1] = False

i = 2
while i * i <= n:
    if is_prime[i]:
        marked = list(range(i * i, n + 1, i))
        for j in marked:
            is_prime[j] = False
        print(f"  prime={i}: mark as composite → {marked}")
    i += 1

primes = [i for i in range(2, n+1) if is_prime[i]]
print(f"  Primes up to {n}: {primes}")


# ============================================
# TESTS
# ============================================

print("\n--- Sieve of Eratosthenes ---")
print(sieve_of_eratosthenes(30))   # [2,3,5,7,11,13,17,19,23,29]
print(sieve_of_eratosthenes(10))   # [2,3,5,7]
print(sieve_of_eratosthenes(2))    # [2]
print(sieve_of_eratosthenes(1))    # []

print("\n--- Verify vs Naive ---")
print(primes_naive(30) == sieve_of_eratosthenes(30))  # True

print(f"\n--- Count primes ≤ 100: {len(sieve_of_eratosthenes(100))} ---")  # 25
