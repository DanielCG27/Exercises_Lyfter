import json
from models import Category, Movement
from logic import FinanceManager
import csv

def save_data(filename, data):
    main_dict = {"categories":[], "movements":[]}
    
    for category in data.categories:
        main_dict["categories"].append({
            "name" : category.name,
            "color" : category.color
        })
    
    for movement in data.movements:
        main_movement = {"title" : movement.title,
                        "amount" : movement.amount,
                        "category" : movement.category.name,
                        "type" : movement.type,
                        "movement_date" : movement.movement_date.strftime("%d/%m/%Y")
        }
            
        main_dict["movements"].append(main_movement)


    try:
        with open(filename, "w", encoding= "utf-8") as file:
            json.dump(main_dict, file)

    except PermissionError:
        raise PermissionError("You don´t have permission to write to the file")
    except FileNotFoundError:
        raise FileNotFoundError("File not found")
    except TypeError:
        raise TypeError("Data incorrect")


def load_data(filename):
    try: 
        with open(filename, "r", encoding= "utf-8") as file:
            main_dict = json.load(file)

    except FileNotFoundError:
        return FinanceManager()

    manager = FinanceManager()

    for category in main_dict["categories"]:
        name = category["name"]
        color = category["color"]
        new_category = Category(name, color)
        manager.add_category(new_category)


    for movement in main_dict["movements"]:
        title = movement["title"]
        amount = movement["amount"]
        category = movement["category"]
        type = movement["type"]
        movement_date = movement["movement_date"]
        registered_category = None
        

        for category_object in manager.categories:
            if category == category_object.name:
                registered_category = category_object


        new_movement = Movement(title, amount, registered_category, type, movement_date)

        manager.add_movement(new_movement)

    return manager


def export_to_csv(filename, data):

    total_income = 0
    total_expenses = 0

    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Headers
            writer.writerow(["Date", "Title", "Amount", "Category", "Type"])

            # Movements
            for movement in data.movements:

                writer.writerow([
                    movement.movement_date.strftime("%d/%m/%Y"),
                    movement.title,
                    movement.amount,
                    movement.category.name,
                    movement.type
                ])

                if movement.type == "income":
                    total_income += movement.amount
                else:
                    total_expenses += abs(movement.amount)

            # Financial totals
            writer.writerow([])
            writer.writerow(["Total income", total_income])
            writer.writerow(["Total expenses", total_expenses])
            writer.writerow(["Net balance", total_income - total_expenses])

    except PermissionError:
        raise PermissionError("You don't have permission to write to the file")