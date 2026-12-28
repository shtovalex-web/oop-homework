# Домашнее задание: ООП

Решение практического задания Netology «ООП: наследование, инкапсуляция и полиморфизм».

## Задание № 1. Наследование

- `Student` оставлен без изменений относительно квиза.
- `Mentor` стал родительским классом: имя, фамилия и список закреплённых курсов задаются в нём.
- `Lecturer` и `Reviewer` наследуют `Mentor`.

Проверка:

```python
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)     # []
print(reviewer.courses_attached)     # []
```

## Задание № 2. Атрибуты и взаимодействие классов

- Оценки студентам за домашние задания выставляет только `Reviewer.rate_hw`.
- У `Lecturer` есть словарь `grades`: ключ — курс, значение — список оценок.
- Студент выставляет оценку лектору методом `rate_lecture`.
- Оценка сохраняется, только если лектор закреплён за курсом и студент записан на этот курс. Иначе метод возвращает `Ошибка`.

Проверка:

```python
print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))    # Ошибка
print(student.rate_lecture(lecturer, 'C++', 8))     # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка
print(lecturer.grades)                              # {'Python': [7]}
```

## Задание № 3. Полиморфизм и магические методы

- У всех классов перегружен `__str__`.
- Лекторы сравниваются по средней оценке за лекции.
- Студенты сравниваются по средней оценке за домашние задания.

## Задание № 4. Полевые испытания

- Созданы по 2 экземпляра `Student`, `Mentor`, `Lecturer` и `Reviewer`.
- Вызваны методы `add_courses`, `rate_hw` и `rate_lecture`, а также печать и сравнение объектов.
- `average_hw_grade(students, course)` считает среднюю оценку студентов по курсу.
- `average_lecture_grade(lecturers, course)` считает среднюю оценку лекторов по курсу.

Запуск:

```bash
python main.py
python -m unittest discover -s tests -v
```
