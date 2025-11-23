import csv
import os

FILENAME = "books.csv"


# ---------------- BOOK CLASS ----------------
class Book:
    def __init__(self, title, author, book_id, status="available"):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.status = status

    def issue(self):
        if self.status == "issued":
            return "Book is already issued."
        self.status = "issued"
        return "Book issued successfully."

    def return_book(self):
        if self.status == "available":
            return "Book is not issued yet."
        self.status = "available"
        return "Book returned successfully."

    def to_list(self):
        return [self.title, self.author, self.book_id, self.status]

    def __str__(self):
        return f"{self.title} | {self.author} | ID: {self.book_id} | {self.status}"


# ---------------- LIBRARY CLASS ----------------
class Library:
    def __init__(self):
        self.books = []
        self.load_books()

    def load_books(self):
        if not os.path.exists(FILENAME):
            return
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                title, author, book_id, status = row
                self.books.append(Book(title, author, book_id, status))

    def save_books(self):
        with open(FILENAME, "w", newline="") as file:
            writer = csv.writer(file)
            for book in self.books:
                writer.writerow(book.to_list())

    def add_book(self, book):
        # check duplicate ID
        for b in self.books:
            if b.book_id == book.book_id:
                return "A book with this ID already exists."

        self.books.append(book)
        self.save_books()
        return "Book added successfully."

    def search_by_title(self, title):
        result = []
        for book in self.books:
            if title.lower() in book.title.lower():
                result.append(book)
        return result

    def get_book_by_id(self, book_id):
        for b in self.books:
            if b.book_id == book_id:
                return b
        return None


# ---------------- MENU ----------------
def main():
    library = Library()

    while True:
        print("\n===== Library Menu =====")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View All Books")
        print("5. Search Book")
        print("6. Exit")

        choice = input("Enter choice: ")

        # ADD BOOK
        if choice == "1":
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            book_id = input("Enter Book ID: ")
            book = Book(title, author, book_id)
            print(library.add_book(book))

        # ISSUE BOOK
        elif choice == "2":
            book_id = input("Enter Book ID to issue: ")
            book = library.get_book_by_id(book_id)
            if book:
                print(book.issue())
                library.save_books()
            else:
                print("Book not found.")

        # RETURN BOOK
        elif choice == "3":
            book_id = input("Enter Book ID to return: ")
            book = library.get_book_by_id(book_id)
            if book:
                print(book.return_book())
                library.save_books()
            else:
                print("Book not found.")

        # VIEW ALL
        elif choice == "4":
            if not library.books:
                print("No books available.")
            else:
                for b in library.books:
                    print(b)

        # SEARCH
        elif choice == "5":
            title = input("Enter title to search: ")
            result = library.search_by_title(title)
            if not result:
                print("No matching books found.")
            else:
                for b in result:
                    print(b)

        # EXIT
        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")
            

if __name__ == "__main__":
    main()
