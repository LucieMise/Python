import pytest
from refactored_function import calculate_subtotal, calculate_tax, calculate_total

def test_calculate_subtotal():
    order = [10, 20, 30]
    assert calculate_subtotal(order) == 60

def test_empty_items():
    assert calculate_subtotal([]) == 0.0

def test_calculate_subtotal_invalid_input():
    with pytest.raises(TypeError):
        calculate_subtotal("invalid input")

def test_calculate_tax():
    subtotal = 100
    assert calculate_tax(subtotal) == 16

def test_calculate_total():
    assert calculate_total([10, 20, 30],0.16) == 69.6
