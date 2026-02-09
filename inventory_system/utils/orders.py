from datetime import datetime
from .inventory import Inventory #Import for use in OrdersList

class Order:
    def __init__(self, order_date, stock_item_id, quantity): # Set the datatypes here so whenever an Order gets created its attributes are the correct datatype
        self.order_date = datetime.strptime(order_date, "%m/%d/%Y").date()
        self.stock_item_id = str(stock_item_id)
        self.quantity = float(quantity)

    def __str__(self):
        return f"Order(stock item id: {self.stock_item_id}, date: {self.order_date})"

    def __repr__(self):
        return f"Order(stock item id: {self.stock_item_id}, date: {self.order_date})"       

class OrdersList:
    def __init__(self, inventory):
        self.inventory = inventory
        self.orders = []

    def import_orders(self, csv_file):
        try: # Open and read the file line by line 
            with open (csv_file, "r") as file:
                next(file) # skipping the header file
                for line in file: # split and strip the data for each line into variables to create an Order object
                    date, id, quantity = line.strip().split(',') 
                    self.orders.append(Order(date, id, quantity)) 
        except FileNotFoundError: #Just-in-case
            print('Error: Order file not found!')
        except Exception as e:
            print(f"Unexpected error: {e}")
        return self.orders
    
    def get_number_of_orders_by_sku(self, id): # Count the amount of orders with a specific item
        count = 0 
        for order in self.orders:
            if order.stock_item_id == id:
                count += 1
        return count
    
    def get_orders_price_by_sku(self, sku):# Gets all the orders of an item and gets the total price for the total quantity ordered 
        total = 0.0 
        for order in self.orders:
            if order.stock_item_id == sku: 
                item = self.inventory.get_stock_by_id(sku)
                total += order.quantity * item.unit_price
        return round(total, 2) 
    
    def __str__(self):
        return f"OrdersList(orders: {len(self.orders)})"
    
    def __repr__(self):
        return f"OrdersList(orders: {len(self.orders)})"