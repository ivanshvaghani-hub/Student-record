def Add_student():
    name = input("Enter the student's name: ")
    age = input("Enter the student's age: ")
    grade = input("Enter the student's grade: ")
    
    with open("student_record.txt","a") as f:
        f.write(f"Name: {name}, Age: {age}, Grade: {grade}\n")
    
def search_student():
    name = input("Enter the student's name to search: ")
    
    with open("student_record.txt","r") as f:
        records = f.readlines()
        for record in records:
            if name in record:
                print(record)
                return
        print("Student not found.")
        
def delete_student():
    name = input("Enter the student's name to delete: ")
    
    with open("student_record.txt","r") as f:
        records = f.readlines()
    
    with open("student_record.txt","w") as f:
        for record in records:
            if name not in record:
                f.write(record)
    
    print("Student deleted if found.")
    
