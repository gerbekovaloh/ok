#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys


def deep_equal(a, b):
    """
    Рекурсивно сравнивает две структуры данных (словари, списки).
    Возвращает True, если все значения совпадают на всех уровнях.
    """
    # Если типы разные, то объекты не равны
    if type(a) != type(b):
        return False

    # Если это словари
    if isinstance(a, dict):
        # Проверяем равенство ключей
        if set(a.keys()) != set(b.keys()):
            return False
        # Рекурсивно сравниваем значения для каждого ключа
        for key in a:
            if not deep_equal(a[key], b[key]):
                return False
        return True

    # Если это списки
    if isinstance(a, list):
        if len(a) != len(b):
            return False
        for i in range(len(a)):
            if not deep_equal(a[i], b[i]):
                return False
        return True

    # Для простых типов используем обычное сравнение
    return a == b


def main():
    """Главная функция программы."""
    print("Пример 1:")
    result1 = deep_equal({"a": {"b": 2}}, {"a": {"b": 2}})
    print(f"deep_equal({{'a': {{'b': 2}}}}, {{'a': {{'b': 2}}}}) = {result1}")
    print(f"Ожидаемый результат: True")

    print("\nПример 2:")
    result2 = deep_equal({"a": {"b": 2}}, {"a": {"b": 3}})
    print(f"deep_equal({{'a': {{'b': 2}}}}, {{'a': {{'b': 3}}}}) = {result2}")
    print(f"Ожидаемый результат: False")

    print("\nПример 3 (вложенные списки):")
    result3 = deep_equal({"a": [1, 2, {"b": 3}]}, {"a": [1, 2, {"b": 3}]})
    print(
        f"deep_equal({{'a': [1, 2, {{'b': 3}}]}}, {{'a': [1, 2, {{'b': 3}}]}}) = {result3}"
    )
    print(f"Ожидаемый результат: True")

    print("\nПример 4 (разные значения во вложенном списке):")
    result4 = deep_equal({"a": [1, 2, {"b": 3}]}, {"a": [1, 2, {"b": 4}]})
    print(
        f"deep_equal({{'a': [1, 2, {{'b': 3}}]}}, {{'a': [1, 2, {{'b': 4}}]}}) = {result4}"
    )
    print(f"Ожидаемый результат: False")

    return 0


if __name__ == "__main__":
    sys.exit(main())
