students = {}   # roll number -> {"name": name, "class": class, "marks": {subject: marks}}


def get_marks():
    """Keeps asking until a valid number between 0 and 100 is entered."""
    while True:
        try:
            marks = float(input("Marks (out of 100): "))
            if 0 <= marks <= 100:
                if marks.is_integer():
                    marks = int(marks)   # show 85 instead of 85.0
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a number.")


while True:
    print("\n--- MARKS MANAGEMENT ---")
    print("1. Add student (with marks)")
    print("2. View student")
    print("3. View all names and marks")
    print("4. Update marks")
    print("5. Delete student")
    print("6. Exit")
    choice = input("Enter choice: ")

    # ---------- 1. ADD STUDENT + MARKS ----------
    if choice == "1":
        roll = input("Roll number: ")
        if roll in students:
            print("This roll number already exists.")
        else:
            name = input("Name: ")
            student_class = input("Class: ")
            students[roll] = {"name": name, "class": student_class, "marks": {}}

            try:
                count = int(input("How many subjects? "))
            except ValueError:
                count = 0
                print("Invalid number, no marks added. Use option 4 to add marks later.")

            for i in range(count):
                print("\nSubject", i + 1)
                subject = input("Subject name: ")
                students[roll]["marks"][subject] = get_marks()

            print("Student added.")

    # ---------- 2. VIEW STUDENT ----------
    elif choice == "2":
        roll = input("Roll number: ")
        if roll in students:
            print("\n--- STUDENT DETAILS ---")
            print("Roll number:", roll)
            print("Name:", students[roll]["name"])
            print("Class:", students[roll]["class"])
            print("Marks:")
            total = 0
            for subject in students[roll]["marks"]:
                print("  ", subject, ":", students[roll]["marks"][subject])
                total = total + students[roll]["marks"][subject]
            if len(students[roll]["marks"]) > 0:
                percentage = total / len(students[roll]["marks"])
                print("Total:", total)
                print("Percentage:", percentage)
                if percentage >= 60:
                    print("Result: Pass")
                else:
                    print("Result: Fail")
            else:
                print("   No marks added.")
        else:
            print("Student not found.")

    # ---------- 3. VIEW ALL NAMES AND MARKS ----------
    elif choice == "3":
        if len(students) == 0:
            print("No students yet.")
        for roll in students:
            print("\nRoll:", roll, "| Name:", students[roll]["name"])
            if len(students[roll]["marks"]) == 0:
                print("  No marks added.")
            total = 0
            for subject in students[roll]["marks"]:
                print("  ", subject, ":", students[roll]["marks"][subject])
                total = total + students[roll]["marks"][subject]
            if len(students[roll]["marks"]) > 0:
                percentage = total / len(students[roll]["marks"])
                print("   Percentage:", percentage, "%")
                if percentage >= 60:
                    print("   Result: Pass")
                else:
                    print("   Result: Fail")

    # ---------- 4. UPDATE MARKS ----------
    elif choice == "4":
        roll = input("Roll number: ")
        if roll in students:
            if len(students[roll]["marks"]) == 0:
                print("No subjects yet. You can add one now.")
            else:
                print("Current marks:")
                for subject in students[roll]["marks"]:
                    print("  ", subject, ":", students[roll]["marks"][subject])

            subject = input("Subject to update: ")
            if subject in students[roll]["marks"]:
                print("Old marks:", students[roll]["marks"][subject])
                students[roll]["marks"][subject] = get_marks()
                print("Marks updated.")
            else:
                add = input("Subject not found. Add it as a new subject? (y/n): ")
                if add.lower() == "y":
                    students[roll]["marks"][subject] = get_marks()
                    print("Subject added.")
        else:
            print("Student not found.")

    # ---------- 5. DELETE STUDENT ----------
    elif choice == "5":
        roll = input("Roll number: ")
        if roll in students:
            del students[roll]
            print("Student deleted.")
        else:
            print("Student not found.")

    # ---------- 6. EXIT ----------
    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")