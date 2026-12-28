"""Тесты задания № 1: наследование Lecturer и Reviewer от Mentor."""

import unittest

from main import Lecturer, Mentor, Reviewer


class TestInheritance(unittest.TestCase):
    """Проверяет, что дочерние классы наследуют атрибуты родителя."""

    def test_lecturer_is_mentor(self) -> None:
        lecturer = Lecturer("Иван", "Иванов")
        self.assertIsInstance(lecturer, Mentor)

    def test_reviewer_is_mentor(self) -> None:
        reviewer = Reviewer("Пётр", "Петров")
        self.assertIsInstance(reviewer, Mentor)

    def test_inherited_attributes_are_initialized(self) -> None:
        lecturer = Lecturer("Иван", "Иванов")
        reviewer = Reviewer("Пётр", "Петров")

        self.assertEqual(lecturer.name, "Иван")
        self.assertEqual(lecturer.surname, "Иванов")
        self.assertEqual(lecturer.courses_attached, [])

        self.assertEqual(reviewer.name, "Пётр")
        self.assertEqual(reviewer.surname, "Петров")
        self.assertEqual(reviewer.courses_attached, [])

    def test_courses_attached_are_not_shared(self) -> None:
        lecturer = Lecturer("Иван", "Иванов")
        reviewer = Reviewer("Пётр", "Петров")

        lecturer.courses_attached.append("Python")

        self.assertEqual(lecturer.courses_attached, ["Python"])
        self.assertEqual(reviewer.courses_attached, [])


if __name__ == "__main__":
    unittest.main()
