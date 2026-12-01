import pytest


x = 5
y = 10


def test_calc():
    assert x + y == 15

def test_calc2():
    assert x * y > y + x + x + y

def test_calc3():
    assert y / x < 3
