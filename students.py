class Student:
    def __init__(self, sid, first_name, last_name, age):
        self.sid = sid
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def get_full_name(self):
        return f"{self.first_name} {self.last_name} 
    
    def to_dict(self):
        return {
            "first_name" : self.first_name,
            "last_name" : self.last_name,
            "age": self.age
        }


    @classmethod
    def from_dict(cls, sid, data):
        first_name = data["first_name"]
        last_name = data["last_name"]
        age = data["age"]

        return cls(sid, first_name, last_name, age)
    
class StudentManager:
    def __init__(self):
        # This replaces the 'students' dictionary you used to pass around
        self.students = {} 


        
    def add_student(self):
        sid = input("Student ID: ").strip().upper()

        if sid in self.students:
            print("Student ID already exists.")
            return False
        
        first_name = input("First Name: ").strip().title()
        last_name = input("Last Name: ").strip().title()

        try:    
            age = int(input("Age: "))
            if not (5 <= age <= 19):
                print("Age must be between 5 and 19.")
                return False
        except ValueError:
            print("Age must be a number.")
            return False

        # Create a Student OBJECT instead of a dictionary
        new_student = Student(sid, first_name, last_name, age)
        self.students[sid] = new_student
        
        return True

    def view_students(self):
        if not self.students:
            print("No students found...")
            return False
        
        print("-" * 50)
        print(f"{'ID':<10} {'Name':<20} {'Age':<5}")
        print("-" * 50)

        for sid, student in self.students.items():
            # Accessing data via student.attribute
            print(f"{sid:<10} {student.get_full_name():<20} {student.age:<5}")

        print("-" * 50)
        return True

    # search_student, delete_student, and update_student 
    # would also be indented here as methods...

def search_student(self, query):
    query = query.lower()
    found = False

    # Search by ID
    if query in self.students:
        student = self.students[query]
        print("-" * 30)
        print(f"ID: {student.sid}")
        print(f"First Name: {student.first_name}")
        print(f"Last Name: {student.first_name}")
        print(f"Age: {student.age}")
        print("-" * 30)
        return True

    # Search by name
    for sid, student in self.students.items():
        if (
            query in student.first_name.lower() or query in student.last_name.lower()
        ):
            print("-" * 30)
            print(f"ID: {sid}")
            print(f"Name: {student.get_full_name()}")
            print(f"Age: {student.age}")
            print("-" * 30)
            found = True

    return found


def delete_student(self, sid):
    if sid in self.students:
        del self.students[sid]
        return True
    else:
        print("Student ID does not exist")
        return False

def update_student(self, sid):
    if sid in self.students:
        print("Update List: \n 1. First Name \n 2. Last Name \n 3. Age")

        try:   
            choice = int(input("Enter Choice:"))
        except ValueError:
            print("Please enter a number (1-3).")
            return False
        
        if choice == 1:
            new_first = input("Enter new first name: ")
            self.students[sid]["first_name"] = new_first
            print("First name updated")
            return True
        
        elif choice == 2:
            new_last = input("Enter new last name: ")
            self.students[sid]["last_name"] = new_last
            print("Last name updated")
            return True
        
        elif choice == 3:
            try:
                new_age = int(input("Enter new age: "))

                if 5 <= new_age <= 19:
                    self.students[sid]["age"] = new_age
                    print("Age updated")
                    return True
                
                else:
                    print("Age for students must be below 19.")
                    return False
                

            
            except ValueError:
                print("Age must be a number.")
                return False
        
        else:
            print("Invalid choice...")
            return False
    else:
        print("Student ID not found.")
        return False
