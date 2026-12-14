class UniversityError(Exception):
    """Базовая ошибка системы университета."""


class InvalidGradeError(UniversityError):
    """Передана недопустимая оценка."""


class StudentNotFoundError(UniversityError):
    """Студент не найден."""


class DuplicateIdError(UniversityError):
    """Идентификатор студента уже существует."""
