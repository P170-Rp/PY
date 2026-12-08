from student import Student_management_system
class Result:
    def __init__(self):
        self.s = Student_management_system()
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

        print("\n======= Student Result =======")
        print("Name:", dic[roll]["name"])
        print("Roll Number:", roll)
        print("Total Marks:", total)
        print("Obtained Marks:", obtained)
        print(f"Percentage: {per:.2f}%")
            