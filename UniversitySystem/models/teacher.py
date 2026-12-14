
from models.person import Person


class Teacher(Person):
    """Преподаватель университета."""

    def __init__(
        self,
        full_name: str,
        email: str,
        department: str,
        subjects: list[str] | None = None,
    ) -> None:
        super().__init__(full_name, email)
        if not department.strip():
            raise ValueError("Название кафедры не может быть пустым.")
        self.department = department.strip()
        self.subjects = [
            subject.strip()
            for subject in (subjects or [])
            if subject.strip()
        ]

    def get_info(self) -> str:
        subjects = ", ".join(self.subjects) if self.subjects else "не указаны"
        return (
            f"{self.full_name}, кафедра: {self.department}, "
            f"дисциплины: {subjects}"
        )

    def __str__(self) -> str:
        return self.get_info()

    def __repr__(self) -> str:
        return (
            f"Teacher(full_name={self.full_name!r}, email={self.email!r}, "
            f"department={self.department!r}, subjects={self.subjects!r})"
        )
