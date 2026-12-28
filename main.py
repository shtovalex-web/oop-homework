# Домашнее задание: ООП — наследование, взаимодействие классов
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

    def rate_lecture(self, lecturer, course, grade):
        # Оценку лектору можно поставить, только если это Lecturer,
        # лектор закреплён за курсом и студент записан на этот курс
        if (
            isinstance(lecturer, Lecturer)
            and course in lecturer.courses_attached
            and course in self.courses_in_progress
        ):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'


class Mentor:
    """Родительский класс преподавателя: имя, фамилия и закреплённые курсы."""

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    """Лектор. Кроме данных Mentor хранит оценки за лекции."""

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}


class Reviewer(Mentor):
    """Проверяющий. Оценки студентам за домашние задания ставит только он."""

    def rate_hw(self, student, course, grade):
        # Оценка сохраняется, если проверяющий и студент связаны с этим курсом
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
        ):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


# Задание № 1. Наследование
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)  # []
print(reviewer.courses_attached)  # []

# Задание № 2. Атрибуты и взаимодействие классов
student = Student('Алёхина', 'Ольга', 'Ж')
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'C++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка
print(lecturer.grades)  # {'Python': [7]}
