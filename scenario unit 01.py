class Student:
    def __init__(self, roll_number, name, marks):
        self.roll_number = roll_number
        self.name = name
        self.marks = marks

    def get_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "F"

    def display(self):
        print("Roll Number:", self.roll_number)
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.get_grade())
        print("------------------------")


class College:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\nStudent Details")
        print("========================")

        for student in self.students:
            student.display()



college = College()

# Create Student objects
student1 = Student(101, "Rahul", 92)
student2 = Student(102, "Amit", 78)
student3 = Student(103, "Sneha", 65)
student4 = Student(104, "Priya", 45)

college.add_student(student1)
college.add_student(student2)
college.add_student(student3)
college.add_student(student4)


college.display_students()