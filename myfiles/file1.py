"""personal library manager"""
import json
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
        if book.rating < 1 or book.rating > 10:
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
                print("invalid number for deleting")
                return

            choose2 = books[choose1 - 1]
            books.remove(choose2)
            print("deleted")

        except ValueError:
            print("just enter a number")
    
    
    def read_book(self):
        if not books:
            print("library is empty")
            return
        for index, item in enumerate(books, start=1):
            print(f"{index} - title: {item['title']} - author: {item['author']} - book_id: {item['id']} - genre: {item['genre']} - pages: {item['pages']} - rating: {item['rating']} - reading_status: {item['is_read']}")
        try:
            part1 = int(input("which book you read: "))
            if part1 < 1 or part1 > len(books):
                print("invalid number")
                return
            part2 = books[part1 - 1]
            part2["is_read"] = True
            print("mark as read! ")
            
        except ValueError:
            print("just enter a number")
        

    def filtering_by_genre(self):
        if not books:
            print("library is empty")
            return
        
        filter_book = []
        question= input("enter genre: ").strip().lower()
        for book in books:
            if book["genre"].lower() == question:
                filter_book.append(book)
        if filter_book:
            print(f"books in {question} genre is/are: ")
            for book in filter_book:
                print(f"title: {book['title']} - author: {book['author']} - rating: {book['rating']}")                
        else:
            print("this genre is not in list")
            
    def highest_rated_book(self):
        if not books:
            print("library is empty")
            return
        highest_rate=0
        highest_name=""
        for book in books:
            if book["rating"] >  highest_rate:
                highest_rate = book["rating"]
                highest_name = book["title"]
        print(f"the highest rating belongs to {highest_name} with {highest_rate} as rating")
        
    
    def unread_books(self):
        if not books:
            print("library is empty")
            return
        
        for book in books:
            if not book["is_read"]:
                print(book["title"]) 
                
    def edit_books(self):
        if not books:
            print("library is empty")
            return
        
        for index, book in enumerate(books, start= 1):
            print(f"{index} - title: {book['title']} - author: {book['author']} - book_id: {book['id']} - genre: {book['genre']} - pages: {book['pages']} - rating: {book['rating']} - reading_status: {book['is_read']}")
        try:
            book_editing1 = int(input("which book you want to update: "))   
            if book_editing1 < 1 or book_editing1 > len(books):
                print("invalid number")
                return
            book_update = books[book_editing1 - 1]
            print("which number you want to update")
            print("1- title / 2- author / 3- genre / 4- pages / 5- rating")
            choose_part = int(input("enter your number: "))
            if choose_part == 1:
                new_title = input("enter new title: ")
                if new_title == "":
                    print("invalid title")
                    return
                book_update["title"] = new_title
            elif choose_part == 2:
                new_author = input("enter new author: ")
                if new_author == "":
                    print("invalid author")
                    return
                book_update["author"] = new_author
            elif choose_part == 3:
                new_genre = input("enter new genre: ")
                if new_genre =="":
                    print("invalid genre")
                    return
                book_update["genre"] = new_genre
            elif choose_part == 4:
                new_pages = int(input("enter new pages: "))
                if new_pages <= 0:
                    print("invalid pages")
                    return
                book_update["pages"] = new_pages
            elif choose_part == 5:
                new_rating = float(input("enter new rating: "))
                if new_rating < 1 or new_rating > 10:
                    print("invalid rating")
                    return
                book_update["rating"] = new_rating
            else:
                print("this number not allowed")
                return
            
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
    print("7. highest rated book")
    print("8. show unread books")
    print("9. update books")
    print("10. exit")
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
            rating = float(input(f"what is your rating for {title}: "))
            book_info = Book(title, author, book_id, genre, pages, rating)
            manager.add_book(book_info)

        elif number == 2:
            manager.show_all()

        elif number == 3:
            manager.search_books()

        elif number == 4:
            manager.delete_books()
            
        elif number == 5:
            manager.read_book()
            
        elif number == 6:
            manager.filtering_by_genre()
            
        elif number == 7:
            manager.highest_rated_book()
            
        elif number == 8:
            manager.unread_books()
            
        elif number == 9:
            manager.edit_books()

        elif number == 10:
            with open(file_path, "w") as file:
                json.dump(books, file, indent= 4)
                print("goodbye")
                break
                
    except ValueError:
            print("just enter a number")        
            
    with open("library.json", "w") as file:
        json.dump(books, file, indent=4)
