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
        
    def add_expense(self, expense):
        if expense.title.strip() == "":
            print("invalid title")
            return
        if expense.amount <= 0:
            print("invalid amount")
            return
        if expense.category.strip().lower() == "":
            print("invalid category")
            return
        if expense.feeling <= 0 or expense.feeling > 10:
            print("invalid feeling value")
            return
        self.expenses.append(expense)
        prices.append({
            "title": expense.title,
            "amount": expense.amount,
            "id": expense.price_id,
            "category": expense.category,
            "feeling": expense.feeling,
            "created_at": expense.created_at.isoformat()
        })

    def show_all_details(self):
        if not prices:
            print("there is no expense")
            return
        
        for index, item in enumerate(prices, start=1):
            print(
                f"{index} - title: {item['title']} - price : {item['amount']} - price_id : {item['id']} - category : {item['category']} - feeling : {item['feeling']} - time : {item['created_at']}")

    def search_expense(self):
        try:     
            find = False
            
            searching = int(input("enter id for searching: "))
            for item in prices:
                if searching == item["id"]:
                    print("searching ... ")
                    print(f"{item['title']} - {item['id']}")
                    find = True
            if not find:
                print("this id in not in list")
        except ValueError:
            print("just enter a number")
    def delete_expense(self):
        for index, item in enumerate(prices, start=1):
            print(
                f"{index} - title: {item['title']} - price : {item['amount']} - price_id : {item['id']} - category : {item['category']} - feeling : {item['feeling']} - time : {item['created_at']}")
        try:
            choose1 = int(input("which number do you want to delete: "))
            if choose1 < 1 or choose1 > len(prices):
                print("invalid value")
                return
            choose2 = prices[choose1 - 1]
            prices.remove(choose2)
            print("deleted successfully")
            
        except ValueError:
            print("invalid value")
    
    def calculate_all_expense(self):
        total = 0
        for item in prices:
            total += item["amount"]
        print(f"all prices are {total}")

    def calculate_avg_expense(self):
        if not prices:
            print("there is no expense to calculate")
            return
        sum_expense = sum(item["amount"] for item in prices)
        average =round( sum_expense / len(prices))
        print(f"the average of all amounts are: {average}")
        
    def the_highest_amount(self):
        if not prices:
            print("there is no value")
            return
        max_amount = 0
        max_title = ""
        for item in prices:
            if item["amount"] > max_amount:
                max_amount = item["amount"]
                max_title = item["title"]
        print(f"the highest amount belongs to {max_title} with {max_amount} for prices")

    def the_lowest_amount(self):
        if not prices:
            print("prices is empty")
            return
        min_amount = min(item["amount"] for item in prices)
        for item in prices:
            if item["amount"] == min_amount:
                print(item["title"], min_amount)
                
    
    def analyzer_category(self):
        found = False
        category_name = input("enter category's title for analysing: ").strip().lower()
        for item in prices:
            if category_name == item["category"]:
                print(f"{item['title']} - {item['amount']}")
                found = True
        if not found:
            print(f"{category_name} not in category's name!")
        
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
    
    try:
        number = int(input("enter number from upper menu: "))
        if number == 1:

            title = input("enter expense title: ").strip()
            amount = float(input(f"enter {title}'s amount: "))
            price_id = randint(1, 9999)
            while any(price_id == item["id"] for item in prices):
                price_id = randint(1, 9999)
            category = input(f"enter category of {title}: ").strip().lower()
            feeling = int(input(f"what's your feeling after {title}: (10.most, 1.less) "))
            user = Expense(title, amount, price_id, category, feeling)
            manager.add_expense(user)
            
        elif number == 2:
            manager.show_all_details()

        elif number == 3:
            manager.search_expense()

        elif number == 4:
            manager.delete_expense()
            
        elif number == 5:
            manager.calculate_all_expense()
            
        elif number == 6:
            manager.calculate_avg_expense()
            
        elif number == 7:
            manager.the_highest_amount()
            
        elif number == 8:
            manager.the_lowest_amount()
            
        elif number == 9:
            manager.analyzer_category()
            
        elif number == 10:
            with open(path_file, "w") as file:
                json.dump(prices, file, indent= 4)
                print("goodbye")
                break
        else:
            print("invalid number")
            
    except ValueError:
        print("just enter number")
    
    

    with open("price.json", "w") as file:
        json.dump(prices, file, indent=4)
