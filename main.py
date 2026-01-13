import sys
from storage import load_file, save_file
from menu import menu
from students import add_student, view_students, search_student, delete_student, update_student



# ---------------- Helper Functions ----------------
def pause():
    input("Press Enter to continue...")

def get_student_id():
    return input("Enter student ID: ").strip()

# ---------------- Main Program ----------------
def main():
    students = load_file()
    while True:
        menu()
        try:
            choice = input("Choose an option: ").strip()
        except ValueError:
            print("Invalid input. Please select a number.")
            return False
        
        if choice == '1':

            success = add_student(students)
            
            if success:
                save_file(students)
            pause()

        elif choice == '2':
            view_students(students)
            pause()

        elif choice == '3':
            q = input("Enter Student ID or Name: ").strip()
            found = search_student(q, students)
            if not found:
                print("No matching students found.")
            pause()

        elif choice == '4':
            student_id = get_student_id()
            if student_id in students:
                success = delete_student(student_id, students)
                if success:
                    print(f"Student {student_id} deleted successfully!")
                    save_file(students)
            else:
                print("Student not found.")

            pause()

        elif choice == '5':
            student_id = get_student_id()
            if student_id in students:
                success = update_student(student_id, students)
                if success:
                    print(f"Student {student_id} updated successfully!")
                    save_file(students)
            else:
                print("Student not found.")
            pause()

        elif choice == '6':
            print("Exiting...")
            save_file(students)
            sys.exit()

        else:
            print("Invalid choice. Please select a valid option.")
            pause()

# Run the program
if __name__ == "__main__":
    main()

