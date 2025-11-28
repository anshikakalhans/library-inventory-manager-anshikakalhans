"""Command-line interface for Library Inventory Manager."""
from pathlib import Path
import sys

from library_manager.book import Book
from library_manager.inventory import LibraryInventory

# Ensure catalog.json is placed in project root (two levels up from this file)
DEFAULT_CATALOG = Path(__file__).resolve().parents[1] / "catalog.json"
inv = LibraryInventory(file_path=DEFAULT_CATALOG)


def print_menu():
    print("\n=== Library Inventory Manager ===")
    print("1) Add Book")
    print("2) Issue Book (by ISBN)")
    print("3) Return Book (by ISBN)")
    print("4) View All Books")
    print("5) Search by Title")
    print("6) Search by ISBN")
    print("7) Exit")


def safe_input(prompt: str) -> str:
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting.")
        sys.exit(0)


def add_book_flow():
    print("\n-- Add Book --")
    title = safe_input("Title: ")
    author = safe_input("Author: ")
    isbn = safe_input("ISBN: ")
    if not (title and author and isbn):
        print("All fields are required. Book not added.")
        return
    try:
        inv.add_book(Book(title=title, author=author, isbn=isbn))
        print("Book added successfully.")
    except ValueError as e:
        print("Error:", e)


def issue_flow():
    print("\n-- Issue Book --")
    isbn = safe_input("ISBN: ")
    if not isbn:
        print("ISBN required.")
        return
    if inv.issue_by_isbn(isbn):
        print("Book issued.")
    else:
        print("Cannot issue: ISBN not found or book already issued.")


def return_flow():
    print("\n-- Return Book --")
    isbn = safe_input("ISBN: ")
    if not isbn:
        print("ISBN required.")
        return
    if inv.return_by_isbn(isbn):
        print("Book returned.")
    else:
        print("Cannot return: ISBN not found or book was not issued.")


def view_all_flow():
    print("\n-- All Books --")
    books = inv.display_all()
    if not books:
        print("No books in catalog.")
        return
    for b in books:
        print("-", b)


def search_title_flow():
    query = safe_input("\nEnter title (partial allowed): ")
    if not query:
        print("Query required.")
        return
    results = inv.search_by_title(query)
    if not results:
        print("No matches.")
        return
    for b in results:
        print("-", b)


def search_isbn_flow():
    isbn = safe_input("\nEnter ISBN: ")
    if not isbn:
        print("ISBN required.")
        return
    b = inv.search_by_isbn(isbn)
    if b:
        print(b)
    else:
        print("Not found.")


def main():
    print("Welcome to Library Inventory Manager — CLI")
    while True:
        print_menu()
        choice = safe_input("Choose an option (1-7): ")
        if choice == "1":
            add_book_flow()
        elif choice == "2":
            issue_flow()
        elif choice == "3":
            return_flow()
        elif choice == "4":
            view_all_flow()
        elif choice == "5":
            search_title_flow()
        elif choice == "6":
            search_isbn_flow()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter number 1-7.")


if __name__ == "__main__":
    main()
