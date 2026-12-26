"""personal library manager"""
import json
from random import randint
from pathlib import Path
from datetime import datetime

file_path = Path("library.json")
if not file_path.exists():
    with open(file_path, "w") as file:
        json.dump([], file)
with open(file_path, "r") as file:
    books = json.load(file)


class Book:
    def __init__(self, title, author, book_id, genre, pages, rating):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.genre = genre
        self.pages = pages
        self.rating = rating
        self.is_read = False


class LibraryManager:
    pass



manager = LibraryManager()
while True:

    print(" -- personal library manager -- ")
    print("1. add book")
    print("2. show all book")
    print("3. search book")
    print("4. delete book")
    print("5. mark book as read")
    print("6. filter by genre")
    print("7. reading progress")
    print("8. highest rated book")
    print("9. show unread books")
    print("10. calculate readed books by ratings")
    print("11. update books")
    print("12. exit")
    try:
        number = int(input("enter a number from upper list: "))
        if number == 1:
            title = input("enter title: ")
            author = input(f"enter {title} author: ")
            book_id = randint(1, 9999)
            while any(item["id"] == book_id for item in books):
                book_id = randint(1, 9999)
            genre = input(f"enter {title} genre: ")
            pages = int(input(f"enter {title} pages: "))
            rating = int(input(f"what is your rating for {title}: "))
            book_info = Book(title, author, book_id, genre, pages, rating)
            manager.add_book(book_info)

        if number == 2:
            manager.show_all()

        if number == 3:
            manager.search_books()

        if number == 4:
            manager.delete_books()

        if number == 12:
            break
    except ValueError:
        print("just enter a number")

    with open("library.json", "w") as file:
        json.dump(books, file, indent=4)
