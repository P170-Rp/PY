import json
import os
class Student_management_system:
    def __init__(self, fileconfig):
        self.f = fileconfig
        # self.student = self.f.Student_load_data()
        self.student = fileconfig.Student_load_data()

    def save_data(self):
        self.f.Student_save_Data(self.student)

    def add_student(self, roll_num, name, department):
        self.roll_no  = roll_num
        self.name = name
        self.department = department

        if self.roll_no in self.student:
            return {
                "Message":"Student already exists!"
            }

        self.student[self.roll_no] = {
            "name" : name,
            "department" : department,
            "marks" : {}
        }

        # self.db.insert_student_data(roll_no=roll_no)
        self.save_data()

        print("Student Successfully added!")
        return {
            "Message":"Student Successfully added!"
        }

    def view_students(self):
        if not self.student:
            return "Not record found."

        student = []
        for roll, details in self.student.items():
            student.append({"Roll Number": roll,
                "Name":details["name"],
                "Department":details["department"],
                "Marks":details["marks"]
                })

        return student

    def search_student(self,roll_num):
        self.roll_no = roll_num

        student = []
        if self.roll_no in self.student:

            student.append({
                "Message":"Students Details.",
                "Name":self.student[roll_no]["name"],
                "Department":self.student[roll_no]["department"],
                "Marks":self.student[roll_no]["marks"]
            })

        else:
            return {"Student Not Found!"}
        return student

    def delete_student(self, roll_num):
        self.roll_no = roll_num

        if self.roll_no in self.student:
            deleted_student = self.student.pop(self.roll_no)
            self.save_data()
            return {
                "Student record deleted Successfully!":deleted_student
                }

        else:
            return {
                "Message":"Student not found."
            }

    def update_student(self, roll_num, name, department):
        self.roll_no = roll_num

        if self.roll_no in self.student:
            self.name = name
            self.department = department
            self.student[self.roll_no]["name"] = self.name
            self.student[self.roll_no]["department"] = self.department
            
            self.save_data()

            return {
                "Update Successfully": self.student[self.roll_no]
            }
        else:
            return {
                "Message":"Student not found for upating student!"
            }

    def add_marks(self, roll_num, subject, mark):
        self.roll_no = roll_num

        if self.roll_no in self.student:
            self.subject  = subject
            try:
                self.mark = mark
                if 0 <= mark <= 100:
                
                    if subject not in self.student[self.roll_no]["marks"]:

                        self.student[self.roll_no]["marks"][self.subject] = self.mark
                        # self.db.insert_marks_data(roll_no=roll_no)
                        self.save_data()

                        return {"Maarks Added Successfully!":self.student[self.roll_no]}
                
                    else:
                        return {"Subject already exists!"}
                else:
                    return {"Marks must be between 0 and 100."}
            except ValueError:
                return {"Error" :"Enter marks in value! 'Interger Value!'"}
        else:
            return {"Student Not found"}

        

    def update_marks(self, roll_num, subject, mark):
        self.roll = roll_num

        if self.roll in self.student:
            self.subject = subject
            try:

                self.mark = mark
                if 0<= self.mark <=100:

                    if self.subject in self.student[self.roll]["marks"]:

                        self.student[self.roll]["marks"][self.subject] = self.mark

                        self.save_data()

                        return {"Successfully Marks Updated!": self.student[self.roll]["marks"]}

                    else:
                        return {"Subject not found!"}
                else:
                    return {"Marks must be between 0 and 100"}
            except ValueError:
                return {"Enter Marks in value.!"}
        else:
            return {"Student Not Found!"}





