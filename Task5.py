import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLineEdit,
    QPushButton,
    QLabel,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout
)

# Global shopping list
shopping_list = []   # list of item names (strings)
prices = []          # list of item prices (floats)

def add_item():
    """
    Get item name + price from inputs,
    validate, update lists, update display.
    """
    item_name = item_input.text().strip()
    item_price_text = price_input.text().strip()

    # basic validation
    if item_name == "":
        status_label.setText("Error: item name cannot be empty.")
        return

    try:
        item_price = float(item_price_text)
    except ValueError:
        status_label.setText("Error: price must be a number.")
        return

    # store values
    shopping_list.append(item_name)
    prices.append(item_price)

    # clear inputs for next entry
    item_input.clear()
    price_input.clear()

    # feedback
    status_label.setText(f"Added '{item_name}' (${item_price:.2f})")

    # refresh UI
    update_display()


def calculate_total():
    """
    Sum up all prices and return total.
    """
    total = sum(prices)
    return total


def update_display():
    """
    1. Show all items with their prices in the text area
    2. Show total in the total_label
    """
    # Build a nice list text
    lines = []
    for name, price in zip(shopping_list, prices):
        lines.append(f"{name} - ${price:.2f}")
    all_items_text = "\n".join(lines)

    # Push to the QTextEdit
    items_display.setText(all_items_text)

    # Update total label
    total_cost = calculate_total()
    total_label.setText(f"Total: ${total_cost:.2f}")


# -----------------------
# Build the UI
# -----------------------

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Shopping List App")

# Inputs
item_input = QLineEdit()
item_input.setPlaceholderText("Item name (e.g. Milk)")

price_input = QLineEdit()
price_input.setPlaceholderText("Item price (e.g. 3.49)")

# Add button
add_button = QPushButton("Add Item")
add_button.clicked.connect(add_item)

# Display of list
items_display = QTextEdit()
items_display.setReadOnly(True)  # user shouldn't type here directly

# Total label
total_label = QLabel("Total: $0.00")

# Status / error label
status_label = QLabel("")  # we'll use this to show errors / confirmations


# --------- Layout ---------
main_layout = QVBoxLayout()

# row for inputs (item + price)
input_row = QHBoxLayout()
input_row.addWidget(item_input)
input_row.addWidget(price_input)

main_layout.addLayout(input_row)

# add button
main_layout.addWidget(add_button)

# shopping list text area
main_layout.addWidget(QLabel("Items in cart:"))
main_layout.addWidget(items_display)

# total + status
main_layout.addWidget(total_label)
main_layout.addWidget(status_label)

# apply layout
window.setLayout(main_layout)
window.show()

sys.exit(app.exec())
