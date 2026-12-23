"""Тесты к лабораторной работе 1: сопрограмма, генератор и итератор Фибоначчи."""

from __future__ import annotations

import itertools

from fib_lab import FibonacchiLst, fib_elem_gen, my_genn


def test_fib_1() -> None:
    """Тривиальный случай: n = 3 даёт [0, 1, 1]."""
    gen = my_genn()
    assert gen.send(3) == [0, 1, 1]


def test_fib_2() -> None:
    """Пять первых членов ряда: n = 5 даёт [0, 1, 1, 2, 3]."""
    gen = my_genn()
    assert gen.send(5) == [0, 1, 1, 2, 3]


def test_fib_3() -> None:
    """Минимальный непустой случай: n = 1 даёт [0]."""
    gen = my_genn()
    assert gen.send(1) == [0]


def test_fib_zero() -> None:
    """n = 0 даёт пустой список, после чего сопрограмма продолжает работать."""
    gen = my_genn()
    assert gen.send(0) == []
    assert gen.send(3) == [0, 1, 1]


def test_fib_repeated_send() -> None:
    """Повторные send в одну сопрограмму (пример из задания)."""
    gen = my_genn()
    assert gen.send(3) == [0, 1, 1]
    assert gen.send(5) == [0, 1, 1, 2, 3]
    assert gen.send(8) == [0, 1, 1, 2, 3, 5, 8, 13]


def test_fib_elem_gen() -> None:
    """Генератор выдаёт первые десять чисел Фибоначчи."""
    first_ten = list(itertools.islice(fib_elem_gen(), 10))
    assert first_ten == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_fib_lst_normal() -> None:
    """Обычный список от 0 до 9 -> [0, 1, 2, 3, 5, 8]."""
    result = list(FibonacchiLst(list(range(10))))
    assert result == [0, 1, 2, 3, 5, 8]


def test_fib_lst_gist_example() -> None:
    """Пример из задания: [0..9, 1] -> [0, 1, 2, 3, 5, 8, 1]."""
    lst = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1]
    assert list(FibonacchiLst(lst)) == [0, 1, 2, 3, 5, 8, 1]


def test_fib_lst_one_element() -> None:
    """Список из одного числа Фибоначчи."""
    result = list(FibonacchiLst([13]))
    assert result == [13]


def test_fib_lst_no_fib() -> None:
    """Список без чисел Фибоначчи даёт пустой результат."""
    result = list(FibonacchiLst([4, 6, 7, 9]))
    assert result == []


def test_fib_lst_empty() -> None:
    """Пустой список даёт пустой результат."""
    result = list(FibonacchiLst([]))
    assert result == []


def test_fib_lst_random_order() -> None:
    """Порядок элементов исходного списка сохраняется."""
    result = list(FibonacchiLst([13, 4, 21, 10, 3, 8]))
    assert result == [13, 21, 3, 8]


def test_fib_lst_duplicates() -> None:
    """Повторяющиеся числа Фибоначчи возвращаются столько же раз."""
    result = list(FibonacchiLst([1, 1, 2, 2, 3, 4]))
    assert result == [1, 1, 2, 2, 3]
