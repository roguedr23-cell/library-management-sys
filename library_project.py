import json
import os
from datetime import datetime
from pprint import pp
import statistx


def load_books():
    if os.path.exists("books.json"):
        with open("books.json", "r") as file:
            return json.load(file)
    return []


def save_books(books):
    with open("books.json", "w") as file:
        json.dump(books, file, indent=4)


def add_book(books):

    book_title = input("Enter the book title: ").title()
    author_name = input("Enter the author's name for the book: ").title()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    book = {
        "id": len(books) + 1,
        "title": book_title,
        "author": author_name,
        "time_added": now,
        "available": True,
    }

    books.append(book)
    print("Book added successfully")
    return books


def borrow_book(books):

    book_id = int(input("Enter the book ID: "))

    for book in books:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                save_books(books)
                print("Book borrowed successfully")

            else:
                print("Book is already borrowed")
            return

    print("Book not found")


def return_book(books):

    try:
        book_id = int(input("Enter the book ID: "))
    except ValueError:
        print("Enter a valid ID")

    for book in books:
        if book["id"] == book_id:
            if not book["available"]:
                book["available"] = True
                save_books(books)
                print("Book returned successfully")

            else:
                print("Book is already available")
            return

    print("Book not found")


def view_books(books):

    if len(books) == 0:
        print("There are no books yet")

    for i, book in enumerate(books, start=1):
        print(f"\nBOOK {i}")
        print("ID: ", book["id"])
        print("TITLE: ", book["title"])
        print("AUTHOR: ", book["author"])
        print("TIME ADDED: ", book["time_added"])
        print("AVAILABLE: ", book.get("available", "Key is missing"))
    print("\nDone")


def search_book(books):

    search = input("Enter the title of the book: ")

    for book in books:
        if book["title"].lower() == search.lower():
            print("\nBook found")
            pp(book, indent=4, width=40)
            return
    else:
        print("Book not found")


def delete_book(books):

    deleted = int(input("Enter book ID to be deleted: "))
    new_books = []
    book_found = False

    for book in books:
        if deleted == book["id"]:
            book_found = True
        else:
            new_books.append(book)

    if book_found:
        print(f"Book with ID {deleted} deleted successfuly")
    else:
        print("Book ID not found")

    return new_books


def main():
    books = load_books()

    while True:
        print("\n---WELCOME TO THE OLD TOWN LIBRARY---")
        print("\nMake a choice")
        print("1. Add book")
        print("2. Borrow book")
        print("3. Return borrowed book")
        print("4. View books")
        print("5. Search for a book")
        print("6. Delete book")
        print("7. View library stats")
        print("8. Exit")

        choice = input("Make a choice: ")

        if choice == "1":
            books = add_book(books)
            save_books(books)
        elif choice == "2":
            borrow_book(books)
        elif choice == "3":
            return_book(books)
        elif choice == "4":
            view_books(books)
        elif choice == "5":
            search_book(books)
        elif choice == "6":
            books = delete_book(books)
            save_books(books)
        elif choice == "7":
            statistx.library_statistics(books)
        elif choice == "8":
            save_books(books)
            print("Exiting system")
            break
        else:
            print("Please enter a valid choice")


if __name__ == "__main__":
    main()
