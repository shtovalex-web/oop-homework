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

Запуск:

```bash
python main.py
python -m unittest tests.test_inheritance -v
```
