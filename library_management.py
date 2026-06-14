library = []

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        book = input("Enter Book Name: ")
        library.append(book)
        print("Book Added Successfully")

    elif choice == "2":
        print("\nBooks Available:")
        for book in library:
            print(book)

    elif choice == "3":
        book = input("Enter Book Name: ")
        if book in library:
            print("Book Found")
        else:
            print("Book Not Found")

    elif choice == "4":
        book = input("Enter Book Name: ")
        if book in library:
            library.remove(book)
            print("Book Deleted")
        else:
            print("Book Not Found")

    elif choice == "5":
        break

    else:
        print("Invalid Choice")
