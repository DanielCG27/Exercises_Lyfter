import FreeSimpleGUI as sg

from models import Category, Movement
from logic import FinanceManager
from validations import validate_amount, validate_category, validate_date, validate_movement_type, validate_title
from persistence import save_data, load_data, export_to_csv


def main_window(manager):
    headings = ["Date", "Title", "Amount", "Category", "Type"]
    data = get_movements_data(manager.movements)

    layout = [[sg.Text("Personal Finance Manager")],
              [sg.Button("Add Income"), sg.Button("Add Expense")],
              [sg.Button("Add Category"), sg.Button("Export CSV")],
              [sg.Table(values=data, headings=headings, key= "-TABLE-", num_rows= 10, auto_size_columns= True)],
              [sg.Text("Start Date")],
              [sg.Input(key= "-START-DATE-")],
              [sg.Text("End Date")],
              [sg.Input(key= "-END-DATE-")],
              [sg.Button("Filter"), sg.Button("Show All")]]

    window = sg.Window("Finance Project", layout)
    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED:
            break

        if event == "Add Category":
            category_window(manager)

        if event == "Add Expense":
            expense_window(manager)
            data = get_movements_data(manager.movements)
            window["-TABLE-"].update(values=data)

        if event == "Add Income":
            income_window(manager)
            data = get_movements_data(manager.movements)
            window["-TABLE-"].update(values=data)

        if event == "Export CSV":
            export_to_csv("finance_data.csv", manager)
            sg.popup("CSV exported successfully")

        if event == "Filter":
            try:
                recover_start_date = values["-START-DATE-"]
                recover_end_date = values["-END-DATE-"]
                save_start = validate_date(recover_start_date)
                save_end = validate_date(recover_end_date)
                filtered_movements = manager.filter_movements(save_start, save_end)
                data = get_movements_data(filtered_movements)
                window["-TABLE-"].update(values=data)

            except ValueError as error:
                sg.popup_error(f"Error: {error}")

        if event == "Show All":
            data = get_movements_data(manager.movements)
            window["-TABLE-"].update(values=data)
            window["-START-DATE-"].update("")
            window["-END-DATE-"].update("")

       

    save_data("finance_data.json", manager)

    window.close()


def category_window(manager):
    layout = [[sg.Text("Category Name")],
              [sg.Input(key= "-CATEGORY-")],
              [sg.ColorChooserButton("Choose Color", target= "-COLOR-")],
              [sg.Input(key= "-COLOR-")],
              [sg.Button("Add category")]]

    window2 = sg.Window("Category", layout)
    while True:
        event, values = window2.read()

        if event == sg.WIN_CLOSED:
            break

        if event == "Add category":
            category_name = values["-CATEGORY-"]
            color = values["-COLOR-"]

            if not color:
                color = "#FFFFFF"

            try:
                validation_category = validate_category(category_name)
                category_class = Category(validation_category, color)
                manager.add_category(category_class)
                break

            except ValueError as error:
                sg.popup_error(f"Error: {error}")


    window2.close()


def expense_window(manager):
    categories = []

    for category in manager.categories:
        categories.append(category.name)
    if not categories:
        sg.popup_error("Categories not available")
        return

    



    layout = [[sg.Text("Title")],
              [sg.Input(key= "-EXPENSE-")],
              [sg.Text("Amount")],
              [sg.Input(key= "-AMOUNT-")],
              [sg.Text("Category")],
              [sg.Combo(categories, key= "-CATEGORY-")],
              [sg.Text("Date")],
              [sg.Input(key= "-DATE-")],
              [sg.Button("Add Expense")]]

    window3 = sg.Window("Expense", layout)
    while True:
        event, values = window3.read()

        if event == sg.WIN_CLOSED:
            break

        if event == "Add Expense":
            try:
            
                expense_name = values["-EXPENSE-"]
                amount = values["-AMOUNT-"]
                category_name = values["-CATEGORY-"]
                movement_date = values["-DATE-"]

                title_validation = validate_title(expense_name)
                expense_amount = float(amount) * -1
                amount_validation = validate_amount(expense_amount, "expense")
                category_validation = validate_category(category_name)
                

                category_object = None
                for i in manager.categories:
                    
                    if i.name == category_validation:
                        category_object = i

                if category_object is None:
                    raise ValueError("Category not found")
                
                expense_movement = Movement(
                    title_validation,
                    amount_validation,
                    category_object,
                    "expense",
                    movement_date
                )
                manager.add_movement(expense_movement)
                break
            except ValueError as error:
                sg.popup_error(f"Error: {error}")

    window3.close()



def income_window(manager):
    categories = []

    for category in manager.categories:
        categories.append(category.name)

    if not categories:
        sg.popup_error("Categories not available")
        return

    layout = [[sg.Text("Title")],
              [sg.Input(key="-INCOME-")],
              [sg.Text("Amount")],
              [sg.Input(key="-AMOUNT-")],
              [sg.Text("Category")],
              [sg.Combo(categories, key="-CATEGORY-")],
              [sg.Text("Date")],
              [sg.Input(key="-DATE-")],
              [sg.Button("Add Income")]]

    window4 = sg.Window("Income", layout)

    while True:
        event, values = window4.read()

        if event == sg.WIN_CLOSED:
            break

        if event == "Add Income":
            try:
                income_name = values["-INCOME-"]
                amount = values["-AMOUNT-"]
                category_name = values["-CATEGORY-"]
                movement_date = values["-DATE-"]

                title_validation = validate_title(income_name)
                amount_validation = validate_amount(amount, "income")
                category_validation = validate_category(category_name)
                

                category_object = None

                for i in manager.categories:
                    if i.name == category_validation:
                        category_object = i

                if category_object is None:
                    raise ValueError("Category not found")

                income_movement = Movement(
                    title_validation,
                    amount_validation,
                    category_object,
                    "income",
                    movement_date
                )

                manager.add_movement(income_movement)
                break

            except ValueError as error:
                sg.popup_error(f"Error: {error}")

    window4.close()


# Esta función es para que la tabla reciba la información correspondiente
def get_movements_data(movements):
    rows = []

    for movement in movements:
        movement_data = [movement.movement_date.strftime("%d/%m/%Y"), movement.title, movement.amount, movement.category.name, movement.type]
        rows.append(movement_data)
    return rows


