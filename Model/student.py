from .person import Person

class Student(Person):
    def __init__(self, name:str, age:int, address:str, student_id:str):
        super().__init__(name, age, address)
        self.student_id = student_id
        self.grades = {}
        self.courses = []
        
    @property
    def student_id(self):
        return self._student_id
    
    @student_id.setter
    def student_id(self, value):
        if not value.strip():
            raise ValueError("Student ID cannot be empty.")
        self._student_id = value.strip()
        
    def add_grade(self, subject:str, grade:str):
        if subject in self.courses:
            self.grades[subject] = grade
            print(f"✅Grade {grade} added for {self.name} course: {subject}.")
        else:
            print(f"❌Course {subject} is not enrolled by {self.name}.")
            
    def enroll_course(self, course):
        if course.course_name not in self.courses:
            self.courses.append(course.course_name)
            course.add_student(self)
            print(f"✅Student {self.name} (ID: {self.student_id}) enrolled {course.course_name}.")
        else:
            print(f"❌Student {self.name} (ID: {self.student_id}) already enrolled {course.course_name}.")
    
    def display_student_info(self):
        print(f"\nStudent Information:")
        print("===================================")
        print(super().__str__())
        print(f"Student ID: {self.student_id}")
        if self.courses:
            print("Courses:")
            for i, course in enumerate(self.courses, start=1):
                print(f"{i}. {course}")
        else:
            print("No courses enrolled.")
        
        if self.grades:
            print("Grades:")
            for course, grade in self.grades.items():
                print(f"{{{course}: {grade}}}")
        else:
            print("No grades available.")
        print()
              
# example for testing
"""if __name__ == "__main__":
    student1 = Student("Alice", 20, "123 College Ave", "S12345")
    student2 = Student("Bob", 22, "456 University St", "S67890")
    
    student1.enroll_course(Course("Python Programming", "CS101", "Dr. Smith"))
    student1.enroll_course(Course("Python Programming", "CS101", "Dr. Smith"))
    student2.enroll_course(Course("Data Structures", "CS102", "Dr. Johnson"))
    
    student1.add_grade("Python Programming", "A+")
    student2.add_grade("Data Structures", "B")
    
    student1.display_student_info()
    student2.display_student_info()"""