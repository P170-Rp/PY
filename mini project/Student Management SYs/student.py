import json
import os
class Student_management_system:
    def __init__(self):
        self.file_name = "C:/Users/lenovo/OneDrive/Desktop/python/mini project/studentsys/studentData.json"
        self.student = {}

        self.load_data()


    def load_data(self):
        if os.path.exists(self.file_name):
            try:
                with open(self.file_name, "r") as file:
                    self.student = json.load(file)
            
            except json.JSONDecodeError:
                self.student = {}
        else:
            self.save_data()

    def save_data(self):
        with open(self.file_name, "w") as file:
            json.dump(self.student, file, indent=4)



    def add_student(self):
        roll_no  = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        department = input("Enter department.: ")

        if roll_no in self.student:
            print("student already exists.")
            return

        self.student[roll_no] = {
            "name" : name,
            "department" : department,
            "marks" : {}
        }

        self.save_data()

        print("Student Successfully added!")

    def view_students(self):
        if not self.student:
            print("Not record found.")
            return

        for roll, details in self.student.items():
            print("\nRoll Number:", roll)
            print("Name:",details["name"])
            print("Departmemt:",details["department"])

    def search_student(self):
        roll_no = input("Enter Roll Number: ")

        if roll_no in self.student:
            print("\nStudents Details.")
            print("Roll number:",self.student[roll_no])
            print("Name:",self.student[roll_no]["name"])
            print("Department", self.student[roll_no]["department"])
        else:
            print("Student Not Found!")

    def delete_student(self):
        roll_no = input("Enter Roll Number.")

        if roll_no in self.student:
            deletes_student = self.student.pop(roll_no)
            print("Student record deleted Successfully!:",deletes_student)
            self.save_data()

        else:
            print("Item Not Found.")

    def update_student(self):
        roll_no = input("Enter Roll Number: ")

        if roll_no in self.student:
            name = input("Enter Name: ")
            department = input("Enter new department: ")
            self.student[roll_no]["name"] = name
            self.student[roll_no]["departmemt"] = department
            self.save_data()
        else:
            print("Record not found!")

    def add_marks(self):
        rollnum = input("Enter roll number.")

        if rollnum in self.student:
            subject  = input("Enter subject name: ")
            mark = int(input("Enter marks: "))
            
            if 0 <= marks <= 100:
                self.student[rollnum]["marks"][subject] = mark

                self.save_data()

                print("\nMaarks Added Successfully!")
                print(self.student[rollnum])
            
            else:
                 print("Marks must be between 0 and 100.")
        else:
            print("\nStudent Not found")



