#Data Structure Project

# Mini student management system

student_details = [

    # {"id": "001", "name": "Ram", "marks": 65},

    # {"id": "002", "name": "Shyam", "marks": 25},

    # {"id": "003", "name": "hari", "marks":98}

]

while True:

    print("Welcome to Student Management System")

    print("\nAvailable Options:")

    print("1. Add Student")

    print("2. View Students")

    print("3. Passed Students")

    print("4. Exit")

    choice = input("Enter your choice:")

    # Add student

    if choice == "1" :

        std_id = input("Enter student ID:")

        std_name = input("Enter student name:")

        std_marks = int(input("Enter student marks:"))

        

        student = {

            "id" : std_id,

            "name" : std_name,

            "marks" : std_marks

        }

        student_details.append(student)

        print("Student added successfully!")

    # View students

    elif choice == "2" :

        print("Total Students")

        for i in student_details:

            print(i["id"], i["name"], i["marks"])

    # Passed students

    elif choice == "3":

        print("Passed Students List")

        for i in student_details:

            if i["marks"] >= 40:

                print(i["name"] ,"is passed")

    # Exit

    elif choice == "4":

        print("Exiting the program.")

        break

    

    else:

        print("Invalid choice! Please try again.")