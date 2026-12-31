import pytest
from logic import FinanceManager
from datetime import date


def test_finance_manager_add_category():

     #Arrange
     manager = FinanceManager()
     category = 2

     #Act - Arrange
     with pytest.raises(ValueError):
          manager.add_category(category)


def test_finance_manager_add_movement():

    # Arrange
    manager = FinanceManager()
    movement = "Day"

    # Act - Assert
    with pytest.raises(ValueError):
        manager.add_movement(movement)


def test_finance_manager_filter_movements():
     # Arrange
     manager = FinanceManager()
     start_date = date(2026, 2, 27)
     end_date = date(2026, 2, 25)

     #Act - Assert
     with pytest.raises(ValueError):
          manager.filter_movements(start_date, end_date)
     




