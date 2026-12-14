from collections.abc import Iterable, Iterator

from models.student import Student
from models.teacher import Teacher
from utils.decorators import log_action
from utils.exceptions import DuplicateIdError, StudentNotFoundError


class UniversityManager:
    """Управляет студентами и преподавателями."""

    def __init__(
        self,
        students: Iterable[Student] | None = None,
        teachers: Iterable[Teacher] | None = None,
    ) -> None:
        self.students: dict[str, Student] = {}
        self.teachers: dict[str, Teacher] = {}
        for student in students or []:
            self.add_student(student)
        for index, teacher in enumerate(teachers or []):
            self.teachers[str(index)] = teacher

    def add_student(self, student: Student) -> None:
        if student.student_id in self.students:
            raise DuplicateIdError(
                f"Студент с номером {student.student_id} уже существует."
            )
        self.students[student.student_id] = student

    def add_teacher(self, teacher: Teacher) -> None:
        teacher_id = str(len(self.teachers) + 1)
        self.teachers[teacher_id] = teacher

    def get_student(self, student_id: str) -> Student:
        try:
            return self.students[student_id]
        except KeyError as error:
            raise StudentNotFoundError(
                f"Студент с номером {student_id} не найден."
            ) from error

    @log_action
    def add_grade(self, student_id: str, subject: str, grade: int) -> str:
        student = self.get_student(student_id)
        student.add_grade(subject, grade)
        return (
            f"Оценка {grade} по предмету «{subject}» добавлена "
            f"студенту {student.full_name}."
        )

    @log_action
    def remove_student(self, student_id: str) -> str:
        student = self.get_student(student_id)
        del self.students[student_id]
        return f"Студент {student.full_name} удалён."

    def iter_at_risk_students(
        self,
        threshold: float = 3.0,
    ) -> Iterator[Student]:
        """Лениво возвращает студентов со средним баллом ниже порога."""
        for student in self.students.values():
            if student.get_average() < threshold:
                yield student
