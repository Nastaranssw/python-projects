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
