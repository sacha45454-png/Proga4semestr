"""Тесты к лабораторной работе 1: построение бинарного дерева."""

from __future__ import annotations

import pytest

from bin_tree import Node, gen_bin_tree


def _count_nodes(tree: dict | None) -> int:
    """Возвращает количество узлов дерева, представленного словарями."""
    if tree is None:
        return 0
    return 1 + _count_nodes(tree["left"]) + _count_nodes(tree["right"])


def _depth(tree: dict | None) -> int:
    """Возвращает высоту дерева в уровнях (пустое дерево — 0)."""
    if tree is None:
        return 0
    return 1 + max(_depth(tree["left"]), _depth(tree["right"]))


def _node_to_dict(node: Node | None) -> dict | None:
    """Преобразует дерево из namedtuple в словари для сравнения."""
    if node is None:
        return None
    return {
        "root": node.value,
        "left": _node_to_dict(node.left),
        "right": _node_to_dict(node.right),
    }


@pytest.mark.parametrize("method", ["recursive", "iterative", "namedtuple"])
@pytest.mark.parametrize("height", [0, -1])
def test_zero_and_negative_height_return_none(method: str, height: int) -> None:
    """При высоте 0 и меньше дерево пустое."""
    assert gen_bin_tree(height=height, method=method) is None


def test_default_tree_variant_1() -> None:
    """Значения по умолчанию соответствуют варианту 1 и дают 31 узел."""
    tree = gen_bin_tree()
    assert tree is not None
    assert tree["root"] == 1
    assert tree["left"]["root"] == 2
    assert tree["right"]["root"] == 4
    assert tree["left"]["left"]["root"] == 4
    assert tree["left"]["right"]["root"] == 5
    assert tree["right"]["left"]["root"] == 8
    assert tree["right"]["right"]["root"] == 7
    assert _count_nodes(tree) == 31
    assert _depth(tree) == 5


@pytest.mark.parametrize(
    ("height", "expected_nodes", "expected_depth"),
    [(0, 0, 0), (1, 1, 1), (2, 3, 2), (3, 7, 3), (5, 31, 5)],
)
def test_node_count_and_depth(height: int, expected_nodes: int, expected_depth: int) -> None:
    """Число узлов полного дерева равно 2**height - 1, глубина равна height."""
    tree = gen_bin_tree(height=height, root=5, method="recursive")
    assert _count_nodes(tree) == expected_nodes
    assert _depth(tree) == expected_depth


@pytest.mark.parametrize("height", [0, 1, 2, 3, 4, 5, 6])
@pytest.mark.parametrize("root", [1, 10, -3])
def test_recursive_equals_iterative(height: int, root: int) -> None:
    """Рекурсивный и нерекурсивный варианты строят одинаковые деревья."""
    recursive = gen_bin_tree(height=height, root=root, method="recursive")
    iterative = gen_bin_tree(height=height, root=root, method="iterative")
    assert recursive == iterative


@pytest.mark.parametrize("height", [0, 1, 2, 3, 4])
def test_namedtuple_matches_dict(height: int) -> None:
    """Дерево из collections.namedtuple совпадает со словарным."""
    as_namedtuple = gen_bin_tree(height=height, root=5, method="namedtuple")
    as_dict = gen_bin_tree(height=height, root=5, method="recursive")
    assert _node_to_dict(as_namedtuple) == as_dict


def test_custom_root_and_height() -> None:
    """Пользовательские root=10 и height=3 учитываются при построении."""
    tree = gen_bin_tree(height=3, root=10, method="iterative")
    assert tree is not None
    assert tree["root"] == 10
    assert tree["left"]["root"] == 20
    assert tree["right"]["root"] == 13
    assert tree["left"]["left"]["root"] == 40
    assert tree["left"]["right"]["root"] == 23
    assert tree["right"]["left"]["root"] == 26
    assert tree["right"]["right"]["root"] == 16


def test_custom_rules() -> None:
    """Правила для потомков можно передать аргументами."""
    tree = gen_bin_tree(
        height=3,
        root=3,
        left_rule=lambda x: x + 1,
        right_rule=lambda x: x * 10,
    )
    assert tree is not None
    assert tree["left"]["root"] == 4
    assert tree["right"]["root"] == 30
    assert tree["left"]["left"]["root"] == 5
    assert tree["left"]["right"]["root"] == 40
    assert tree["right"]["left"]["root"] == 31
    assert tree["right"]["right"]["root"] == 300


def test_unknown_method_raises_value_error() -> None:
    """Неизвестный способ построения приводит к ValueError."""
    with pytest.raises(ValueError, match="Неизвестный метод"):
        gen_bin_tree(method="unknown")
