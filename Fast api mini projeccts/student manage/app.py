from student import Student_management_system
from result import Result
from fileConfig import FileConfig
from fastapi import FastAPI
from pydantic import BaseModel

main = FastAPI()
fileconfig = FileConfig()
s = Student_management_system(fileconfig=fileconfig)
r = Result(s, fileconfig)

class Student(BaseModel):
    roll_num: str
    name: str
    department: str

class Marks(BaseModel):
    roll_num: str
    subject:str
    marks:int


@main.get("/")
def home():
    return {
        "Message": "Welcome to Student_management_system"
    }
    
@main.get("/students")
def all_students():
    return s.view_students()


@main.get("/search_student/{roll_num}")
def search_student(roll_num:str):
    return s.search_student(roll_num)


@main.post("/add_student")
def add_student(data: Student):
    return s.add_student(
        data.roll_num,
        data.name,
        data.department
    )

@main.delete("/delete_student/{roll_num}")
def delete_student(roll_num: str):
    return s.delete_student(roll_num=roll_num)


@main.put("/update_student")
def update_student(Data: Student):
    return s.update_student(
        Data.roll_num,
        Data.name,
        Data.department
    )

@main.post("/add_marks")
def add_marks(data : Marks):
    return s.add_marks(
        data.roll_num,
        data.subject,
        data.marks
    )

@main.put("/update_marks")
def update_marks(data : Marks):
    return s.update_marks(
        data.roll_num,
        data.subject,
        data.marks
    )


# Student Result Apis

@main.post("/calculate_result/{roll_num}")
def calculate_result(roll_num: str):
    return r.calculate_result(roll_num=roll_num)

@main.get("/get_all_results")
def get_all_results():
    return r.all_results()


@main.get("/get_result/{roll_num}")
def get_result(roll_num:str):
    return r.search_Result(roll_num=roll_num)



