a, b = 10, 3

# Arithmetic
print(a + b, a - b, a * b)
print(a / b, a // b, a % b, a ** b)

# Comparison
print(a == b, a != b, a > b, a <= b)

# Logical
print(a > 5 and b < 5)
print(a > 5 or b > 5)
print(not a == b)

# Assignment
x = 5
x += 2
x *= 3
print(x)

# Membership
print("a" in "data", 3 in [1, 2, 3])

# Identity
p = [1, 2]
q = [1, 2]
print(p == q, p is q)