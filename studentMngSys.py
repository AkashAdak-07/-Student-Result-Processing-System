import re

class Student:

    def __init__(self, student_id: str, name: str, marks: dict):
        self.student_id = student_id
        self.name = name
        self.marks = marks

    def get_student_details(self) -> dict:
        return {
            "id": self.student_id,
            "name": self.name,
            "marks": self.marks
        }

    # Calculate average marks
    def calculate_average(self) -> float:
        total = sum(self.marks.values())
        return round(total / len(self.marks), 2)

    # Get result status based on average marks
    def get_result_status(self) -> str:
        if self.calculate_average() >= 40:
            return "PASS"
        else:
            return "FAIL"
    

        # Calculate factorial of number of subjects
    def get_subject_factorial(self) -> int:
        factorial = 1                      
        total_subjects = len(self.marks)   

        for i in range(1, total_subjects + 1):
            factorial *= i                 

        return factorial




if __name__ == "__main__":

    students: list = []          # Stores all students 
    passed_students: list = []   # Stores only passed students

    while True:
        print("\n***Student Result Processing System***")
        print("1. Create Student")
        print("2. Display All Students")
        print("3. Compare Two Students")
        print("4. Display Passed Students")
        print("5. Exit")
        print("-" * 50)

        
        choice = int(input("Enter your choice: "))
        
        
        # Create Student Record
        if choice == 1:

            # REGEX for validate Student id
            student_id = input("Enter Student ID (STU123 format): ").strip()
            pattern_one: str = r"STU\d{3}"
            if not re.fullmatch(pattern_one, student_id):
                print("Invalid Student ID format!")
                continue
            
            # for make Student_id Unique
            for student in students:                                
                if student.student_id == student_id:
                    print("Student ID already exists!")
                    break
                else:
                    continue


            name = input("Enter Student Name: ").strip()

            marks = {}
            subject_count = int(input("Enter number of subjects: "))

            for i in range(subject_count):
                subject: str = input(f"Enter subject {i+1} name: ")

                mark = input(f"Enter marks for {subject}: ")

                # REGEX to validate marks
                pattern_two: str = r"\d{1,3}"
                if not re.fullmatch(pattern_two, mark):
                    print("Invalid marks! Marks Must be between 0 and 100.")
                    break

                marks[subject] = int(mark)
            else:
                student = Student(student_id, name, marks)
                students.append(student)

                # Store passed students separately
                if student.get_result_status() == "PASS":
                    passed_students.append(student)

                
                print("\nStudent Record Saved Successfully")
                print(f"Average Marks: {student.calculate_average()}")
                print(f"Result Status: {student.get_result_status()}")
                print(f"Factorial of Subjects: {student.get_subject_factorial()}")

        #Display All Student
        elif choice == 2:
            if not students:
                print("No student records found!")
                
            
            for i, student in enumerate(students):
                print(f"\nStudent {i+1} Details:")
                print(f"Student ID   : {student.student_id}")
                print(f"Student Name : {student.name}")
                print("Marks:")
                for subject, mark in student.marks.items():
                    print(f"  {subject} : {mark}")
                print("*" * 40)


        #Compare two student based on student id #
        elif choice == 3:
            if len(students) < 2:
                print("At least two students are required for comparison.")
                continue

            id1 = input("Enter first Student ID: ")
            id2 = input("Enter second Student ID: ")

            s1 = next((s for s in students if s.student_id == id1), None)
            s2 = next((s for s in students if s.student_id == id2), None)

            if not s1 or not s2:
                print("Both Student IDs not found.")
                continue

            if s1.calculate_average() > s2.calculate_average():
                print(f"{s1.name} has a higher average score.")
            elif s1.calculate_average() < s2.calculate_average():
                print(f"{s2.name} has a higher average score.")
            else:
                print("Both students have equal average scores.")

        # Display passed Student
        elif choice == 4:
            print("Passed Students List:")
            for s in passed_students:
                print(f"{s.student_id} - {s.name}")

        # Exit
        elif choice == 5:
            print("Exiting Program... Thank You!")
            break

        else:
            print("Invalid choice! Please enter a valid Choice Between(1 to 5).")
