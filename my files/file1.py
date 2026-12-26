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