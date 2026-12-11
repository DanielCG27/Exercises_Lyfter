import pytest
from validations import validate_amount, validate_title

def test_validate_amount():

    # Arrange
    amount = 0
    movement_type = "income"

    # Act - Assert
    with pytest.raises(ValueError):
        validate_amount(amount, movement_type)


def test_validate_title():

    # Arrange
    title = "Food"

    #Act 
    result = validate_title(title)

    # Assert

    assert result == "Food"


