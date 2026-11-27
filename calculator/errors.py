class CalculatorError(Exception):
    """Базовое исключение калькулятора."""
    pass


class DivisionByZeroError(CalculatorError):
    """Деление на ноль — котик не умеет."""
    pass


class InvalidExpressionError(CalculatorError):
    """Некорректное выражение."""
    pass