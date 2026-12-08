from student import Student_management_system
import json, os
class Result:
    def __init__(self):
        self.s = Student_management_system()
        self.student_result = {}
        self.file_name = "C:/Users/lenovo/OneDrive/Desktop/python/mini project/Student Management SYs/Data/studentResult.json"

        self.load_data()

    def load_data(self):
        if os.path.exists(self.file_name):
            try:
                with open(self.file_name, "r") as file:
                    self.student_result = json.load(file)

            except json.JSONDecodeError:
                self.student_result = {}

        else:
            print("\nfile not exists!")


    def save_data(self):
        with open(self.file_name, "w") as file:
            json.dump(self.student_result, file, indent=4)



    def calculate_result(self):
        dic = self.s.student
        roll = input("Enter Roll Number: ")
        total = 0
        obtained = 0
        per = 0
        if roll not in dic:
            print("Student not found.")
            return

        marks = dic[roll]["marks"]
        if not marks:
            print("Not Marks available.")
            return

        total = len(marks) * 100

        for ma in marks.values():
            obtained += ma

        per = (obtained / total) * 100
        grade = ""

        if per >= 90:
            grade = "A+"
        elif per >= 80:
            grade = "A"
        elif per >= 70:
            grade = "B"
        elif per >= 60:
            grade = "C"
        elif per >= 35:
            grade = "D"
        else:
            grade = "F"


        self.student_result[roll] = {
            "name" : dic[roll]["name"],
            "obtained" : obtained,
            "total_marks" : total,
            "percentage" : per,
            "grade" : grade
        }

        
        self.save_data()

        print("\n======= Student Result =======")
        print("Name:", dic[roll]["name"])
        print("Roll Number:", roll)
        print("Total Marks:", total)
        print("Obtained Marks:", obtained)
        print(f"per: {per:.2f}%")


    def search_Result(self):
        roll = input("\nEnter Roll Number: ")

        if roll not in self.student_result:
            print("Student Not Present!")
            return
        else:
            print("Name:", self.student_result[roll]["name"])
            print(f"Obtained Marks:{self.student_result[roll]["obtained"]}\nTotal Marks:{self.student_result[roll]["total_marks"]}")
            print("percentage:",self.student_result[roll]["percentage"])
            print("Grade:",self.student_result[roll]["grade"])

    def all_results(self):
        if not self.student_result:
            pritn("Record not found!!!")
            return
        else:
            for roll, details in self.student_result.items():
                print("\nRoll number:", roll)
                print("Name:",details["name"])
                print("Total Obtained:",details["obtained"])
                print("Total Marks:",details["total_marks"])
                print("Percentage:",details["percentage"])
                print("Grade:",details["grade"])

        
