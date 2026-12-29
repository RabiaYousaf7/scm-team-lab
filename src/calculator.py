def add(a, b):
    return a + b

print("Add:", add(10, 5))
def subtract(a,b):
    return a-b
print("subtract:",subtract(10,5))
def multiply(a,b):
     return a*b

print("Multiply:",multiply(10,5))
def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

print("Divide:", divide(10, 5))
print("Divide by zero:", divide(10, 0))
# Multiplication regression tests
assert multiply(10, 5) == 50
assert multiply(-2, 3) == -6
assert multiply(0, 5) == 0

print("Multiplication tests passed!")