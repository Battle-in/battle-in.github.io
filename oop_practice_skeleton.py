"""
Практика по ООП — заготовка для студентов.
Условия заданий: oop-practice.html
Запуск: python3 oop_practice_skeleton.py
"""


class Student:
    """Задание 1: full_name, group, grades; add_grade, average, is_excellent."""

    def __init__(self, full_name: str, group: str, grades: list[int] | None = None):
        raise NotImplementedError


class Rectangle:
    """Задание 2: width, height; area, perimeter, scale."""

    def __init__(self, width: float, height: float):
        raise NotImplementedError


class ShoppingCart:
    """Задание 3: add_item, remove_item, total_price, __str__."""

    def __init__(self):
        raise NotImplementedError


class CalendarEvent:
    """Задание 4: extend, from_hours (classmethod), is_long (staticmethod)."""

    def __init__(self, title: str, duration_minutes: int):
        raise NotImplementedError


class Book:
    """Задание 5* (по желанию): title, author, is_available."""

    def __init__(self, title: str, author: str, is_available: bool = True):
        raise NotImplementedError


class Library:
    """Задание 5*: add_book, find_by_title, borrow, return_book."""

    def __init__(self):
        raise NotImplementedError


def demo_task_1() -> None:
    print("=== Задание 1 ===")
    # TODO: два студента, оценки, средний балл, is_excellent


def demo_task_2() -> None:
    print("=== Задание 2 ===")
    # TODO: 3x4, area/perimeter, scale(2)


def demo_task_3() -> None:
    print("=== Задание 3 ===")
    # TODO: корзина, print(cart), total_price()


def demo_task_4() -> None:
    print("=== Задание 4 ===")
    # TODO: from_hours, extend, is_long


def demo_task_5() -> None:
    print("=== Задание 5 (опционально) ===")
    # TODO: библиотека, выдача и возврат книги


def main() -> None:
    demo_task_1()
    demo_task_2()
    demo_task_3()
    demo_task_4()
    # demo_task_5()


if __name__ == "__main__":
    main()