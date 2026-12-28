"""Тесты задания № 2: оценки студентам и лекторам."""

import unittest

from main import Lecturer, Mentor, Reviewer, Student


class TestReviewerRateHw(unittest.TestCase):
    """Проверяет, что оценки студентам выставляет только Reviewer."""

    def setUp(self) -> None:
        self.student = Student("Алёхина", "Ольга", "Ж")
        self.student.courses_in_progress += ["Python", "Java"]
        self.reviewer = Reviewer("Пётр", "Петров")
        self.reviewer.courses_attached += ["Python", "C++"]
        self.lecturer = Lecturer("Иван", "Иванов")
        self.lecturer.courses_attached += ["Python", "C++"]

    def test_only_reviewer_can_rate_homework(self) -> None:
        self.assertTrue(hasattr(Reviewer, "rate_hw"))
        self.assertFalse(hasattr(Mentor, "rate_hw"))
        self.assertFalse(hasattr(Lecturer, "rate_hw"))

    def test_reviewer_adds_homework_grades(self) -> None:
        self.assertIsNone(self.reviewer.rate_hw(self.student, "Python", 10))
        self.assertIsNone(self.reviewer.rate_hw(self.student, "Python", 8))
        self.assertEqual(self.student.grades, {"Python": [10, 8]})

    def test_reviewer_returns_error_for_unattached_course(self) -> None:
        self.assertEqual(self.reviewer.rate_hw(self.student, "Java", 9), "Ошибка")
        self.assertEqual(self.student.grades, {})


class TestStudentRateLecture(unittest.TestCase):
    """Проверяет выставление оценок лекторам."""

    def setUp(self) -> None:
        self.lecturer = Lecturer("Иван", "Иванов")
        self.reviewer = Reviewer("Пётр", "Петров")
        self.student = Student("Алёхина", "Ольга", "Ж")
        self.student.courses_in_progress += ["Python", "Java"]
        self.lecturer.courses_attached += ["Python", "C++"]
        self.reviewer.courses_attached += ["Python", "C++"]

    def test_lecturer_starts_with_empty_grades(self) -> None:
        self.assertEqual(self.lecturer.grades, {})

    def test_successful_lecture_grade(self) -> None:
        self.assertIsNone(self.student.rate_lecture(self.lecturer, "Python", 7))
        self.assertEqual(self.lecturer.grades, {"Python": [7]})

    def test_lecture_grades_are_appended(self) -> None:
        self.student.rate_lecture(self.lecturer, "Python", 7)
        self.student.rate_lecture(self.lecturer, "Python", 9)
        self.assertEqual(self.lecturer.grades, {"Python": [7, 9]})

    def test_error_if_lecturer_is_not_attached_to_course(self) -> None:
        self.assertEqual(self.student.rate_lecture(self.lecturer, "Java", 8), "Ошибка")
        self.assertEqual(self.lecturer.grades, {})

    def test_error_if_student_is_not_enrolled(self) -> None:
        self.assertEqual(self.student.rate_lecture(self.lecturer, "C++", 8), "Ошибка")
        self.assertEqual(self.lecturer.grades, {})

    def test_error_if_target_is_reviewer(self) -> None:
        self.assertEqual(self.student.rate_lecture(self.reviewer, "Python", 6), "Ошибка")

    def test_assignment_example(self) -> None:
        self.assertIsNone(self.student.rate_lecture(self.lecturer, "Python", 7))
        self.assertEqual(self.student.rate_lecture(self.lecturer, "Java", 8), "Ошибка")
        self.assertEqual(self.student.rate_lecture(self.lecturer, "C++", 8), "Ошибка")
        self.assertEqual(self.student.rate_lecture(self.reviewer, "Python", 6), "Ошибка")
        self.assertEqual(self.lecturer.grades, {"Python": [7]})


if __name__ == "__main__":
    unittest.main()
