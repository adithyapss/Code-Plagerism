"""
Grade Management System - Functional Approach
Author: Student D
Date: 2026-05-04
"""

import json
from collections import namedtuple

Student = namedtuple('Student', ['name', 'roll_number'])

GRADE_BOUNDARIES = {
    'A+': (90, 100), 'A': (80, 89), 'B': (70, 79),
    'C': (60, 69), 'D': (50, 59), 'F': (0, 49)
}

def validate_marks(marks, max_marks=100):
    if marks < 0 or marks > max_marks:
        raise ValueError(f"Marks {marks} out of range [0, {max_marks}]")
    return True

def calculate_percentage(obtained, total):
    if total == 0:
        return 0.0
    return round((obtained / total) * 100, 2)

def get_grade_from_percentage(percentage):
    for grade, (low, high) in GRADE_BOUNDARIES.items():
        if low <= percentage <= high:
            return grade
    return "F"

def format_report_line(label, value, width=50):
    return f"{label}: {value}"

def generate_student_report(student_data, subjects_data):
    student = Student(**student_data)

    total_obtained = 0
    total_possible = 0
    subject_lines = []

    for subj in subjects_data:
        validate_marks(subj['marks'], subj.get('max', 100))
        total_obtained += subj['marks']
        total_possible += subj.get('max', 100)
        subject_lines.append(
            f"{subj['name']:20s}: {subj['marks']:3d} / {subj.get('max', 100)}"
        )

    percentage = calculate_percentage(total_obtained, total_possible)
    grade = get_grade_from_percentage(percentage)

    report_parts = [
        "=" * 50,
        "STUDENT REPORT CARD",
        "=" * 50,
        format_report_line("Name", student.name),
        format_report_line("Roll No", student.roll_number),
        "-" * 50,
        *subject_lines,
        "-" * 50,
        format_report_line("Total Marks", total_obtained),
        format_report_line("Percentage", f"{percentage}%"),
        format_report_line("Grade", grade),
        "=" * 50
    ]

    return "\n".join(report_parts)

def main():
    student_info = {"name": "Neha Gupta", "roll_number": "MCA2024004"}
    subjects = [
        {"name": "Data Structures", "marks": 85},
        {"name": "Database Systems", "marks": 78},
        {"name": "Computer Networks", "marks": 92},
        {"name": "Operating Systems", "marks": 88},
        {"name": "Software Engineering", "marks": 75}
    ]

    print(generate_student_report(student_info, subjects))


if __name__ == "__main__":
    main()
