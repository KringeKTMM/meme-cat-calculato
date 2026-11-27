import re
from .errors import InvalidExpressionError


# Регулярное выражение для поиска чисел (целых и дробных) и операторов
TOKEN_RE = re.compile(r"(\d+\.?\d*|[+\-*/()])")


def tokenize(expression: str) -> list[str]:
    """Разбивает строку на токены. Бросает InvalidExpressionError на мусоре."""
    # Проверка на пустую строку или строку из одних пробелов
    if not expression or not expression.strip():
        raise InvalidExpressionError("Пустое выражение")

    # Убираем пробелы по краям, чтобы не спотыкаться о них в конце
    expression = expression.strip()
    
    tokens = []
    pos = 0
    while pos < len(expression):
        # Ищем токен на текущей позиции
        match = TOKEN_RE.match(expression, pos)
        if not match:
            raise InvalidExpressionError(f"Некорректный символ на позиции {pos}")
        
        tokens.append(match.group(1))
        pos = match.end()
        
        # Пропускаем пробелы между токенами (например, между "2" и "+")
        while pos < len(expression) and expression[pos].isspace():
            pos += 1

    return tokens