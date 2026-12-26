"""personal library manager"""
import json
from datetime import datetime
from pathlib import Path
from random import randint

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
    def add_book(self, book):
        if book.title == "":
            print("invalid title")
            return
        if book.author == "":
            print("invalid author")
            return
        if book.genre == "":
            print("invalid genre")
            return
        if book.pages <= 0:
            print("invalid pages for book")
            return
        if book.rating < 0 or book.rating > 10:
            print("invalid rating")
            return
        for item in books:
            if item["title"] == book.title:
                print("this title is already exist!")
                return
        books.append({
            "title": book.title,
            "author": book.author,
            "id": book.book_id,
            "genre": book.genre,
            "pages": book.pages,
            "rating": book.rating,
            "is_read": False
        })

    def show_all(self):
        if not books:
            print("library is empty")
            return

        for index, item in enumerate(books, start=1):
            print(f"{index} - title: {item['title']} - author: {item['author']} - book_id: {item['id']} - genre: {item['genre']} - pages: {item['pages']} - rating: {item['rating']} - reading_status: {item['is_read']}")

    def search_books(self):
        if not books:
            print("thers has no books for searching")
            return

        print("you can search book by 2 options. 1. title/ 2. id")
        print("which option is comfortable for you.1 or 2?")
        try:
            choose = int(input("enter your option: "))
            if choose == 1:
                book_title = input("enter title for searching: ")
                found = False
                for item in books:
                    if book_title == item["title"]:
                        print("searching ..... ")
                        print(
                            f"{book_title} - {item['author']} - {item['id']} - {item['genre']} - {item['pages']} - {item['rating']}")
                        found = True
                if not found:
                    print("this book is not in list, you can add it")

            elif choose == 2:
                book_id_search = int(input("enter book id: "))
                find = False
                for value in books:
                    if book_id_search == value["id"]:
                        print("searching ....")
                        print(
                            f"{value['title']} - {value['author']} - {value['id']} - {value['genre']} - {value['pages']} - {value['rating']}")
                        find = True
                if not find:
                    print("this id is not in list, please check id and then try again")
            else:
                print("this option is not valid, try again later")

        except ValueError:
            print("just enter a number")

    def delete_books(self):
        if not books:
            print("library is empty")
            return

        for index, item in enumerate(books, start=1):
            print(f"{index} - title: {item['title']} - author: {item['author']} - book_id: {item['id']} - genre: {item['genre']} - pages: {item['pages']} - rating: {item['rating']} - reading_status: {item['is_read']}")
        try:
            choose1 = int(input("enter your number for choosing: "))
            if choose1 < 1 or choose1 > len(books):
                print("invalid nimber for deleting")
                return

            choose2 = books[choose1 - 1]
            books.remove(choose2)
            print("deleted")

        except ValueError:
            print("just enter a number")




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
