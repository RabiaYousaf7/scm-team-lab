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
# Addition regression tests
assert add(10, 5) == 15
assert add(-5, 2) == -3
assert add(0, 0) == 0

print("Addition tests passed!")