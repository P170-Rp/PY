import json, os

class Result:
    def __init__(self, student_manager, fileconfig):
        self.f = fileconfig
        self.s = student_manager
        self.student_result = self.f.Result_load_data()



    def calculate_result(self, roll_num):
        dic = self.s.student
        total = 0
        obtained = 0
        per = 0
        if roll_num not in dic:
            print("Student not found.")
            return {
                "Error" : "Student not found!"
            }
            

        marks = dic[roll_num]["marks"]
        if not marks:
            print("Not Marks available.")
            return {
                "Error" : "Marks Not available."
            }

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


        self.student_result[roll_num] = {
            "name" : dic[roll_num]["name"],
            "obtained" : obtained,
            "total_marks" : total,
            "percentage" : per,
            "grade" : grade,
            "result" : result
        }

        self.f.Result_save_data(self.student_result)
        return self.student_result[roll_num]
    
    def search_Result(self, roll_num):

        if roll_num not in self.student_result:
            print("Student Not Present!")
            return {
                "Error" : "Student not Present in DB"
            }
        else:
            return {
            "Name": self.student_result[roll_num]["name"],
            "Obtained Marks" : self.student_result[roll_num]["obtained"],
            "Total Marks":self.student_result[roll_num]["total_marks"],
            "percentage:": self.student_result[roll_num]["percentage"],
            "Grade:":self.student_result[roll_num]["grade"],
            "Result": self.student_result[roll_num]["result"]
            }

    def all_results(self):
        if not self.student_result:
            print("Record not found!!!")
            return
        else:
            results = []
            for roll, details in self.student_result.items():
                results.append({
                "Roll number:": roll,
                "Name:":details["name"],
                "Total Obtained:":details["obtained"],
                "Total Marks:":details["total_marks"],
                "Percentage:":details["percentage"],
                "Grade:":details["grade"],
                })

            return results
           
