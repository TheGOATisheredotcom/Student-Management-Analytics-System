def add_student(students):
    sid = input("Student ID: ")

    if sid in students:
        print("Student ID already exists, returning to menu...")
        return False
    
    first_name = input("First Name: ")
    last_name = input("Last Name: ")

    try:    
        age = int(input("Age: "))
        if age <= 5 or age >=19:
            print("Invalid age for students. Please pick an age between 5 and 19.")
            return False
    except ValueError:
        print("Age must be in numerical format, returning to menu...")
        return False

    students[sid] = {
        "first_name": first_name,
        "last_name": last_name,
        "age": age
    }

    return True

def view_students(students):
    if not students:
        print("No students found...")
        return False
    
    print("-" * 50)
    print(f"{'ID':<10} {'Name':<20} {'Age':<5}")
    print("-" * 50)

    for student_id, info in students.items():
        name = info['first_name'] + ' ' + info['last_name']
        print(f"{student_id:<10} {name:<20} {info['age']:<5}")

    print("-" * 50)

    return True

def search_student(query, students):
    query = query.lower()
    found = False

    # Search by ID
    if query in students:
        info = students[query]
        print("-" * 30)
        print(f"ID: {query}")
        print(f"First Name: {info['first_name']}")
        print(f"Last Name: {info['last_name']}")
        print(f"Age: {info['age']}")
        print("-" * 30)
        return True

    # Search by name
    for sid, info in students.items():
        if (
            query in info["first_name"].lower()
            or query in info["last_name"].lower()
        ):
            print("-" * 30)
            print(f"ID: {sid}")
            print(f"First Name: {info['first_name']}")
            print(f"Last Name: {info['last_name']}")
            print(f"Age: {info['age']}")
            print("-" * 30)
            found = True

    return found


def delete_student(sid, students):
    if sid in students:
        del students[sid]
        return True
    else:
        print("Student ID does not exist")
        return False

def update_student(sid, students):
    if sid in students:
        print("Update List: \n 1. First Name \n 2. Last Name \n 3. Age")

        try:   
            choice = int(input("Enter Choice:"))
        except ValueError:
            print("Please enter a number (1-3).")
            return False
        
        if choice == 1:
            new_first = input("Enter new first name: ")
            students[sid]["first_name"] = new_first
            print("First name updated")
            return True
        
        elif choice == 2:
            new_last = input("Enter new last name: ")
            students[sid]["last_name"] = new_last
            print("Last name updated")
            return True
        
        elif choice == 3:
            try:
                new_age = int(input("Enter new age: "))

                if 5 <= new_age >= 19:
                    students[sid]["age"] = new_age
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
