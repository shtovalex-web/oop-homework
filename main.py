# Домашнее задание: ООП — наследование, взаимодействие классов, полиморфизм
# Оформление как в конспекте лекции: классы, методы, проверка внизу файла.


def average_grade(grades):
    # Считаем среднюю оценку по всем курсам словаря grades
    all_grades = []
    for course_grades in grades.values():
        all_grades += course_grades
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)


def average_hw_grade(students, course):
    # Средняя оценка за домашние задания всех студентов по одному курсу
    course_grades = []
    for student in students:
        if course in student.grades:
            course_grades += student.grades[course]
    if not course_grades:
        return 0
    return sum(course_grades) / len(course_grades)


def average_lecture_grade(lecturers, course):
    # Средняя оценка за лекции всех лекторов по одному курсу
    course_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            course_grades += lecturer.grades[course]
    if not course_grades:
        return 0
    return sum(course_grades) / len(course_grades)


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

    def __str__(self):
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished_courses = ', '.join(self.finished_courses)
        average = average_grade(self.grades)
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания: {average:.1f}\n'
            f'Курсы в процессе изучения: {courses_in_progress}\n'
            f'Завершенные курсы: {finished_courses}'
        )

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return average_grade(self.grades) == average_grade(other.grades)

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return average_grade(self.grades) < average_grade(other.grades)

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return average_grade(self.grades) > average_grade(other.grades)

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return average_grade(self.grades) <= average_grade(other.grades)

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return average_grade(self.grades) >= average_grade(other.grades)


class Mentor:
    """Родительский класс преподавателя: имя, фамилия и закреплённые курсы."""

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer(Mentor):
    """Лектор. Кроме данных Mentor хранит оценки за лекции."""

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        average = average_grade(self.grades)
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за лекции: {average:.1f}'
        )

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return average_grade(self.grades) == average_grade(other.grades)

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return average_grade(self.grades) < average_grade(other.grades)

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return average_grade(self.grades) > average_grade(other.grades)

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return average_grade(self.grades) <= average_grade(other.grades)

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return average_grade(self.grades) >= average_grade(other.grades)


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

# Задание № 3. Полиморфизм и магические методы
some_reviewer = Reviewer('Some', 'Buddy')
some_lecturer = Lecturer('Some', 'Buddy')
some_lecturer.grades = {'Python': [10, 10, 9, 10, 10, 10, 10, 10, 10, 10]}
some_student = Student('Ruoy', 'Eman', 'М')
some_student.grades = {'Python': [10, 10, 9, 10, 10, 10, 10, 10, 10, 10]}
some_student.courses_in_progress = ['Python', 'Git']
some_student.finished_courses = ['Введение в программирование']

print(some_reviewer)
print(some_lecturer)
print(some_student)
print(some_lecturer > Lecturer('Пётр', 'Петров'))
print(some_student > Student('Ольга', 'Алёхина', 'Ж'))

# Задание № 4. Полевые испытания
student_1 = Student('Ruoy', 'Eman', 'М')
student_2 = Student('Ольга', 'Алёхина', 'Ж')
lecturer_1 = Lecturer('Иван', 'Иванов')
lecturer_2 = Lecturer('Анна', 'Смирнова')
reviewer_1 = Reviewer('Пётр', 'Петров')
reviewer_2 = Reviewer('Мария', 'Кузнецова')
mentor_1 = Mentor('Сергей', 'Сергеев')
mentor_2 = Mentor('Елена', 'Орлова')

student_1.courses_in_progress += ['Python', 'Git']
student_2.courses_in_progress += ['Python', 'Git']
student_1.add_courses('Введение в программирование')
student_2.add_courses('Введение в программирование')

lecturer_1.courses_attached += ['Python', 'Git']
lecturer_2.courses_attached += ['Python', 'Git']
reviewer_1.courses_attached += ['Python', 'Git']
reviewer_2.courses_attached += ['Python', 'Git']

reviewer_1.rate_hw(student_1, 'Python', 10)
reviewer_1.rate_hw(student_1, 'Python', 8)
reviewer_2.rate_hw(student_2, 'Python', 9)
reviewer_2.rate_hw(student_2, 'Git', 7)

student_1.rate_lecture(lecturer_1, 'Python', 10)
student_1.rate_lecture(lecturer_1, 'Git', 8)
student_2.rate_lecture(lecturer_2, 'Python', 9)
student_2.rate_lecture(lecturer_2, 'Git', 7)

print(student_1)
print(student_2)
print(lecturer_1)
print(lecturer_2)
print(reviewer_1)
print(reviewer_2)
print(mentor_1)
print(mentor_2)
print(student_1 > student_2)
print(lecturer_1 > lecturer_2)
print(average_hw_grade([student_1, student_2], 'Python'))
print(average_lecture_grade([lecturer_1, lecturer_2], 'Python'))
