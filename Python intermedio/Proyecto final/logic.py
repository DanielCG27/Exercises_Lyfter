from models import Category, Movement


# Clase gestor de finanzas
class FinanceManager:

    # Constructor
    def __init__(self):

        # Lista vacia para categorias
        self.categories = []
        # Lista vacía para Movement
        self.movements = []

    # Funcion para agregar categorias
    def add_category(self, category):

        if not isinstance(category, Category):
            raise ValueError("The value is incorrect")

         # Para decirle al programa que no repita categorías
        for c in self.categories:
            if category.name.lower() == c.name.lower():
                raise ValueError("That name exists already")

        # Agregamos la categoría a la lista del gestor.
        self.categories.append(category)

       
    

    # Función para agregar movimientos
    def add_movement(self, movement):

        if not isinstance(movement, Movement):
            raise ValueError("The movement is incorrect")

        # Aquí valido si no existen categorías, no se agrega el movimiento
        if not self.categories:
            raise ValueError("No categories available")

        # Comprueba si la categoría asociada al movimiento no está registrada
        if movement.category not in self.categories:
            raise ValueError("Category is not registered")

        # Agregamos los movimientos a la lista del gestor
        self.movements.append(movement)


    # Función para filtrar fechas

    def filter_movements(self, start_date, end_date):
        if start_date > end_date:
            raise ValueError("The date is incorrect")
        filtered_movements = []
        for movement in self.movements:
            if start_date <= movement.movement_date <= end_date:
                filtered_movements.append(movement)

            
        return filtered_movements

        
