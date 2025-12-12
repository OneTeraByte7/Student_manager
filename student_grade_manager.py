import os
from dataclasses import dataclass


def display_menu():
    print("\n" + "=" * 50)
    print("   STUDENT GRADE MANAGER SYSTEM")
    print("=" * 50)
    print("1. Add Student Record")
    print("2. View All Students")
    print("3. Search Student by Roll Number")
    print("4. Calculate Average Grade")
    print("5. Delete Student Record")
    print("6. Exit")
    print("=" * 50)


def get_grade(marks):
    try:
        marks = float(marks)
        if marks < 0 or marks > 100:
            return "Invalid"
        elif marks >= 90:
            return "A+"
        elif marks >= 80:
            return "A"
        elif marks >= 70:
            return "B+"
        elif marks >= 60:
            return "B"
        elif marks >= 50:
            return "C"
        elif marks >= 40:
            return "D"
        else:
            return "F"
    except ValueError:
        return "Invalid"


@dataclass
class StudentRecord:
    roll_no: str
    name: str
    marks: float
    grade: str

    @classmethod
    def from_line(cls, line):
        parts = line.strip().split(",")
        if len(parts) != 4:
            raise ValueError("Corrupted record")
        roll_no, name, marks, grade = parts
        return cls(roll_no, name, float(marks), grade)

    def to_line(self):
        return f"{self.roll_no},{self.name},{self.marks},{self.grade}\n"


class StudentGradeManager:
    def __init__(self, data_file="students.txt"):
        self.data_file = data_file

    def read_records(self):
        records = []
        if not os.path.exists(self.data_file):
            return records
        try:
            with open(self.data_file, "r") as file:
                for line in file:
                    if line.strip():
                        try:
                            records.append(StudentRecord.from_line(line))
                        except ValueError:
                            print("Warning: Skipping corrupted line")
            return records
        except IOError as e:
            print(f"Error: Unable to read file - {e}")
            return []

    def write_records(self, records):
        try:
            with open(self.data_file, "w") as file:
                for record in records:
                    file.write(record.to_line())
        except IOError as e:
            print(f"Error: Unable to write to file - {e}")

    def append_record(self, record):
        try:
            with open(self.data_file, "a") as file:
                file.write(record.to_line())
        except IOError as e:
            print(f"Error: Unable to write to file - {e}")

    def find_record(self, roll_no):
        for record in self.read_records():
            if record.roll_no == roll_no:
                return record
        return None

    def prompt_roll(self):
        while True:
            roll_no = input("Enter Roll Number: ").strip()
            if roll_no:
                return roll_no
            print("Error: Roll number cannot be empty")

    def prompt_name(self):
        while True:
            name = input("Enter Student Name: ").strip()
            if not name:
                print("Error: Name cannot be empty")
                continue
            if not all(c.isalpha() or c.isspace() for c in name):
                print("Error: Name should contain only letters")
                continue
            return name

    def prompt_marks(self):
        while True:
            try:
                value = float(input("Enter Marks (0-100): ").strip())
                if 0 <= value <= 100:
                    return value
                print("Error: Marks must be between 0 and 100")
            except ValueError:
                print("Error: Please enter a valid number")

    def add_student(self):
        try:
            print("\n--- Add New Student ---")
            roll_no = self.prompt_roll()
            if self.find_record(roll_no):
                print(f"Error: Student with roll number {roll_no} already exists")
                return
            name = self.prompt_name()
            marks = self.prompt_marks()
            grade = get_grade(marks)
            if grade == "Invalid":
                print("Error: Unable to determine grade")
                return
            self.append_record(StudentRecord(roll_no, name, marks, grade))
            print("\nStudent record added successfully")
            print(f"Roll No: {roll_no}")
            print(f"Name: {name}")
            print(f"Marks: {marks}")
            print(f"Grade: {grade}")
        except Exception as e:
            print(f"Error: {e}")

    def view_all_students(self):
        records = self.read_records()
        if not records:
            print("\nNo student records found")
            return
        print("\n" + "=" * 70)
        print(f"{'Roll No':<12} {'Name':<25} {'Marks':<10} {'Grade':<10}")
        print("=" * 70)
        for record in records:
            print(f"{record.roll_no:<12} {record.name:<25} {record.marks:<10} {record.grade:<10}")
        print("=" * 70)
        print(f"Total Students: {len(records)}")

    def search_student(self):
        records = self.read_records()
        if not records:
            print("\nNo student records found")
            return
        roll_no = input("\nEnter Roll Number to search: ").strip()
        if not roll_no:
            print("Error: Roll number cannot be empty")
            return
        for record in records:
            if record.roll_no == roll_no:
                print("\n--- Student Found ---")
                print(f"Roll Number: {record.roll_no}")
                print(f"Name: {record.name}")
                print(f"Marks: {record.marks}")
                print(f"Grade: {record.grade}")
                return
        print(f"\nStudent with roll number '{roll_no}' not found")

    def calculate_average(self):
        records = self.read_records()
        if not records:
            print("\nNo student records found")
            return
        total = 0
        count = 0
        for record in records:
            total += record.marks
            count += 1
        if count == 0:
            print("\nNo valid student records found")
            return
        average = total / count
        avg_grade = get_grade(average)
        print("\n--- Class Statistics ---")
        print(f"Total Students: {count}")
        print(f"Average Marks: {average:.2f}")
        print(f"Average Grade: {avg_grade}")

    def delete_student(self):
        records = self.read_records()
        if not records:
            print("\nNo student records found")
            return
        roll_no = input("\nEnter Roll Number to delete: ").strip()
        if not roll_no:
            print("Error: Roll number cannot be empty")
            return
        filtered = [record for record in records if record.roll_no != roll_no]
        if len(filtered) == len(records):
            print(f"\nStudent with roll number '{roll_no}' not found")
            return
        print(f"\nAre you sure you want to delete roll number {roll_no}?")
        confirm = input("Enter 'yes' to confirm: ").strip().lower()
        if confirm == "yes":
            self.write_records(filtered)
            print("\nStudent record deleted successfully")
        else:
            print("\nDeletion cancelled")

    def run(self):
        print("\n" + "*" * 50)
        print("  Welcome to Student Grade Manager")
        print("*" * 50)
        while True:
            try:
                display_menu()
                choice = input("\nEnter your choice (1-6): ").strip()
                if choice == "1":
                    self.add_student()
                elif choice == "2":
                    self.view_all_students()
                elif choice == "3":
                    self.search_student()
                elif choice == "4":
                    self.calculate_average()
                elif choice == "5":
                    self.delete_student()
                elif choice == "6":
                    print("\nThank you for using Student Grade Manager")
                    print("Goodbye")
                    break
                else:
                    print("\nInvalid choice. Please enter a number between 1 and 6")
            except KeyboardInterrupt:
                print("\nProgram interrupted by user")
                print("Goodbye")
                break
            except Exception as e:
                print(f"\nError: {e}")


def main():
    manager = StudentGradeManager()
    manager.run()


if __name__ == "__main__":
    main()

