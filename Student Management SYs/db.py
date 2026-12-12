import sqlite3

class dbconfig:
    # def __init__(self, student, result):
    #     self.s = student
    #     self.r = result

    def __init__(self):
        self.s = None
        self.r = None
        self.conn = None

    def set_module(self, student, result):
        self.s = student
        self.r = result
        

    def connection(self):
        self.conn = sqlite3.connect("studentDB")
        print("Database Successfully connected..!")


    def insert_student_data(self,roll_no):
        cursor = self.conn.cursor()
        data = self.s.student[roll_no]
        cursor.execute(
            """ insert into students(
                roll_no,name,department )
                VALUES(?,?,?)
                """,(
                    int(roll_no),
                    data["name"],
                    data["department"]
                ))
    
        self.conn.commit()
        print("Student saved successfully...!")

    def insert_result_data(self,roll_no):
        cursor = self.conn.cursor()
        data = self.s.student[roll_no]
        cursor.execute(
             """ insert into student_result(roll_no, name, obtained, total_marks, percentage,grade, result)
            VALUES(?,?,?,?,?,?,?)""",(
            int(roll_no),
            data["name"],
            data["obtained"],
            data["total_marks"],
            data["percentage"],
            data["grade"],
            data["result"]
            ))

        self.conn.commit()
        print("\n result saved Successfully...!")

    def insert_marks_data(self, roll_no):

        cursor = self.conn.cursor()

        data = self.s.student[str(roll_no)]["marks"]

        for subject, marks in data.items():

            cursor.execute("""
                INSERT INTO marks
                (roll_no, subject, marks)
                VALUES (?, ?, ?)
            """, (
                int(roll_no),
                subject,
                marks
            ))

        self.conn.commit()

        print("Marks inserted successfully!")






































# query1 = """CREATE TABLE student_result (
#     roll_no INTEGER PRIMARY KEY,
#     name TEXT NOT NULL,
#     obtained INTEGER NOT NULL,
#     total_marks INTEGER NOT NULL,
#     percentage REAL NOT NULL,
#     grade TEXT NOT NULL,
#     result TEXT NOT NULL,

#     CHECK(obtained >= 0),
#     CHECK(total_marks > 0),
#     CHECK(obtained <= total_marks),
#     CHECK(percentage BETWEEN 0 AND 100),
#     CHECK(result IN ('PASS', 'FAIL'))
# );"""

# # query2 = """
# #     CREATE TABLE marks (
# #     id INTEGER PRIMARY KEY AUTOINCREMENT,
# #     roll_no INTEGER NOT NULL,
# #     subject TEXT NOT NULL,
# #     marks INTEGER NOT NULL CHECK(marks BETWEEN 0 AND 100),

# #     FOREIGN KEY (roll_no)
# #     REFERENCES students(roll_no),

# #     UNIQUE (roll_no, subject)
# # ); """

# cnn = connection()
# cnn.execute(query1)
# print("Success query1")
# cnn.execute(query2)
# print("Success query2")

