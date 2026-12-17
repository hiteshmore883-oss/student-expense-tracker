
# OOP Practice Program

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def display_details(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Available:", self.is_available)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        for book in self.books:
            book.display_details()
            print("-------------------")

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title:
                if book.is_available:
                    book.is_available = False
                    print("Book borrowed successfully!")
                else:
                    print("Sorry! This book is already borrowed.")

                return

        print("Book not found.")
    def return_book(self, title):
     for book in self.books:
        if book.title == title:
            if not book.is_available:
                book.is_available = True
                print("Book returned successfully!")
            else:
                print("This book has not been borrowed.")

            return

    print("Book not found.")
                
# Creating Book objects
book1 = Book("Metamorphosis", "Franz Kafka")
book2 = Book("The Stranger", "Albert Camus")

# Creating Library object
library = Library()

# Adding books
library.add_book(book1)
library.add_book(book2)

# Displaying books
library.display_books()

# Borrowing a book
library.borrow_book("Metamorphosis")

# Displaying books again to check availability
library.display_books()
library.return_book()