"""Лабораторная работа 1. Итераторы, генераторы, сопрограммы.

Автор: Кожевников Александр Николаевич.

Реализованы:
* генератор бесконечной последовательности Фибоначчи ``fib_elem_gen``;
* декоратор ``fib_coroutine``, подготавливающий сопрограмму к работе;
* сопрограмма ``my_genn``, принимающая число n и возвращающая список
  первых n чисел Фибоначчи;
* итератор ``FibonacchiLst``, отбирающий из переданного списка числа
  Фибоначчи.
"""

from __future__ import annotations

import functools
from collections.abc import Callable, Generator, Iterator, Sequence
from typing import Any, TypeVar, cast

F = TypeVar("F", bound=Callable[..., Generator[Any, Any, Any]])


def fib_elem_gen() -> Iterator[int]:
    """Генерирует бесконечную последовательность чисел Фибоначчи.

    Yields:
        Очередное число ряда Фибоначчи: 0, 1, 1, 2, 3, 5, ...
    """
    a: int = 0
    b: int = 1
    while True:
        yield a
        a, b = b, a + b


def fib_coroutine(func: F) -> F:
    """Декоратор, подготавливающий генератор к работе как сопрограмму.

    Создаёт генератор и продвигает его до первого ``yield``, чтобы
    вызывающий код мог сразу передавать значения через ``.send()``.

    Args:
        func: Функция-генератор, реализующая сопрограмму.

    Returns:
        Обёртка, возвращающая уже прогретую сопрограмму.
    """

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Generator[Any, Any, Any]:
        gen = func(*args, **kwargs)
        next(gen)
        return gen

    return cast(F, wrapper)


@fib_coroutine
def my_genn() -> Generator[list[int] | None, int, None]:
    """Сопрограмма, возвращающая список первых n чисел Фибоначчи.

    Пример:
        >>> gen = my_genn()
        >>> gen.send(3)
        [0, 1, 1]
        >>> gen.send(5)
        [0, 1, 1, 2, 3]
        >>> gen.send(8)
        [0, 1, 1, 2, 3, 5, 8, 13]

    Yields:
        Список из первых n чисел Фибоначчи (``None`` при первом запуске).
    """
    n: int = yield None
    while True:
        a, b = 0, 1
        result: list[int] = []
        for _ in range(n):
            result.append(a)
            a, b = b, a + b
        n = yield result


class FibonacchiLst(Iterator[int]):
    """Итератор, отбирающий из списка числа Фибоначчи.

    Элементы возвращаются в исходном порядке; повторы сохраняются.

    Attributes:
        lst: Исходная последовательность чисел.
        fib_set: Множество чисел Фибоначчи, не превышающих максимум ``lst``.
        index: Индекс следующего элемента для проверки.
    """

    def __init__(self, lst: Sequence[int]) -> None:
        """Инициализирует итератор и вычисляет множество чисел Фибоначчи.

        Args:
            lst: Последовательность целых чисел для фильтрации.
        """
        self.lst: Sequence[int] = lst
        self.index: int = 0
        max_val = max(lst) if lst else 0
        fib_set: set[int] = set()
        a, b = 0, 1
        while a <= max_val:
            fib_set.add(a)
            a, b = b, a + b
        self.fib_set: set[int] = fib_set

    def __iter__(self) -> "FibonacchiLst":
        """Возвращает сам итератор."""
        return self

    def __next__(self) -> int:
        """Возвращает следующий элемент списка, являющийся числом Фибоначчи.

        Returns:
            Очередное число Фибоначчи из исходного списка.

        Raises:
            StopIteration: Если подходящих элементов больше нет.
        """
        while self.index < len(self.lst):
            value = self.lst[self.index]
            self.index += 1
            if value in self.fib_set:
                return value
        raise StopIteration


if __name__ == "__main__":
    coroutine = my_genn()
    print("my_genn:", coroutine.send(3), coroutine.send(5), coroutine.send(8))
    sample = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1]
    print("FibonacchiLst:", list(FibonacchiLst(sample)))
