import json
from pathlib import Path

from models.student import Student
from models.teacher import Teacher
from services.analytics import group_report
from services.manager import UniversityManager
from services.storage import load_university, save_university
from utils.exceptions import UniversityError

DATA_FILE = "data.json"


def print_menu() -> None:
    print("\n=== Система мониторинга успеваемости ===")
    print("1. Добавить студента")
    print("2. Добавить преподавателя")
    print("3. Показать студентов")
    print("4. Добавить оценку")
    print("5. Удалить студента")
    print("6. Показать студентов группы риска")
    print("7. Отчёт по группам")
    print("8. Сохранить данные")
    print("9. Загрузить данные")
    print("0. Выход")


def show_students(manager: UniversityManager) -> None:
    if not manager.students:
        print("Студентов пока нет.")
        return

    for student in sorted(manager.students.values()):
        print(student)


def main() -> None:
    if Path(DATA_FILE).exists():
        try:
            manager = load_university(DATA_FILE)
            print("Данные успешно загружены.")
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(f"Не удалось загрузить данные: {error}")
            manager = UniversityManager()
    else:
        manager = UniversityManager()

    while True:
        print_menu()
        choice = input("Выберите пункт: ").strip()

        try:
            if choice == "1":
                student = Student(
                    input("ФИО: "),
                    input("Email: "),
                    input("Номер зачётной книжки: "),
                    input("Группа: "),
                )
                manager.add_student(student)
                print("Студент добавлен.")

            elif choice == "2":
                teacher = Teacher(
                    input("ФИО: "),
                    input("Email: "),
                    input("Кафедра: "),
                    [
                        subject.strip()
                        for subject in input(
                            "Дисциплины через запятую: "
                        ).split(",")
                        if subject.strip()
                    ],
                )
                manager.add_teacher(teacher)
                print("Преподаватель добавлен.")

            elif choice == "3":
                show_students(manager)

            elif choice == "4":
                student_id = input("Номер зачётной книжки: ")
                subject = input("Предмет: ")
                grade = int(input("Оценка (1–5): "))
                print(manager.add_grade(student_id, subject, grade))

            elif choice == "5":
                student_id = input("Номер зачётной книжки: ")
                print(manager.remove_student(student_id))

            elif choice == "6":
                value = input(
                    "Порог среднего балла (по умолчанию 3.0): "
                ).strip()
                threshold = float(value) if value else 3.0
                students = manager.iter_at_risk_students(threshold)
                found = False
                for student in students:
                    print(student)
                    found = True
                if not found:
                    print("Студентов группы риска нет.")

            elif choice == "7":
                reports = group_report(manager.students.values())
                if not reports:
                    print("Нет данных для отчёта.")
                for group, report in reports.items():
                    print(f"\nГруппа: {group}")
                    print(f"Медианный балл: {report['median']:.2f}")
                    print(
                        "Стандартное отклонение оценок: "
                        f"{report['stdev']:.2f}"
                    )
                    print(f"Лучший предмет: {report['best_subject']}")
                    print(f"Худший предмет: {report['worst_subject']}")

            elif choice == "8":
                save_university(manager, DATA_FILE)
                print("Данные сохранены.")

            elif choice == "9":
                manager = load_university(DATA_FILE)
                print("Данные загружены.")

            elif choice == "0":
                save_university(manager, DATA_FILE)
                print("Данные сохранены. Работа завершена.")
                break

            else:
                print("Неизвестный пункт меню.")

        except UniversityError as error:
            print(f"Ошибка системы: {error}")
        except (ValueError, OSError, json.JSONDecodeError) as error:
            print(f"Ошибка ввода или файла: {error}")


if __name__ == "__main__":
    main()
