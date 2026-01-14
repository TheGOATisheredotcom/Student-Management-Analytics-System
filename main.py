import sys
from storage import load_file, save_file
from menu import menu
from students import Student, StudentManager

manager = StudentManager()



# ---------------- Helper Functions ----------------
def pause():
    input("Press Enter to continue...")

def get_student_id():
    return input("Enter student ID: ").strip()

def export_data():
    return {sid: s.to_dict() for sid, s in manager.students.items()}


# ---------------- Main Program ----------------
def main():
    raw_data = load_file()
    for sid, info in raw_data.items():
        manager.students[sid] = Student.from_dict(sid, info)

    while True:
        menu()
        try:
            choice = input("Choose an option: ").strip()
        except ValueError:
            print("Invalid input. Please select a number.")
            return False
        
        if choice == '1':

            success = manager.add_student()
            
            if success:
                save_file(export_data())
            pause()

        elif choice == '2':
            success = manager.view_students()
            pause()

        elif choice == '3':
            q = input("Enter Student ID or Name: ").strip().lower()
            if not manager.search_student(q):
                print("No matching students found.")
            pause()

        elif choice == '4':
            student_id = get_student_id()
            if student_id in manager.students:
                success = manager.delete_student(student_id)
                if success:
                    print(f"Student {student_id} deleted successfully!")
                    save_file(export_data())
            else:
                print("Student not found.")

            pause()

        elif choice == '5':
            student_id = get_student_id()
            if student_id in manager.students:
                success = manager.update_student(student_id)
                if success:
                    print(f"Student {student_id} updated successfully!")
                    save_file(export_data())
            else:
                print("Student not found.")
            pause()

        elif choice == '6':
            print("Exiting...")
            save_file(export_data())
            sys.exit()

        else:
            print("Invalid choice. Please select a valid option.")
            pause()

# Run the program
if __name__ == "__main__":
    main()

