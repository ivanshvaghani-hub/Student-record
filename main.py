from function.function import Add_student, search_student, delete_student

def main():
    while True:
        print("1. Add Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            Add_student()
        elif choice == '2':
            search_student()
        elif choice == '3':
            delete_student()
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please try again.")
            
if __name__ == "__main__":
    main()