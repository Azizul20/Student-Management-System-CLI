import json
from .student import Student
from .course import Course


class Manager:
    def __init__(self):
        self.students = {}
        self.courses = {}

    def add_new_student(self):
        try:
            name = input("Enter Name:")
            age = int(input("Enter Age:"))
            address = input("Enter Address:")
            student_id = input("Enter Student ID:")
            if student_id in self.students:
                print("❌Student ID already Exists.")
                return
            
            self.students[student_id] = Student(
                name=name, age=age, address=address, student_id=student_id
            )
            print(f"✅Student {name} (ID: {student_id}) added successfully.")
        except Exception as e:
            print(e)
        

    def add_new_course(self):
        try:
            course_name = input("Enter Course Name:")
            course_code = input("Enter Course Code:")
            instructor = input("Enter Instructor Name:")
            if course_code in self.courses:
                print("❌Course Code already Exists.")
                return

            self.courses[course_code] = Course(
                course_name=course_name, course_code=course_code, instructor=instructor
            )
            print(
                f"✅Course {course_name} (Course Code: {course_code}) created with Instructor {instructor}."
            )
        except Exception as e:
            print(e)


    def enroll_student_in_course(self):
        student_id = input("Enter Student ID:")
        course_code = input("Enter Course Code:")

        is_student = student_id not in self.students
        is_course = course_code not in self.courses
        if is_student or is_course:
            if is_student:
                print("❌Student ID not Exists.")
            if is_course:
                print("❌Course Code not Exists.")
            return

        student = self.students[student_id]
        course = self.courses[course_code]
        student.enroll_course(course)

    def add_grade_for_student(self):
        student_id = input("Enter Student ID:")
        course_code = input("Enter Course Code:")
        grade = input("Enter Grade:")

        is_student = student_id not in self.students
        is_course = course_code not in self.courses
        if is_student or is_course:
            if is_student:
                print("❌Student ID not Exists.")
            if is_course:
                print("❌Course Code not Exists.")
            return

        student = self.students[student_id]
        course = self.courses[course_code]

        if course.course_name not in student.courses:
            print(f"❌{student.name} is not enrolled {course.course_name}.")
            return

        student.add_grade(course.course_name, grade)

    def display_student_details(self):
        student_id = input("Enter Student ID:")
        if student_id not in self.students:
            print("❌Student ID not Exists.")
            return
        self.students[student_id].display_student_info()

    def display_course_details(self):
        course_code = input("Enter Course Code:")
        if course_code not in self.courses:
            print("❌Course Code not Exists.")
            return
        self.courses[course_code].display_course_info()

    def save_data_to_file(self):
        data = {
            "students": [
                {
                    "name": student.name,
                    "age": student.age,
                    "address": student.address,
                    "student_id": student.student_id,
                    "grades": student.grades,
                    "courses": student.courses,
                }
                for student in self.students.values()
            ],
            "courses": [
                {
                    "course_name": course.course_name,
                    "course_code": course.course_code,
                    "instructor": course.instructor,
                    "students": [
                        {
                            "name": student.name,
                            "age": student.age,
                            "address": student.address,
                            "student_id": student.student_id,
                            "grades": student.grades,
                            "courses": student.courses,
                        }
                        for student in course.students
                    ],
                }
                for course in self.courses.values()
            ],
        }
        
        with open("data.json","w") as f:
            json.dump(data, f, indent=4)
        print("✅All student and course data saved successfully.")

    def load_data_from_file(self):
        try:
            with open("data.json", "r") as f:
                data = json.load(f)
            
            self.students = {}
            for s in data["students"]:
                student = Student(s["name"], s["age"], s["address"], s["student_id"])
                student.grades = s["grades"]
                student.courses = s["courses"]
                self.students[s["student_id"]] = student
            
            self.courses = {}
            for c in data["courses"]:
                course = Course(c["course_name"],c["course_code"],c["instructor"])
                
                for s in c["students"]:
                    student = self.students.get(s["student_id"])
                    if student:
                        course.students.append(student)
                        
                self.courses[c["course_code"]] = course
            print("✅Data loaded successfully.")
        except FileNotFoundError:
            print("❌File Not Found.")
            
            
