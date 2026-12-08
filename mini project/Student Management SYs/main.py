from student import Student_management_system
from result import Result
class main:
    def main_menu(self):
        s = Student_management_system()
        r = Result()
        while True:
            print("\n=======Student Student Management App======")
            print("1. Add Student.")
            print("2. View Students.")
            print("3. Search Student.")
            print("4. Delete Student.")
            print("5. Update Student.")
            print("6. Add Marks")
            print("7. Calculate Result.")
            print("8. Exit")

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
                    r.calculate_result()
                elif choice == 8:
                    print("Exiting....!")
                    break
                else:
                    print("Invalid choice...!")

            except ValueError:
                print("Please enter a valid number.")



m = main()
m.main_menu()