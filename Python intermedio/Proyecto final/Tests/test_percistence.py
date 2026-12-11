import os
from persistence import save_data
from logic import FinanceManager

def test_save_data():
    # Arrange
    manager = FinanceManager()
    filename = "Finance_data.json"
   

    # Act 
    save_data(filename, manager)

    # Assert
    assert os.path.exists(filename)