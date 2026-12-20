"""
Exercise 5: Mini Project - Library Management System
Goal: combine classes, objects, constructors, attributes,
instance methods and class methods in one small application.
"""

class Library:
    """A class that stores the information of one book."""

    # Class attribute: the same library name for every book
    library_name = "ITC Library"

    def __init__(self, book, author, book_id):
        """Constructor: set the title, author and ID of the book."""
        self.book = book
        self.author = author
        self.book_id = book_id

    def book_name(self):
        """Instance method: return the book title."""
        return self.book

    def book_author(self):
        """Instance method: return the author's name."""
        return self.author

    def book_number(self):
        """Instance method: return the book ID."""
        return self.book_id

    @classmethod
    def get_library_info(cls):
        """Class method: return the library header text."""
        return f"========== {cls.library_name.upper()} =========="


# Create three Library objects (three books)
book1 = Library("Python Programming", "Say Ol", "220918")
book2 = Library("Data Science", "John Smith", "220919")
book3 = Library("Machine Learning", "Tom Mitchell", "220920")

# Print the library header (class method called from the class)
print(Library.get_library_info())

# Loop through the books and display all information
# enumerate(..., start=1) gives us the numbers 1, 2, 3
for i, b in enumerate([book1, book2, book3], start=1):
    print(f"\nBook {i}")
    print(f"Title : {b.book_name()}")
    print(f"Author : {b.book_author()}")
    print(f"Book ID : {b.book_number()}")
