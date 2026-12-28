"""Тесты задания № 3: __str__ и сравнение по средней оценке."""

import unittest

from main import Lecturer, Reviewer, Student


class TestStr(unittest.TestCase):
    """Проверяет строковое представление всех классов."""

    def test_reviewer_str(self) -> None:
        reviewer = Reviewer("Some", "Buddy")
        self.assertEqual(str(reviewer), "Имя: Some\nФамилия: Buddy")

    def test_lecturer_str(self) -> None:
        lecturer = Lecturer("Some", "Buddy")
        lecturer.grades = {"Python": [10, 9, 10, 10, 10]}
        self.assertEqual(
            str(lecturer),
            "Имя: Some\nФамилия: Buddy\nСредняя оценка за лекции: 9.8",
        )

    def test_student_str(self) -> None:
        student = Student("Ruoy", "Eman", "М")
        student.grades = {"Python": [10, 9, 10, 10, 10]}
        student.courses_in_progress = ["Python", "Git"]
        student.finished_courses = ["Введение в программирование"]
        self.assertEqual(
            str(student),
            "Имя: Ruoy\n"
            "Фамилия: Eman\n"
            "Средняя оценка за домашние задания: 9.8\n"
            "Курсы в процессе изучения: Python, Git\n"
            "Завершенные курсы: Введение в программирование",
        )


class TestComparison(unittest.TestCase):
    """Проверяет сравнение лекторов и студентов по средней оценке."""

    def test_lecturers_compare_by_average_lecture_grade(self) -> None:
        better = Lecturer("Иван", "Иванов")
        worse = Lecturer("Пётр", "Петров")
        better.grades = {"Python": [10, 9]}
        worse.grades = {"Python": [7, 8]}

        self.assertTrue(better > worse)
        self.assertTrue(worse < better)
        self.assertFalse(better == worse)

    def test_students_compare_by_average_homework_grade(self) -> None:
        better = Student("Ruoy", "Eman", "М")
        worse = Student("Ольга", "Алёхина", "Ж")
        better.grades = {"Python": [10, 10]}
        worse.grades = {"Python": [6, 8]}

        self.assertTrue(better > worse)
        self.assertTrue(worse < better)
        self.assertTrue(better != worse)

    def test_equal_average_grades(self) -> None:
        first = Lecturer("Иван", "Иванов")
        second = Lecturer("Пётр", "Петров")
        first.grades = {"Python": [8, 10]}
        second.grades = {"Git": [9, 9]}

        self.assertTrue(first == second)
        self.assertFalse(first > second)
        self.assertFalse(first < second)


if __name__ == "__main__":
    unittest.main()
