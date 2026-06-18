#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys


def merge_dicts(*args):
    """
    Объединяет словари, сохраняя наибольшее значение при совпадении ключей.
    Несловарные аргументы игнорируются.
    """
    result = {}

    for arg in args:
        if isinstance(arg, dict):
            for key, value in arg.items():
                if key in result:
                    # Сохраняем наибольшее значение
                    if value > result[key]:
                        result[key] = value
                else:
                    result[key] = value

    return result


def main():
    """Главная функция программы."""
    # Тестовые примеры
    print("Пример 1:")
    result1 = merge_dicts({"a": 1, "b": 5}, {"b": 7, "c": 3})
    print(f"merge_dicts({{'a': 1, 'b': 5}}, {{'b': 7, 'c': 3}})")
    print(f"Результат: {result1}")
    print(f"Ожидаемый результат: {{'a': 1, 'b': 7, 'c': 3}}")

    print("\nПример 2:")
    result2 = merge_dicts({"x": 10, "y": 20}, {"y": 15, "z": 30}, {"x": 25, "w": 5})
    print(
        f"merge_dicts({{'x': 10, 'y': 20}}, {{'y': 15, 'z': 30}}, {{'x': 25, 'w': 5}})"
    )
    print(f"Результат: {result2}")
    print(f"Ожидаемый результат: {{'x': 25, 'y': 20, 'z': 30, 'w': 5}}")

    print("\nПример 3 (с игнорированием несловарных аргументов):")
    result3 = merge_dicts({"a": 1}, {"b": 2}, 100, "строка", {"c": 3})
    print(f"merge_dicts({{'a': 1}}, {{'b': 2}}, 100, 'строка', {{'c': 3}})")
    print(f"Результат: {result3}")
    print(f"Ожидаемый результат: {{'a': 1, 'b': 2, 'c': 3}}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
