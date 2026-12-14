from collections.abc import Iterable
from statistics import median, stdev
from typing import TypedDict

from models.student import Student


class GroupReport(TypedDict):
    median: float
    stdev: float
    best_subject: str
    worst_subject: str


def group_report(students: Iterable[Student]) -> dict[str, GroupReport]:
    """Формирует статистический отчёт по каждой учебной группе."""
    groups: dict[str, list[Student]] = {}
    for student in students:
        groups.setdefault(student.group, []).append(student)

    result: dict[str, GroupReport] = {}
    for group_name, group_students in groups.items():
        averages = [student.get_average() for student in group_students]
        all_grades = [
            grade
            for student in group_students
            for marks in student.grades.values()
            for grade in marks
        ]

        subject_totals: dict[str, list[int]] = {}
        for student in group_students:
            for subject, marks in student.grades.items():
                subject_totals.setdefault(subject, []).extend(marks)

        subject_averages = {
            subject: sum(marks) / len(marks)
            for subject, marks in subject_totals.items()
            if marks
        }

        if subject_averages:
            best_subject = max(subject_averages, key=subject_averages.get)
            worst_subject = min(subject_averages, key=subject_averages.get)
        else:
            best_subject = "нет данных"
            worst_subject = "нет данных"

        result[group_name] = {
            "median": float(median(averages)) if averages else 0.0,
            "stdev": float(stdev(all_grades)) if len(all_grades) > 1 else 0.0,
            "best_subject": best_subject,
            "worst_subject": worst_subject,
        }

    return result
