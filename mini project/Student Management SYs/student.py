import json
import os
class Student_management_system:
    def __init__(self, fileconfig, db):
        self.f = fileconfig
        self.db = db
        # self.student = self.f.Student_load_data()
        self.student = fileconfig.Student_load_data()

    def save_data(self):
        self.f.Student_save_Data(self.student)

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

        self.db.insert_student_data(roll_no=roll_no)
        self.save_data()

        print("Student Successfully added!")

    def view_students(self):
        if not self.student:
            print("Not record found.")
            return

        for roll, details in self.student.items():
            print("\nRoll Number:", roll)
            print("Name:",details["name"])
            print("Department:",details["department"])

    def search_student(self):
        roll_no = input("Enter Roll Number: ")

        if roll_no in self.student:
            print("\nStudents Details.")
            print("Name:",self.student[roll_no]["name"])
            print("Department", self.student[roll_no]["department"])
            print("Marks:", self.student[roll_no]["marks"])
        else:
            print("Student Not Found!")

    def delete_student(self):
        roll_no = input("Enter Roll Number.")

        if roll_no in self.student:
            deleted_student = self.student.pop(roll_no)
            print("Student record deleted Successfully!:",deleted_student)
            self.save_data()

        else:
            print("Item Not Found.")

    def update_student(self):
        roll_no = input("Enter Roll Number: ")

        if roll_no in self.student:
            name = input("Enter Name: ")
            department = input("Enter new department: ")
            self.student[roll_no]["name"] = name
            self.student[roll_no]["department"] = department
            self.save_data()
        else:
            print("Record not found!")

    def add_marks(self):
        roll_no = input("Enter roll number.")

        if roll_no in self.student:
            subject  = input("Enter subject name: ")
            try:
                mark = int(input("Enter marks: "))  
                if 0 <= mark <= 100:
                
                    if subject not in self.student[roll_no]["marks"]:

                        self.student[roll_no]["marks"][subject] = mark
                        self.db.insert_marks_data(roll_no=roll_no)
                        self.save_data()

                        print("\nMaarks Added Successfully!")
                        print(self.student[roll_no])
                
                    else:
                        print("Subject already exists!")
                else:
                    print("\nMarks must be between 0 and 100.")
            except ValueError:
                print("Enter marks in value! 'Interger Value!'")
        else:
            print("\nStudent Not found")

        

    def update_marks(self):
        roll = input("Enter Roll Number: ")
        if roll in self.student:
            subject = input("\nEnter subject name: ")
            try:

                mark = int(input("Enter marks: "))
                
                if 0<= mark <=100:

                    if subject in self.student[roll]["marks"]:

                        self.student[roll]["marks"][subject] = mark

                        self.save_data()

                        print("\nSuccessfully Marks Updated!", self.student[roll]["marks"])

                    else:
                        print("\nSubject not found!")
                else:
                    print("\nMarks must be between 0 and 100")
            except ValueError:
                print("\nEnter Marks in value.!")
        else:
            print("\nStudent Not Found!")





