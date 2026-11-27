from .parser import tokenize
from .errors import DivisionByZeroError, InvalidExpressionError


class Engine:
    def __init__(self, tokens: list[str]):
        self.tokens = tokens
        self.pos = 0

    def peek(self) -> str | None:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consume(self) -> str:
        token = self.peek()
        if token is None:
            raise InvalidExpressionError("Неожиданный конец выражения")
        self.pos += 1
        return token

    # expr = term (('+' | '-') term)*
    def parse_expr(self) -> float:
        result = self.parse_term()
        while self.peek() in ("+", "-"):
            op = self.consume()
            right = self.parse_term()
            result = result + right if op == "+" else result - right
        return result

    # term = factor (('*' | '/') factor)*
    def parse_term(self) -> float:
        result = self.parse_factor()
        while self.peek() in ("*", "/"):
            op = self.consume()
            right = self.parse_factor()
            if op == "*":
                result *= right
            else:
                if right == 0:
                    raise DivisionByZeroError("Котик не умеет делить на ноль 😿")
                result /= right
        return result

    # factor = NUMBER | '(' expr ')' | '-' factor
    def parse_factor(self) -> float:
        token = self.peek()
        if token == "(":
            self.consume()
            result = self.parse_expr()
            if self.consume() != ")":
                raise InvalidExpressionError("Не закрыта скобка")
            return result
        if token == "-":
            self.consume()
            return -self.parse_factor()
        if token is None:
            raise InvalidExpressionError("Неожиданный конец выражения")
        try:
            value = float(token)
        except ValueError:
            raise InvalidExpressionError(f"Ожидалось число, получено '{token}'")
        self.consume()
        return value


def calculate(expression: str) -> float:
    """Главная точка входа: строка → результат."""
    tokens = tokenize(expression)
    engine = Engine(tokens)
    result = engine.parse_expr()
    if engine.peek() is not None:
        raise InvalidExpressionError(f"Лишний токен: '{engine.peek()}'")
    return result