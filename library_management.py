
# =========================================
# LIBRARY MANAGEMENT SYSTEM
# =========================================

from datetime import datetime, timedelta

library = {}

# -------------------------------
# Add Book
# -------------------------------
def add_book():
    isbn = input("Enter ISBN : ")

    if isbn in library:
        print("Book with this ISBN already exists!")
        return

    title = input("Enter Book Title : ")
    author = input("Enter Author Name : ")

    library[isbn] = {
        "title": title,
        "author": author,
        "available": True,
        "borrower_name": "",
        "borrower_id": "",
        "issue_date": None,
        "waiting_list": []
    }

    print("Book Added Successfully!")


# -------------------------------
# Issue Book
# -------------------------------
def issue_book():
    isbn = input("Enter ISBN : ")

    if isbn not in library:
        print("Book not found!")
        return

    book = library[isbn]

    if book["available"]:

        borrower_id = input("Enter Borrower ID : ")
        borrower_name = input("Enter Your Name : ")

        today = datetime.now()
        due_date = today + timedelta(days=7)

        book["available"] = False
        book["borrower_name"] = borrower_name
        book["borrower_id"] = borrower_id
        book["issue_date"] = today

        print("\nBook Issued Successfully!")
        print("Title :", book["title"])
        print("Due Date :", due_date.strftime("%d-%B-%Y"))

    else:
        print("Book already issued!")

        name = input(
            "Enter your name for waiting list : "
        )

        book["waiting_list"].append(name)

        print("Added to waiting list.")


# -------------------------------
# Return Book
# -------------------------------
def return_book():
    isbn = input("Enter ISBN : ")

    if isbn not in library:
        print("Book not found!")
        return

    book = library[isbn]

    if book["available"]:
        print("This book is already available.")
        return

    today = datetime.now()

    days = (today - book["issue_date"]).days

    fine = 0

    if days > 7:
        fine = (days - 7) * 2

    print("\nBook Returned Successfully!")

    if fine > 0:
        print("Fine :", fine, "Rs")

    book["available"] = True
    book["borrower_name"] = ""
    book["borrower_id"] = ""
    book["issue_date"] = None

    if len(book["waiting_list"]) > 0:
        next_person = book["waiting_list"].pop(0)
        print("Next waiting student :", next_person)


# -------------------------------
# Search Book
# -------------------------------
def search_book():
    keyword = input(
        "Enter Title, Author or ISBN : "
    ).lower()

    found = False

    for isbn, book in library.items():

        if (
            keyword in book["title"].lower()
            or keyword in book["author"].lower()
            or keyword in isbn.lower()
        ):

            print("\nISBN :", isbn)
            print("Title :", book["title"])
            print("Author :", book["author"])

            if book["available"]:
                print("Status : Available")
            else:
                print("Status : Issued")

            found = True

    if not found:
        print("Book not found.")


# -------------------------------
# View Catalog
# -------------------------------
def view_catalog():

    if len(library) == 0:
        print("No books in library.")
        return

    print("\n====== LIBRARY CATALOG ======")

    for isbn, book in library.items():

        print("--------------------------------")
        print("ISBN :", isbn)
        print("Title :", book["title"])
        print("Author :", book["author"])

        if book["available"]:
            print("Status : Available")
        else:
            print("Status : Issued")
            print(
                "Borrower :",
                book["borrower_name"]
            )


# -------------------------------
# Library Report
# -------------------------------
def library_report():

    total = len(library)
    issued = 0
    available = 0

    for book in library.values():
        if book["available"]:
            available += 1
        else:
            issued += 1

    print("\n===== LIBRARY REPORT =====")
    print("Total Books :", total)
    print("Available Books :", available)
    print("Issued Books :", issued)


# -------------------------------
# Export Catalog
# -------------------------------
def export_catalog():

    file = open("library_report.txt", "w")

    for isbn, book in library.items():

        file.write(
            f"ISBN : {isbn}\n"
        )

        file.write(
            f"Title : {book['title']}\n"
        )

        file.write(
            f"Author : {book['author']}\n"
        )

        if book["available"]:
            file.write("Status : Available\n")
        else:
            file.write("Status : Issued\n")

        file.write("----------------------\n")

    file.close()

    print(
        "Catalog exported to library_report.txt"
    )


# =========================================
# MAIN PROGRAM
# =========================================

while True:

    print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. View All")
    print("6. Library Report")
    print("7. Export Catalog")
    print("8. Exit")

    choice = input("Enter choice : ")

    if choice == "1":
        add_book()

    elif choice == "2":
        issue_book()

    elif choice == "3":
        return_book()

    elif choice == "4":
        search_book()

    elif choice == "5":
        view_catalog()

    elif choice == "6":
        library_report()

    elif choice == "7":
        export_catalog()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

