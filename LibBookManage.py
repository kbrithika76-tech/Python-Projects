#------------LIBRARY BOOK MANAGEMENT SYSTEM---------
library = {}
issued_books = []
author_names = set()
while True:
    print("\n1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display Available Books")
    print("6. Display Issued Books")
    print("7. Display Authors")
    print("8. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        bid = input("Enter book ID: ")
        if bid not in library:
            bname = input("Enter book title: ")
            bname = bname.strip().capitalize()
            aname = input("Enter author name: ")
            aname = aname.strip().capitalize()
            library[bid] = [bname, aname, "Available"]
            author_names.add(aname)
            print("Book added successfully")
        else:
            print("Book ID already exists")
    elif ch == 2:
        search_name = input("Enter book title: ").strip().lower()
        for i in library:
            if search_name in library[i][0].lower():
                print(i, library[i])
    elif ch == 3:
        bid = input("Enter book ID: ")
        if bid in library:
            if library[bid][2] == "Available":
                library[bid][2] = "Issued"
                issued_books.append(library[bid][0])
                print("Book issued successfully")
            else:
                print("Book already issued")
        else:
            print("Book not found")
    elif ch == 4:
        bid = input("Enter book ID: ")

        if bid in library:
            if library[bid][2] == "Issued":
                library[bid][2] = "Available"
                issued_books.remove(library[bid][0])
                print("Book returned successfully")
            else:
                print("Book is already available")
        else:
            print("Book not found")
    elif ch == 5:
        print("Available books:")
        for i in library:
            if library[i][2] == "Available":
                print(i, ":", library[i][0])
    elif ch == 6:
        print("Issued books:", issued_books)
    elif ch == 7:
        print("Authors:", sorted(author_names))
    elif ch == 8:
        print("Thank you!")
        break
    else:
        print("Invalid choice")
