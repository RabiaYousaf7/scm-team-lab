from src.calculator import add, subtract, multiply, divide


def test_add():
    assert add(10, 5) == 15
    assert add(-5, 2) == -3


def test_subtract():
    assert subtract(10, 5) == 5
    assert subtract(5, 10) == -5


def test_multiply():
    assert multiply(10, 5) == 50
    assert multiply(-2, 3) == -6


def test_divide():
    assert divide(10, 2) == 5
    assert divide(9, 3) == 3


def test_divide_by_zero():
    assert divide(10, 0) == "Error: Division by zero"
