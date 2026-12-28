# Домашнее задание: ООП — наследование
# Оформление как в конспекте лекции: классы, методы, проверка внизу файла.


class Student:
    """Студент: имя, фамилия, пол, курсы и оценки за домашние задания."""

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        # Добавляем уже пройденный курс
        self.finished_courses.append(course_name)


class Mentor:
    """Родительский класс преподавателя: имя, фамилия и закреплённые курсы."""

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    """Лектор. Наследует имя, фамилию и закреплённые курсы от Mentor."""


class Reviewer(Mentor):
    """Проверяющий. Наследует имя, фамилию и закреплённые курсы от Mentor."""


# Задание № 1. Наследование
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)  # []
print(reviewer.courses_attached)  # []
