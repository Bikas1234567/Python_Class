#Data Structure Project

# Mini student management system

student_details = []

while True:

    print("Welcome to Student Management System")

    print("\nAvailable Options:")

    print("1. Add Student\n2. View Students\n3. Passed Students\n4. Failed Students\n5. Exit")  #Escape sequence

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

                

    # Failed students

    elif choice == "4":

        print("Failed Students List")

        for i in student_details:

            if i["marks"] < 40:

                print(i["name"] ,"is failed")

            

    # Exit

    elif choice == "5":

        print("Exiting the program.")

        break

    

    else:

        print("Invalid choice! Please try again.")