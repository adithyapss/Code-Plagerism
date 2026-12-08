"""
Student Marks Processor - Modified Version
Author: Student B
Date: 2026-05-02
"""

class MarksProcessor:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.courses = {}
        self.total = 0
        self.pct = 0.0
        self.letter_grade = ""

    def add_course_score(self, course, score, full_marks=100):
        if score < 0 or score > full_marks:
            raise ValueError("Invalid marks provided")
        self.courses[course] = {
            'score': score,
            'full': full_marks
        }

    def compute_total(self):
        self.total = sum(course['score'] for course in self.courses.values())
        return self.total

    def compute_percentage(self):
        if not self.courses:
            return 0.0
        maximum = sum(course['full'] for course in self.courses.values())
        self.pct = (self.total / maximum) * 100
        return round(self.pct, 2)

    def assign_grade(self):
        if self.pct >= 90:
            self.letter_grade = "A+"
        elif self.pct >= 80:
            self.letter_grade = "A"
        elif self.pct >= 70:
            self.letter_grade = "B"
        elif self.pct >= 60:
            self.letter_grade = "C"
        elif self.pct >= 50:
            self.letter_grade = "D"
        else:
            self.letter_grade = "F"
        return self.letter_grade

    def create_report(self):
        self.compute_total()
        self.compute_percentage()
        self.assign_grade()

        result = f"\n{'='*50}\n"
        result += f"STUDENT REPORT CARD\n"
        result += f"{'='*50}\n"
        result += f"Name: {self.name}\n"
        result += f"Roll No: {self.roll_no}\n"
        result += f"{'-'*50}\n"

        for course, data in self.courses.items():
            result += f"{course:20s}: {data['score']:3d} / {data['full']}\n"

        result += f"{'-'*50}\n"
        result += f"Total Marks: {self.total}\n"
        result += f"Percentage: {self.pct}%\n"
        result += f"Grade: {self.letter_grade}\n"
        result += f"{'='*50}\n"

        return result


def main():
    processor = MarksProcessor("Priya Patel", "MCA2024002")
    processor.add_course_score("Data Structures", 85)
    processor.add_course_score("Database Systems", 78)
    processor.add_course_score("Computer Networks", 92)
    processor.add_course_score("Operating Systems", 88)
    processor.add_course_score("Software Engineering", 75)

    print(processor.create_report())


if __name__ == "__main__":
    main()
