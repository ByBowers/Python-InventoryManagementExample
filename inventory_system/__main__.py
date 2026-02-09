from pathlib import Path

current_path = Path.cwd()


# YOUR CODE HERE
############################
# import the Classes from the orders and inventory
from .utils.inventory import Inventory, StockItem
from .utils.orders import Order, OrdersList
############################

# Part 1 stock and Inventory Do not remove
test_stock_item_id = "9709AA"
test_stock_current_units = "9001"
test_stock_unit_price = "32.1"
# Testing StockItem class
# YOUR CODE HERE
############################
print("Stock testing")
item = StockItem(test_stock_item_id, test_stock_current_units, test_stock_unit_price) # Create a Stockitem
print(f"{item} has a value of {item.get_stock_value()}") 
###########################

INVENTORY_CSV_FILE = current_path / "inventory_stock.csv"
ORDERS_CSV_FILE = current_path / "customer_orders.csv"

print("Inventory system testing")
test_stock_id = "1308BA"

# YOUR CODE HERE
############################
inventory = Inventory() # Create an inventory and pass throught the csv filepath for import_stock
inventory.import_stock(INVENTORY_CSV_FILE)
print(f"Number of items in inventory {len(inventory.stock)}")
# Add up the total price of all items in inventory 
total = round(sum(item.get_stock_value() for item in inventory.stock), 2)
print(f"Total price of inventory {total}")
test_item = inventory.get_stock_by_id(test_stock_id) # get the StockItem through the Inventory
print(f"Sample stock found {test_item}, price: {test_item.get_stock_value()} ")
###########################

# Part 2: Order testing Do not remove
test_order_date = "12/13/2022"
test_order_stock_id ="2847BA"
test_order_quantity = "582"
# Order class testing
# YOUR CODE HERE
############################
# Create and print an Order object
print("Order Test")
order = Order(test_order_date, test_order_stock_id, test_order_quantity)
print(f"Order: {order}")

#############################

print("Order system testing")
test_order_testing_stock_item_id = "1695CA"
# OrdersList testing
# YOUR CODE HERE
############################
# Create an OrdersList with the previously created inventory in it 
orderslist = OrdersList(inventory)
# Then pass the filepath through for import_orders
orderslist.import_orders(ORDERS_CSV_FILE)
# Get the number of all orders with the same item
print(f"Number of orders with the stock item id {test_order_testing_stock_item_id}: {orderslist.get_number_of_orders_by_sku(test_order_testing_stock_item_id)}")
# Get total price of all orders with the same item
print(f"Total price of orders with the stock item id: {test_order_testing_stock_item_id}: {orderslist.get_orders_price_by_sku(test_order_testing_stock_item_id)} ")
############################
