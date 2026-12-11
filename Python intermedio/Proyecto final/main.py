from persistence import load_data
from interfaces import main_window


manager = load_data("finance_data.json")
main_window(manager)