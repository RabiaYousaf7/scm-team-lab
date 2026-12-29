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
# Division regression tests
assert divide(10, 2) == 5
assert divide(9, 3) == 3
assert divide(0, 5) == 0

print("Division tests passed!")