students = []

def add_student():
    print("\n--- Add Student ---")
    name = input("Name: ")
    id_num = input("Student ID: ")
    grade = float(input("GPA: "))
    
    student = [name, id_num, grade]
    students.append(student)
    print("Student added!")

def show_students():
    print("\n--- Student List ---")
    if len(students) == 0:
        print("No students!")
    else:
        for i in range(len(students)):
            s = students[i]
            print(f"{i+1}. Name: {s[0]}, ID: {s[1]}, GPA: {s[2]}")

def search_student():
    print("\n--- Search Student ---")
    search_id = input("Enter Student ID: ")
    
    for i in range(len(students)):
        if students[i][1] == search_id:
            s = students[i]
            print(f"Found! Name: {s[0]}, GPA: {s[2]}")
            return
    
    print("Not found!")

def delete_student():
    print("\n--- Delete Student ---")
    delete_id = input("Enter Student ID to delete: ")
    
    for i in range(len(students)):
        if students[i][1] == delete_id:
            students.pop(i)
            print("Student deleted!")
            return
    
    print("Not found!")

def show_count():
    print(f"\nTotal students: {len(students)}")

def save_to_file():
    file = open("students.txt", "w")
    for i in range(len(students)):
        s = students[i]
        file.write(s[0] + "," + s[1] + "," + str(s[2]) + "\n")
    file.close()

def load_from_file():
    try:
        file = open("students.txt", "r")
        for line in file:
            line = line.strip()
            if line != "":
                parts = line.split(",")
                student = [parts[0], parts[1], float(parts[2])]
                students.append(student)
        file.close()
    except:
        pass

load_from_file()

while True:
    print("\n======= MENU =======")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Student Count")
    print("6. Save to File")
    print("7. Exit")
    
    choice = input("\nChoice (1-7): ")
    
    match choice:
        case "1":
            add_student()
        case "2":
            show_students()
        case "3":
            search_student()
        case "4":
            delete_student()
        case "5":
            show_count()
        case "6":
            save_to_file()
        case "7":
            print("Goodbye!")
            break
        case _:
            print("Wrong choice!")
