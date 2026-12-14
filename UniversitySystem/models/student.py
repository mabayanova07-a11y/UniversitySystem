
from models.person import Person
from utils.exceptions import InvalidGradeError


class Student(Person):
    """Студент университета."""

    def __init__(
        self,
        full_name: str,
        email: str,
        student_id: str,
        group: str,
        grades: dict[str, list[int]] | None = None,
    ) -> None:
        super().__init__(full_name, email)
        if not student_id.strip():
            raise ValueError("Номер зачётной книжки не может быть пустым.")
        if not group.strip():
            raise ValueError("Название группы не может быть пустым.")
        self.student_id = student_id.strip()
        self.group = group.strip()
        self.grades: dict[str, list[int]] = {}
        if grades:
            for subject, marks in grades.items():
                for grade in marks:
                    self.add_grade(subject, grade)

    def add_grade(self, subject: str, grade: int) -> None:
        invalid_type = not isinstance(grade, int) or isinstance(grade, bool)
        if invalid_type or not 1 <= grade <= 5:
            raise InvalidGradeError(
                "Оценка должна быть целым числом от 1 до 5."
            )
        if not subject or not subject.strip():
            raise ValueError("Название предмета не может быть пустым.")
        subject = subject.strip()
        self.grades.setdefault(subject, []).append(grade)

    def get_average(self) -> float:
        all_grades = [
            grade
            for marks in self.grades.values()
            for grade in marks
        ]
        if not all_grades:
            return 0.0
        return sum(all_grades) / len(all_grades)

    def get_info(self) -> str:
        return (
            f"{self.full_name}, зачётная книжка: {self.student_id}, "
            f"группа: {self.group}, средний балл: {self.get_average():.2f}"
        )

    def __str__(self) -> str:
        return self.get_info()

    def __repr__(self) -> str:
        return (
            f"Student(full_name={self.full_name!r}, email={self.email!r}, "
            f"student_id={self.student_id!r}, group={self.group!r}, "
            f"grades={self.grades!r})"
        )

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average() < other.get_average()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average() == other.get_average()
