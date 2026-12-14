import re
from abc import ABC, abstractmethod


class Person(ABC):
    """Абстрактный базовый класс человека."""

    EMAIL_PATTERN = re.compile(
        r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    )

    def __init__(self, full_name: str, email: str) -> None:
        self.full_name = full_name
        self.email = email

    @property
    def full_name(self) -> str:
        return self._full_name

    @full_name.setter
    def full_name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("ФИО не может быть пустым.")
        self._full_name = " ".join(value.split())

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        if (
            not isinstance(value, str)
            or not self.EMAIL_PATTERN.match(value.strip())
        ):
            raise ValueError("Некорректный формат email.")
        self._email = value.strip()

    @abstractmethod
    def get_info(self) -> str:
        """Возвращает краткую информацию о человеке."""
        raise NotImplementedError
