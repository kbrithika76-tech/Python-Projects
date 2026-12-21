#------STUDENT COURSE REGISTERATION SYSTEM--------
students = {}
names = []
while True:
    print("\n1. Register Student")
    print("2. Search Student")
    print("3. Common Courses")
    print("4. All Courses")
    print("5. Remove Course")
    print("6. Display Students")
    print("7. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        name = input("Enter student name: ")
        name = name.strip().capitalize()
        if name not in students:
            students[name] = set()
            names.append(name)
        courses = input("Enter courses: ").split(",")
        for i in courses:
            students[name].add(i.strip().capitalize())
        print("Registration successful")
    elif choice == 2:
        name = input("Enter student name: ").strip().capitalize()
        if name in students:
            print(name, ":", sorted(students[name]))
        else:
            print("Student not found")
    elif choice == 3:
        name1 = input("Enter first student: ").strip().capitalize()
        name2 = input("Enter second student: ").strip().capitalize()
        if name1 in students and name2 in students:
            print("Common courses:", students[name1] & students[name2])
        else:
            print("Student not found")
    elif choice == 4:
        all_courses = set()
        for i in students:
            all_courses.update(students[i])
        print("All courses:", sorted(all_courses))
    elif choice == 5:
        name = input("Enter student name: ").strip().capitalize()
        if name in students:
            course = input("Enter course: ").strip().capitalize()
            students[name].discard(course)
            print("Updated details:", name, sorted(students[name]))
        else:
            print("Student not found")
    elif choice == 6:
        for name in names:
            print(name, ":", sorted(students[name]))
    elif choice == 7:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
