from validations import validate_date

class Category:

    # Contructor para la categoria
    def __init__(self, name, color="#FFFFFF"):

        if not isinstance(name, str):
            raise ValueError("You should place a title")
        if not name.strip():
            raise ValueError("You should place a title")
        self.name = name.strip()
        self.color = color


# Clase de movimiento financiero
class Movement:

    # Definimos el constructor con los datos del movimiento.
    def __init__(self, title, amount, category, type, movement_date):
        if type not in ["income", "expense"]:
            raise ValueError("Only Income or expense are allowed")

        if not isinstance(title, str):
            raise ValueError("You should place a title")
        if not title.strip():
            raise ValueError("You should place a title")

        if isinstance(amount, bool):
            raise ValueError("The value es incorrect")

        if not isinstance(amount,(int, float)):
            raise ValueError("You should place a number")
        if type == "income" and amount <= 0:
            raise ValueError("Is not allowed 0 or less than 0")
        if type == "expense" and amount >= 0:
            raise ValueError("Expense must have a negative number")

        if not isinstance(category, Category):
            raise ValueError("The category is incorrect")

        movement_date = validate_date(movement_date)

        
        
        self.title = title.strip()
        self.amount = amount
        self.category = category
        self.type = type
        self.movement_date = movement_date