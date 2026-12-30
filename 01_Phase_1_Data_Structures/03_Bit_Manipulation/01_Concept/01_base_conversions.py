# ==============================================================================
# Base Conversions in Python (Binary, Octal, Decimal, Hexadecimal)
# ==============================================================================

# 1. Defining numbers in different bases
# Python allows defining integers using different prefixes
num_dec = 42          # Decimal (Base 10)
num_bin = 0b101010    # Binary (Base 2) -> Prefix: 0b
num_oct = 0o52        # Octal (Base 8) -> Prefix: 0o
num_hex = 0x2A        # Hexadecimal (Base 16) -> Prefix: 0x

print("--- Defining Numbers ---")
print(f"Decimal (42)       : {num_dec}")
print(f"Binary (0b101010)  : {num_bin} (Value in decimal)")
print(f"Octal (0o52)       : {num_oct} (Value in decimal)")
print(f"Hexadecimal (0x2A) : {num_hex} (Value in decimal)")

# Notice that Python inherently treats all these as integers under the hood.
print(f"\nAre they all equal? {num_dec == num_bin == num_oct == num_hex}")

# 2. Converting Decimal TO other bases (Returns String)
print("\n--- Decimal to Other Bases (String Output) ---")
n = 42
print(f"Decimal {n} to Binary : {bin(n)}     (Using bin())")
print(f"Decimal {n} to Octal  : {oct(n)}     (Using oct())")
print(f"Decimal {n} to Hex    : {hex(n)}     (Using hex())")

# 3. String formatting (without prefixes like '0b', '0x')
print("\n--- String Formatting without Prefixes ---")
print(f"Binary : {format(n, 'b')}  (or using f-string: {n:b})")
print(f"Octal  : {format(n, 'o')}  (or using f-string: {n:o})")
print(f"Hex    : {format(n, 'x')}  (or using f-string: {n:x} / {n:X} for uppercase)")

# Padding with zeros (e.g., 8-bit binary)
print(f"Padded Binary : {n:016b} (for {n}) / {5:08b} (for 5)")

# 4. Converting Strings FROM other bases TO Decimal integer
print("\n--- String to Decimal (Using int() result = result × base + digit with base) ---")
str_bin = "101010"
str_oct = "52"
str_hex = "2A"

print(f"Binary string '{str_bin}' to Int : {int(str_bin, 2)}") # 101010₂ = 1×2⁵ + 0×2⁴ + 1×2³ + 0×2² + 1×2¹ + 0×2⁰ = 32+0+8+0+2+0 = 42
print(f"Octal string '{str_oct}' to Int  : {int(str_oct, 8)}") # 52₈ = 5×8¹ + 2×8⁰ = 42
print(f"Hex string '{str_hex}' to Int    : {int(str_hex, 16)}") #2A₁₆ = 2×16¹ + 10×16⁰ = 42 (A = 10)

# 5. Negative numbers representation
# Python bin(), oct(), hex() just append a minus sign. They DO NOT show two's complement.
print("\n--- Negative Numbers Trap ---")
neg_n = -5
print(f"bin(-5) gives       : {bin(neg_n)} (Not two's complement!)")

# To get 32-bit two's complement binary string for a negative number:
twos_comp_32 = neg_n & 0xFFFFFFFF
print(f"Two's complement    : {bin(twos_comp_32)} (Actual bits in 32-bit)")

# 6. Important ASCII conversions (Often used in string/bit problems)
print("\n--- Character to Integer (ASCII) and back ---")
char = 'A'
ascii_val = ord(char)
print(f"ord('{char}') = {ascii_val} (Binary: {bin(ascii_val)})")
print(f"chr({ascii_val}) = '{chr(ascii_val)}'")

# Trick: converting uppercase to lowercase using bitwise OR with space (ASCII 32)
# 'A' = 01000001, ' ' = 00100000, 'A' | ' ' = 01100001 ('a')
lower_a = chr(ord('A') | 32)
print(f"Bitwise Trick: chr(ord('A') | 32) = '{lower_a}'")
