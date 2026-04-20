"""
Вспомогательные утилиты общего назначения.
"""

import random
import string

import allure


@allure.step("Сгенерировать случайную строку длиной {length}")
def generate_random_string(length: int = 10) -> str:
    """Генерирует случайную строку из букв нижнего регистра заданной длины."""
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))
