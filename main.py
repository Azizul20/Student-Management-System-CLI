from Model import Manager

manager = Manager()

while True:
    print("\n==== Student Management System ====\n")
    print("1. Add New Student")
    print("2. Add New Course")
    print("3. Enroll Student in Course")
    print("4. Add Grade for Student")
    print("5. Display Student Details")
    print("6. Display Course Details")
    print("7. Save Data to File")
    print("8. Load Data from File")
    print("0. Exit")

    choice = input("Select Option:")

    if choice == "1":
        manager.add_new_student()
    elif choice == "2":
        manager.add_new_course()
    elif choice == "3":
        manager.enroll_student_in_course()
    elif choice == "4":
        manager.add_grade_for_student()
    elif choice == "5":
        manager.display_student_details()
    elif choice == "6":
        manager.display_course_details()
    elif choice == "7":
        manager.save_data_to_file()
    elif choice == "8":
        manager.load_data_from_file()
    elif choice == "0":
        print("Exit Student Management System.")
        break
    else:
        print("❌Invalid option. Please try again.")
