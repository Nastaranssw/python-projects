"""personal expense analyser"""
import json
from datetime import datetime
from pathlib import Path
from random import randint

path_file = Path("price.json")
if not path_file.exists():
    with open(path_file, "w") as file:
        json.dump([], file)
with open(path_file, "r") as file:
    prices = json.load(file)


class Expense:
    def __init__(self, title, amount, price_id, category, feeling):
        self.title = title
        self.amount = amount
        self.price_id = price_id
        self.category = category
        self.feeling = feeling
        self.created_at = datetime.now()  


class ExpenseManager:
    def __init__(self):
        self.expenses = []
        
        
        
manager = ExpenseManager()
while True:
    print(" --PERSONAL EXPENSE ANALYZER-- ")
    print("1- add expense")
    print("2- show all expenses")
    print("3- search expense")
    print("4- delete expense")
    print("5- calculate total average")
    print("6- calculate average expense")
    print("7- show highest expense")
    print("8- show lowest expense")
    print("9- analyze expenses by category")
    print("10- exit")