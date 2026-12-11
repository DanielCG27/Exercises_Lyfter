import pytest
from datetime import date
from models import Category, Movement


def test_category_init():
     # Arrange
     name = 2
     color = 4

     # Act - Assert
     with pytest.raises(ValueError):
          Category(name, color)



def test_movement_init():
    # Arrange
    title = 3
    amount = 1000
    category = Category("Food")
    movement_type = 2
    movement_date = "Hello"

    # Act - Assert
    with pytest.raises(ValueError):
        Movement(title, amount, category, movement_type, movement_date)






