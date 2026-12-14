import json

from models.student import Student
from models.teacher import Teacher
from services.manager import UniversityManager
from services.storage import (
    UniversityEncoder,
    load_university,
    save_university,
    university_decoder,
)


def test_serialization_round_trip(tmp_path) -> None:
    student = Student(
        "Иванов Иван Иванович",
        "ivanov@example.com",
        "Z-101",
        "ИТ-21",
    )
    student.add_grade("Математика", 5)
    teacher = Teacher(
        "Сидоров Сергей Петрович",
        "sidorov@example.com",
        "Кафедра информатики",
        ["Математика"],
    )

    manager = UniversityManager()
    manager.add_student(student)
    manager.add_teacher(teacher)

    filename = tmp_path / "university.json"
    save_university(manager, str(filename))
    restored = load_university(str(filename))

    restored_student = restored.students["Z-101"]
    assert isinstance(restored_student, Student)
    assert restored_student.grades == {"Математика": [5]}
    assert restored_student.get_average() == 5.0

    restored_teacher = next(iter(restored.teachers.values()))
    assert isinstance(restored_teacher, Teacher)
    assert restored_teacher.subjects == ["Математика"]


def test_encoder_and_object_hook_restore_classes() -> None:
    student = Student(
        "Иванов Иван Иванович",
        "ivanov@example.com",
        "Z-101",
        "ИТ-21",
    )
    encoded = json.dumps(student, cls=UniversityEncoder)
    restored = json.loads(encoded, object_hook=university_decoder)

    assert isinstance(restored, Student)
    assert restored.student_id == "Z-101"
