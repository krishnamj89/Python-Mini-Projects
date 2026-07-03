import csv
import os

DATA_FILE = "library_data.csv"
FIELDNAMES = ["book_id", "title", "author", "status", "borrower"]


def load_books():
    books = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                books.append(row)
    return books


def save_books(books):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(books)


def next_id(books):
    if not books:
        return 1
    return max(int(b["book_id"]) for b in books) + 1


def add_book(books):
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    book = {"book_id": str(next_id(books)), "title": title, "author": author,
            "status": "available", "borrower": ""}
    books.append(book)
    save_books(books)
    print(f"Added '{title}' with ID {book['book_id']}.")


def list_books(books):
    if not books:
        print("No books yet.")
        return
    for b in books:
        print(f"{b['book_id']} | {b['title']} | {b['author']} | {b['status']} | {b['borrower']}")


def find_book(books, book_id):
    for b in books:
        if b["book_id"] == book_id:
            return b
    return None


def borrow_book(books):
    book_id = input("Book ID: ").strip()
    book = find_book(books, book_id)
    if not book:
        print("No such book.")
        return
    if book["status"] == "borrowed":
        print("Already borrowed.")
        return
    book["borrower"] = input("Borrower name: ").strip()
    book["status"] = "borrowed"
    save_books(books)
    print("Book borrowed.")


def return_book(books):
    book_id = input("Book ID: ").strip()
    book = find_book(books, book_id)
    if not book or book["status"] != "borrowed":
        print("Not currently borrowed.")
        return
    book["status"] = "available"
    book["borrower"] = ""
    save_books(books)
    print("Book returned.")


def search_books(books):
    term = input("Search term: ").strip().lower()
    matches = [b for b in books if term in b["title"].lower() or term in b["author"].lower()]
    list_books(matches)


MENU = """
1. Add book
2. List books
3. Search books
4. Borrow book
5. Return book
6. Exit
"""


def main():
    books = load_books()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_book(books)
        elif choice == "2":
            list_books(books)
        elif choice == "3":
            search_books(books)
        elif choice == "4":
            borrow_book(books)
        elif choice == "5":
            return_book(books)
        elif choice == "6":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
