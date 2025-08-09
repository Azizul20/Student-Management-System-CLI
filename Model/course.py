
class Course:
    def __init__(self, course_name:str, course_code:str, instructor:str):
        self.course_name = course_name
        self.course_code = course_code
        self.instructor = instructor
        self.students = []
        
    @property
    def course_name(self):
        return self._course_name
    
    @course_name.setter
    def course_name(self, value):
        if not value.strip():
            raise ValueError("Course name cannot be empty.")
        self._course_name = value
        
    @property
    def course_code(self):
        return self._course_code
    
    @course_code.setter
    def course_code(self, value):
        if not value.strip():
            raise ValueError("Course code cannot be empty.")
        self._course_code = value
        
    @property
    def instructor(self):
        return self._instructor
    
    @instructor.setter
    def instructor(self, value):
        if not value.strip():
            raise ValueError("Instructor name cannot be empty.")
        self._instructor = value
        
        
    def add_student(self, student):
        if student.student_id not in [s.student_id for s in self.students]:
            self.students.append(student)
            print(f"✅Student {student.name} added to course {self.course_name}.")
        else:
            print(f"❌Student {student.name} is already in the course {self.course_name}.")
        
    def display_course_info(self):
        print(f"\nCourse Information:")
        print("===================================")
        print(f"Course Name: {self.course_name}")
        print(f"Course Code: {self.course_code}")
        print(f"Instructor:  {self.instructor}")
        print("Enrolled Students:")
        if self.students:
            for i, student in enumerate(self.students, start=1):
                print(f"{i}. {student.name}")
        else:
            print("No students enrolled.")
        print()


# example for testing
"""if __name__ == "__main__":
    course = Course("Python Programming", "CS101", "Dr. Smith")
    student1 = Student("Alice", 20, "123 College Ave", "S12345")
    student2 = Student("Bob", 22, "456 University St", "S67890")
    
    course.add_student(student1)
    course.add_student(student2)
    course.display_course_info()"""
