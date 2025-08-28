# Base class
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def book_info(self):
        return f"'{self.title}' by {self.author}, {self.pages} pages"
    
    def read(self):
        return f"You start reading {self.title} 📖"

# Derived class (Inheritance)
class EBook(Book):
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)   # call parent constructor
        self.__file_size = file_size            # private attribute (encapsulation)
    
    # Getter (to access private attribute)
    def get_file_size(self):
        return f"{self.__file_size} MB"
    
    # Setter (to modify private attribute safely)
    def set_file_size(self, new_size):
        self.__file_size = new_size
    
    # Overriding method (Polymorphism)
    def read(self):
        return f"You open the eBook '{self.title}' on your device 📱"

# Create objects
book1 = Book("The Alchemist", "Paulo Coelho", 208)
ebook1 = EBook("Python Basics", "Jane Doe", 350, 5)

# Usage
print(book1.book_info())
print(book1.read())

print(ebook1.book_info())
print("File size:", ebook1.get_file_size())
ebook1.set_file_size(6)
print("Updated file size:", ebook1.get_file_size())
print(ebook1.read())   # Polymorphism in action


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # This method will be overridden in subclasses
    def read(self):
        return f"You start reading the printed book '{self.title}' 📖"

class EBook(Book):
    def __init__(self, title, author, file_size):
        super().__init__(title, author)
        self.file_size = file_size

    # Polymorphism (same method name but different behavior)
    def read(self):
        return f"You open the eBook '{self.title}' on your tablet ({self.file_size} MB) 📱"

class AudioBook(Book):
    def __init__(self, title, author, length_hours):
        super().__init__(title, author)
        self.length_hours = length_hours

    # Polymorphism again
    def read(self):
        return f"You listen to the audiobook '{self.title}' ({self.length_hours} hours) 🎧"


# Polymorphism in action
library = [
    Book("The Alchemist", "Paulo Coelho"),
    EBook("Python Basics", "Jane Doe", 5),
    AudioBook("Atomic Habits", "James Clear", 6)
]

for item in library:
    print(item.read())
