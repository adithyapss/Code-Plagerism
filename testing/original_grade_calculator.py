"""
Student Grade Calculator - Original Implementation
Author: Student A
Date: 2026-05-01
"""

class StudentGradeCalculator:
    def __init__(self, student_name, roll_number):
        self.student_name = student_name
        self.roll_number = roll_number
        self.subjects = {}
        self.total_marks = 0
        self.percentage = 0.0
        self.grade = ""

    def add_subject_marks(self, subject_name, marks_obtained, max_marks=100):
        if marks_obtained < 0 or marks_obtained > max_marks:
            raise ValueError("Invalid marks provided")
        self.subjects[subject_name] = {
            'obtained': marks_obtained,
            'max': max_marks
        }

    def calculate_total(self):
        self.total_marks = sum(subj['obtained'] for subj in self.subjects.values())
        return self.total_marks

    def calculate_percentage(self):
        if not self.subjects:
            return 0.0
        total_max = sum(subj['max'] for subj in self.subjects.values())
        self.percentage = (self.total_marks / total_max) * 100
        return round(self.percentage, 2)

    def determine_grade(self):
        if self.percentage >= 90:
            self.grade = "A+"
        elif self.percentage >= 80:
            self.grade = "A"
        elif self.percentage >= 70:
            self.grade = "B"
        elif self.percentage >= 60:
            self.grade = "C"
        elif self.percentage >= 50:
            self.grade = "D"
        else:
            self.grade = "F"
        return self.grade

    def generate_report(self):
        self.calculate_total()
        self.calculate_percentage()
        self.determine_grade()

        report = f"\n{'='*50}\n"
        report += f"STUDENT REPORT CARD\n"
        report += f"{'='*50}\n"
        report += f"Name: {self.student_name}\n"
        report += f"Roll No: {self.roll_number}\n"
        report += f"{'-'*50}\n"

        for subject, data in self.subjects.items():
            report += f"{subject:20s}: {data['obtained']:3d} / {data['max']}\n"

        report += f"{'-'*50}\n"
        report += f"Total Marks: {self.total_marks}\n"
        report += f"Percentage: {self.percentage}%\n"
        report += f"Grade: {self.grade}\n"
        report += f"{'='*50}\n"

        return report


def main():
    calculator = StudentGradeCalculator("Rahul Sharma", "MCA2024001")
    calculator.add_subject_marks("Data Structures", 85)
    calculator.add_subject_marks("Database Systems", 78)
    calculator.add_subject_marks("Computer Networks", 92)
    calculator.add_subject_marks("Operating Systems", 88)
    calculator.add_subject_marks("Software Engineering", 75)

    print(calculator.generate_report())


if __name__ == "__main__":
    main()
