# tests/test_engine.py
import pytest
from calculator.engine import calculate
from calculator.errors import DivisionByZeroError, InvalidExpressionError


class TestPriority:
    def test_multiplication_before_addition(self):
        assert calculate("2+3*4") == 14  # Issue #2

    def test_parentheses(self):
        assert calculate("(2+3)*4") == 20

    def test_nested_parentheses(self):
        assert calculate("((1+2)*(3+4))") == 21


class TestDivision:
    def test_simple_division(self):
        assert calculate("10/2") == 5

    def test_division_by_zero_raises(self):
        with pytest.raises(DivisionByZeroError):  # Issue #3
            calculate("5/0")

    def test_division_by_zero_in_expression(self):
        with pytest.raises(DivisionByZeroError):
            calculate("1 + 5/(3-3)")


class TestEdgeCases:
    def test_negative_numbers(self):
        assert calculate("-5+3") == -2

    def test_decimals(self):
        assert calculate("0.5+0.25") == 0.75

    def test_empty_string_raises(self):
        with pytest.raises(InvalidExpressionError):
            calculate("")

    def test_invalid_syntax_raises(self):
        with pytest.raises(InvalidExpressionError):
            calculate("2++3")

    def test_unclosed_parenthesis_raises(self):
        with pytest.raises(InvalidExpressionError):
            calculate("(2+3")