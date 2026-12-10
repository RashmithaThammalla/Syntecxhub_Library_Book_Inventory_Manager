
import json
import os


# Book Class
class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }


# Library Class
class Library:
    def __init__(self):
        self.filename = "books.json"

        # Dictionary for quick lookup
        self.books = {}

        self.load_books()

    # Load books from JSON file
    def load_books(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)

                for item in data:
                    book = Book(
                        item["book_id"],
                        item["title"],
                        item["author"],
                        item.get("issued", False)
                    )
                    self.books[book.book_id] = book

            except (json.JSONDecodeError, KeyError, TypeError):
                print("Warning: Could not load book records.")

    # Save books to JSON file
    def save_books(self):
        data = [
            book.to_dict()
            for book in self.books.values()
        ]

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    # Add a new book
    def add_book(self):
        book_id = input("Enter Book ID: ").strip()

        if not book_id:
            print("Book ID cannot be empty!")
            return

        if book_id in self.books:
            print("Book ID already exists!")
            return

        title = input("Enter Book Title: ").strip()
        author = input("Enter Author Name: ").strip()

        if not title or not author:
            print("Title and author cannot be empty!")
            return

        book = Book(book_id, title, author)

        self.books[book_id] = book
        self.save_books()

        print("Book added successfully!")

    # Display all books
    def display_books(self):
        if not self.books:
            print("No books available in the library.")
            return

        print("\n" + "=" * 75)
        print("{:<12} {:<25} {:<20} {:<12}".format(
            "BOOK ID", "TITLE", "AUTHOR", "STATUS"
        ))
        print("=" * 75)

        for book in self.books.values():
            status = "Issued" if book.issued else "Available"

            print("{:<12} {:<25} {:<20} {:<12}".format(
                book.book_id,
                book.title[:24],
                book.author[:19],
                status
            ))

        print("=" * 75)

    # Search books by title or author
    def search_book(self):
        keyword = input(
            "Enter book title or author to search: "
        ).strip().lower()

        if not keyword:
            print("Please enter a search keyword!")
            return

        found = []

        for book in self.books.values():
            if (keyword in book.title.lower()
                    or keyword in book.author.lower()):
                found.append(book)

        if found:
            print("\nSearch Results:")

            for book in found:
                status = "Issued" if book.issued else "Available"

                print(
                    f"ID: {book.book_id} | "
                    f"Title: {book.title} | "
                    f"Author: {book.author} | "
                    f"Status: {status}"
                )
        else:
            print("No matching books found!")

    # Issue a book
    def issue_book(self):
        book_id = input("Enter Book ID to issue: ").strip()

        if book_id not in self.books:
            print("Book not found!")
            return

        book = self.books[book_id]

        if book.issued:
            print("This book is already issued!")
            return

        book.issued = True
        self.save_books()

        print(f"Book '{book.title}' issued successfully!")

    # Return a book
    def return_book(self):
        book_id = input("Enter Book ID to return: ").strip()

        if book_id not in self.books:
            print("Book not found!")
            return

        book = self.books[book_id]

        if not book.issued:
            print("This book has not been issued!")
            return

        book.issued = False
        self.save_books()

        print(f"Book '{book.title}' returned successfully!")

    # Generate library report
    def generate_report(self):
        total_books = len(self.books)

        issued_books = sum(
            1 for book in self.books.values()
            if book.issued
        )

        available_books = total_books - issued_books

        print("\n======= LIBRARY REPORT =======")
        print(f"Total Books     : {total_books}")
        print(f"Issued Books    : {issued_books}")
        print(f"Available Books : {available_books}")
        print("==============================")

    # Main menu
    def menu(self):
        while True:
            print("\n===== LIBRARY BOOK INVENTORY MANAGER =====")
            print("1. Add Book")
            print("2. Display All Books")
            print("3. Search Book")
            print("4. Issue Book")
            print("5. Return Book")
            print("6. Generate Report")
            print("7. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_book()

            elif choice == "2":
                self.display_books()

            elif choice == "3":
                self.search_book()

            elif choice == "4":
                self.issue_book()

            elif choice == "5":
                self.return_book()

            elif choice == "6":
                self.generate_report()

            elif choice == "7":
                print("Thank you for using Library Manager!")
                break

            else:
                print("Invalid choice! Please try again.")


# Main Program
if __name__ == "__main__":
    library = Library()
    library.menu()
