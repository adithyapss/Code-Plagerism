"""
Academic Performance Evaluator
Author: Student C
Date: 2026-05-03
"""

from dataclasses import dataclass
from typing import Dict, List

@dataclass
class SubjectRecord:
    subject_name: str
    marks: int
    maximum: int = 100

class AcademicEvaluator:
    GRADE_SCALE = [
        (90, "A+"), (80, "A"), (70, "B"),
        (60, "C"), (50, "D"), (0, "F")
    ]

    def __init__(self, student_info: Dict[str, str]):
        self.info = student_info
        self.records: List[SubjectRecord] = []

    def register_subject(self, record: SubjectRecord):
        if not 0 <= record.marks <= record.maximum:
            raise ValueError("Marks out of valid range")
        self.records.append(record)

    def get_aggregate(self) -> int:
        return sum(r.marks for r in self.records)

    def get_aggregate_max(self) -> int:
        return sum(r.maximum for r in self.records)

    def get_performance_ratio(self) -> float:
        if not self.records:
            return 0.0
        return round((self.get_aggregate() / self.get_aggregate_max()) * 100, 2)

    def evaluate_grade(self, ratio: float) -> str:
        for threshold, grade in self.GRADE_SCALE:
            if ratio >= threshold:
                return grade
        return "F"

    def build_report(self) -> str:
        ratio = self.get_performance_ratio()
        grade = self.evaluate_grade(ratio)
        total = self.get_aggregate()

        lines = [
            "=" * 50,
            "STUDENT REPORT CARD",
            "=" * 50,
            f"Name: {self.info.get('name', 'N/A')}",
            f"Roll No: {self.info.get('roll', 'N/A')}",
            "-" * 50
        ]

        for rec in self.records:
            lines.append(f"{rec.subject_name:20s}: {rec.marks:3d} / {rec.maximum}")

        lines.extend([
            "-" * 50,
            f"Total Marks: {total}",
            f"Percentage: {ratio}%",
            f"Grade: {grade}",
            "=" * 50
        ])

        return "\n".join(lines)


def run_demo():
    evaluator = AcademicEvaluator({"name": "Amit Kumar", "roll": "MCA2024003"})
    evaluator.register_subject(SubjectRecord("Data Structures", 85))
    evaluator.register_subject(SubjectRecord("Database Systems", 78))
    evaluator.register_subject(SubjectRecord("Computer Networks", 92))
    evaluator.register_subject(SubjectRecord("Operating Systems", 88))
    evaluator.register_subject(SubjectRecord("Software Engineering", 75))

    print(evaluator.build_report())


if __name__ == "__main__":
    run_demo()
