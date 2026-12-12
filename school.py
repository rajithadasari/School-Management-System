
class Student:

    # Constructor
    def __init__(self, name, roll_no, age, student_class, marks):
        self.name = name
        self.roll_no = roll_no
        self.age = age
        self.student_class = student_class
        self.marks = marks

    # Calculate total
    def calculate_total(self):
        return sum(self.marks)

    # Calculate percentage
    def calculate_percentage(self):
        return self.calculate_total() / 500 * 100

    # Calculate grade
    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 50:
            return "D"
        else:
            return "F"

    # Check pass or fail
    def calculate_result(self):
        for mark in self.marks:
            if mark < 35:
                return "FAIL"
        return "PASS"

    # Display student details
    def display(self):
        print("\n---------- STUDENT DETAILS ----------")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Age:", self.age)
        print("Class:", self.student_class)
        print("Marks:", self.marks)
        print("Total:", self.calculate_total(), "/ 500")
        print("Percentage:", self.calculate_percentage(), "%")
        print("Grade:", self.calculate_grade())
        print("Result:", self.calculate_result())
        print("-------------------------------------")


class SchoolManagementSystem:

    def __init__(self):
        self.students = []

    # Get valid integer input
    def get_integer(self, message, minimum, maximum):
        while True:
            try:
                value = int(input(message))

                if minimum <= value <= maximum:
                    return value
                else:
                    print("Enter a value between", minimum, "and", maximum)

            except ValueError:
                print("Invalid input! Enter a number.")

    # Add student
    def add_student(self):
        print("\n---------- ADD STUDENT ----------")

        name = input("Enter student name: ").strip()

        if name == "":
            print("Name cannot be empty.")
            return

        roll_no = self.get_integer("Enter roll number: ", 1, 999999)

        for student in self.students:
            if student.roll_no == roll_no:
                print("Roll number already exists!")
                return

        age = self.get_integer("Enter age: ", 3, 100)
        student_class = self.get_integer("Enter class (1-12): ", 1, 12)

        marks = []
        subjects = ["English", "Maths", "Science", "Social", "Computer"]

        for subject in subjects:
            mark = self.get_integer("Enter " + subject + " marks: ", 0, 100)
            marks.append(mark)

        student = Student(name, roll_no, age, student_class, marks)
        self.students.append(student)

        print("Student added successfully!")

    # View all students
    def view_students(self):
        print("\n---------- ALL STUDENTS ----------")

        if len(self.students) == 0:
            print("No student records found.")
            return

        for student in self.students:
            student.display()

    # Search student
    def search_student(self):
        print("\n---------- SEARCH STUDENT ----------")

        roll_no = self.get_integer("Enter roll number: ", 1, 999999)

        for student in self.students:
            if student.roll_no == roll_no:
                print("Student found!")
                student.display()
                return

        print("Student not found!")

    # Delete student
    def delete_student(self):
        print("\n---------- DELETE STUDENT ----------")

        roll_no = self.get_integer("Enter roll number: ", 1, 999999)

        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("Student deleted successfully!")
                return

        print("Student not found!")

    # Update student
    def update_student(self):
        print("\n---------- UPDATE STUDENT ----------")

        roll_no = self.get_integer("Enter roll number: ", 1, 999999)

        for student in self.students:
            if student.roll_no == roll_no:

                print("Student found!")
                print("1. Update Name")
                print("2. Update Age")
                print("3. Update Class")
                print("4. Update Marks")

                choice = input("Enter your choice: ").strip()

                if choice == "1":
                    name = input("Enter new name: ").strip()

                    if name == "":
                        print("Name cannot be empty.")
                    else:
                        student.name = name
                        print("Name updated successfully!")

                elif choice == "2":
                    student.age = self.get_integer("Enter new age: ", 3, 100)
                    print("Age updated successfully!")

                elif choice == "3":
                    student.student_class = self.get_integer(
                        "Enter new class: ", 1, 12
                    )
                    print("Class updated successfully!")

                elif choice == "4":
                    subjects = ["English", "Maths", "Science", "Social", "Computer"]
                    new_marks = []

                    for subject in subjects:
                        mark = self.get_integer(
                            "Enter new " + subject + " marks: ", 0, 100
                        )
                        new_marks.append(mark)

                    student.marks = new_marks
                    print("Marks updated successfully!")

                else:
                    print("Invalid update choice!")

                return

        print("Student not found!")

    # Student count
    def student_count(self):
        print("\n---------- STUDENT COUNT ----------")
        print("Total number of students:", len(self.students))

    # Main menu
    def menu(self):
        while True:

            print("\n================================")
            print("     SCHOOL MANAGEMENT SYSTEM")
            print("================================")
            print("1. Add Student")
            print("2. View All Students")
            print("3. Search Student")
            print("4. Delete Student")
            print("5. Update Student")
            print("6. Student Count")
            print("7. Exit")
            print("================================")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.delete_student()

            elif choice == "5":
                self.update_student()

            elif choice == "6":
                self.student_count()

            elif choice == "7":
                print("Thank you for using School Management System!")
                break

            else:
                print("Invalid choice! Please select 1 to 7.")


# Create object
school = SchoolManagementSystem()

# Start application
school.menu()
