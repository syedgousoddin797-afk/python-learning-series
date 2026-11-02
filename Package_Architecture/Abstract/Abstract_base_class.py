#class structure for managing course and student enrollments, focusing on mathematics courses
#This could bcome an Abstract Base class ABC

from abc import ABC, abstractmethod


# Abstract Base Class
class Courses(ABC):

    def __init__(self, course_code, course_name):
        self.course_code = course_code
        self.course_name = course_name

    @abstractmethod
    def enroll_student(self, student):
        pass

    @abstractmethod
    def withdraw_student(self, student):
        pass

    @abstractmethod
    def calculate_grade(self, student):
        pass


# Concrete class
class MathCourse(Courses):

    def __init__(self, course_code, course_name):
        super().__init__(course_code, course_name)
        self.students = {}

    def enroll_student(self, student):
        self.students[student.student_id] = {
            "name": student.name,
            "grades": []
        }

    def withdraw_student(self, student):
        del self.students[student.student_id]

    def calculate_grade(self, student):

        if student.student_id in self.students:

            grades = self.students[student.student_id]["grades"]

            grade = sum(grades) / len(grades)

            return f"Average grade for {student.name}: {grade}"

        else:
            return "Student not enrolled in this course."


# Student class
class Student:

    def __init__(self, student_id, student_name):
        self.student_id = student_id
        self.name = student_name

    def submit_assignment(self, course, grade):

        course.students[self.student_id]["grades"].append(grade)

        print("Grade added")


# Use the code
math = MathCourse("Python-404", "Intro to Python")

student1 = Student(10, "Aman")
student2 = Student(20, "Tango")

math.enroll_student(student1)
math.enroll_student(student2)

student1.submit_assignment(math, 100)
student2.submit_assignment(math, 99)

print(math.calculate_grade(student1))
print(math.calculate_grade(student2))

