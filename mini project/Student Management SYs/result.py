import json, os

class Result:
    def __init__(self, student_manager, fileconfig ):
        self.f = fileconfig
        self.s = student_manager
        self.student_result = self.f.Result_load_data()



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


        passed = all(mark >= 35 for mark in marks.values())
        if passed:
            result  = "PASS"
        else:
            result = "FAIL"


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
            "grade" : grade,
            "result" : result
        }

        
        self.f.Result_save_data(self.student_result)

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
            print("Record not found!!!")
            return
        else:
            for roll, details in self.student_result.items():
                print("\nRoll number:", roll)
                print("Name:",details["name"])
                print("Total Obtained:",details["obtained"])
                print("Total Marks:",details["total_marks"])
                print("Percentage:",details["percentage"])
                print("Grade:",details["grade"])

        
    def result_update(self):
        pass

    def result_delete(self):
        pass