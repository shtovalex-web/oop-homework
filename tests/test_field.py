"""Тесты задания № 4: средние оценки по курсу."""

import unittest

from main import Lecturer, Student, average_hw_grade, average_lecture_grade


class TestCourseAverages(unittest.TestCase):
    """Проверяет подсчёт средних оценок студентов и лекторов по курсу."""

    def test_average_hw_grade_counts_all_student_grades_for_course(self) -> None:
        first = Student("Ruoy", "Eman", "М")
        second = Student("Ольга", "Алёхина", "Ж")
        first.grades = {"Python": [10, 8], "Git": [5]}
        second.grades = {"Python": [6]}

        self.assertEqual(average_hw_grade([first, second], "Python"), 8)

    def test_average_hw_grade_returns_zero_without_grades(self) -> None:
        student = Student("Ruoy", "Eman", "М")
        self.assertEqual(average_hw_grade([student], "Python"), 0)
        self.assertEqual(average_hw_grade([], "Python"), 0)

    def test_average_lecture_grade_counts_all_lecturer_grades_for_course(self) -> None:
        first = Lecturer("Иван", "Иванов")
        second = Lecturer("Пётр", "Петров")
        first.grades = {"Python": [9, 7], "Git": [10]}
        second.grades = {"Python": [8]}

        self.assertEqual(average_lecture_grade([first, second], "Python"), 8)

    def test_average_lecture_grade_returns_zero_without_grades(self) -> None:
        lecturer = Lecturer("Иван", "Иванов")
        self.assertEqual(average_lecture_grade([lecturer], "Python"), 0)
        self.assertEqual(average_lecture_grade([], "Python"), 0)


if __name__ == "__main__":
    unittest.main()
