import json
from typing import Any

from models.student import Student
from models.teacher import Teacher
from services.manager import UniversityManager


class UniversityEncoder(json.JSONEncoder):
    """Преобразует объекты Student и Teacher в JSON-словари."""

    def default(self, obj: Any) -> Any:
        if isinstance(obj, Student):
            return {
                "type": "Student",
                "full_name": obj.full_name,
                "email": obj.email,
                "student_id": obj.student_id,
                "group": obj.group,
                "grades": obj.grades,
            }

        if isinstance(obj, Teacher):
            return {
                "type": "Teacher",
                "full_name": obj.full_name,
                "email": obj.email,
                "department": obj.department,
                "subjects": obj.subjects,
            }

        return super().default(obj)


def university_decoder(data: dict[str, Any]) -> Any:
    """Восстанавливает объекты моделей из JSON-словарей."""
    object_type = data.get("type")

    if object_type == "Student":
        return Student(
            full_name=data["full_name"],
            email=data["email"],
            student_id=data["student_id"],
            group=data["group"],
            grades=data.get("grades", {}),
        )

    if object_type == "Teacher":
        return Teacher(
            full_name=data["full_name"],
            email=data["email"],
            department=data["department"],
            subjects=data.get("subjects", []),
        )

    return data


def save_university(
    manager: UniversityManager,
    filename: str = "data.json",
) -> None:
    """Сохраняет студентов и преподавателей в JSON."""
    data = {
        "students": list(manager.students.values()),
        "teachers": list(manager.teachers.values()),
    }

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            cls=UniversityEncoder,
            ensure_ascii=False,
            indent=4,
        )


def load_university(
    filename: str = "data.json",
) -> UniversityManager:
    """Загружает данные и восстанавливает объекты классов."""
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file, object_hook=university_decoder)

    manager = UniversityManager()

    for student in data.get("students", []):
        if isinstance(student, Student):
            manager.add_student(student)

    for teacher in data.get("teachers", []):
        if isinstance(teacher, Teacher):
            manager.add_teacher(teacher)

    return manager
