# tests/test_parser.py
import pytest
from calculator.parser import tokenize
from calculator.errors import InvalidExpressionError


def test_tokenize_simple():
    assert tokenize("2+3") == ["2", "+", "3"]


def test_tokenize_with_spaces():
    assert tokenize(" 2 + 3 * 4 ") == ["2", "+", "3", "*", "4"]


def test_tokenize_decimals():
    assert tokenize("3.14*2") == ["3.14", "*", "2"]


def test_tokenize_invalid_char():
    with pytest.raises(InvalidExpressionError):
        tokenize("2+a")