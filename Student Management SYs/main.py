from student import Student_management_system
from result import Result
from fileConfig import FileConfig
from db import dbconfig
class main:
    def main_menu(self):
        d = dbconfig()
        f = FileConfig()
        s = Student_management_system(f,d)
        r = Result(s,f,d)
        d.set_module(s,r)
        d.connection()
        
        while True:
            print("\n=======Student Student Management App======")
            print("1. Add Student.")
            print("2. View Students.")
            print("3. Search Student.")
            print("4. Delete Student.")
            print("5. Update Student.")
            print("6. Add Marks.")
            print("7. Update Marks.")
            print("8. Calculate Result.")
            print("9. Search Result.")
            print("10. All Results")
            print("11. Exit")

            try:

                choice = int(input("Enter Your Choice."))
                if choice == 1:
                    s.add_student()
                elif choice == 2:
                    s.view_students()
                elif choice == 3:
                    s.search_student()
                elif choice == 4:
                    s.delete_student()
                elif choice == 5:
                    s.update_student()
                elif choice == 6:
                    s.add_marks()
                elif choice == 7:
                    s.update_marks()
                elif choice == 8:
                    r.calculate_result()
                elif choice == 9:
                    r.search_Result()
                elif choice == 10:
                    r.all_results()
                elif choice == 11:
                    print("Exiting....!")
                    break
                else:
                    print("Invalid choice...!")

            except ValueError:
                print("Please enter a valid number.")



m = main()
m.main_menu()