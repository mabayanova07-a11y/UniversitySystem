import pytest

from models.student import Student
from utils.exceptions import InvalidGradeError


def make_student() -> Student:
    return Student(
        "Иванов Иван Иванович",
        "ivanov@example.com",
        "Z-101",
        "ИТ-21",
    )


def test_average_grade() -> None:
    student = make_student()
    student.add_grade("Математика", 5)
    student.add_grade("Математика", 4)
    student.add_grade("Программирование", 3)

    assert student.get_average() == 4.0


@pytest.mark.parametrize("grade", [0, 6, 10, -1])
def test_invalid_grade(grade: int) -> None:
    student = make_student()

    with pytest.raises(InvalidGradeError):
        student.add_grade("Математика", grade)


def test_empty_student_average() -> None:
    assert make_student().get_average() == 0.0


def test_student_sorting() -> None:
    first = make_student()
    second = Student(
        "Петров Пётр Петрович",
        "petrov@example.com",
        "Z-102",
        "ИТ-21",
    )
    first.add_grade("Алгебра", 3)
    second.add_grade("Алгебра", 5)

    assert sorted([second, first]) == [first, second]
