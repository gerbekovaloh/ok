#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys


def get_student():
    """Запросить данные о студенте."""
    name = input("Фамилия и инициалы: ")
    group = input("Номер группы: ")
    grades = list(map(int, input("Оценки (5 чисел через пробел): ").split()))

    if len(grades) != 5:
        print("Ошибка: нужно ввести ровно 5 оценок.", file=sys.stderr)
        return None

    return {
        "name": name,
        "group": group,
        "grades": grades,
        "average": sum(grades) / len(grades),
    }


def display_students(students, title="Список студентов"):
    """Отобразить список студентов."""
    if not students:
        print("Список студентов пуст.")
        return

    print(f"\n{title}:")
    print("-" * 60)
    for s in students:
        print(f"{s['name']}: группа {s['group']}, средний балл {s['average']:.2f}")
    print("-" * 60)


def sort_by_average(students):
    """Упорядочить студентов по возрастанию среднего балла."""
    return sorted(students, key=lambda item: item["average"])


def filter_excellent_students(students):
    """Выбрать студентов с оценками 4 и 5."""
    return [s for s in students if all(grade >= 4 for grade in s["grades"])]


def main():
    """Главная функция программы."""
    students = []

    while True:
        print("\nВведите данные студента (или 'exit' для завершения):")
        name = input("Фамилия и инициалы: ")
        if name.lower() == "exit":
            break

        group = input("Номер группы: ")
        grades = list(map(int, input("Оценки (5 чисел через пробел): ").split()))

        if len(grades) != 5:
            print("Ошибка: нужно ввести ровно 5 оценок. Попробуйте снова.")
            continue

        student = {
            "name": name,
            "group": group,
            "grades": grades,
            "average": sum(grades) / len(grades),
        }
        students.append(student)

    if not students:
        print("Данные о студентах не введены.")
        return 1

    display_students(students, "Исходный список студентов")

    # Упорядочить по возрастанию среднего балла
    sorted_students = sort_by_average(students)
    display_students(
        sorted_students, "Список студентов (по возрастанию среднего балла)"
    )

    # Вывести студентов с оценками 4 и 5
    excellent = filter_excellent_students(sorted_students)
    if excellent:
        print("\nСтуденты, имеющие оценки 4 и 5:")
        print("-" * 60)
        for s in excellent:
            print(f"{s['name']}: группа {s['group']}, оценки {s['grades']}")
        print("-" * 60)
    else:
        print("\nСтудентов с оценками 4 и 5 нет.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
