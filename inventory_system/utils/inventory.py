class StockItem:
    def __init__(self, id, current_units, unit_price):
        # Setting the datatypes here so they become the required dataType upon object creation
        self.id = str(id)  
        self.current_units = float(current_units) 
        self.unit_price = float(unit_price)

    def get_stock_value(self): # Get the total price of all of an id - rounded to the 2nd decimal
        return round(self.current_units * self.unit_price, 2)
    
    def __str__(self):
        return f'StockItem({self.id})'
    
    def __repr__(self):
        return f'StockItem({self.id})'
    
class Inventory:
    def __init__(self):
        self.stock = []

    def import_stock(self, csv_file):
        try: # Open and read the file line by line
            with open (csv_file, "r") as file:
                next(file) # Skipping the header line
                for line in file: # Splitting and stripping the data into seperate variables to be used to build a StockItem
                    id, quantity, _, _, _, unit_price = line.strip().split(',') # Ignoing the data I don't need
                    self.stock.append(StockItem(id, quantity, unit_price))
        except FileNotFoundError: #Just-in-case
            print('Error: Stock file not found!')
        except Exception as e:
            print(f"Unexpected error: {e}")
        return self.stock
    
    def get_stock_by_id(self, id): # given an id search for an item in the inventory
        for item in self.stock:
            if item.id == id:
                return item  # Return the StockItem object
        return None # Or None if the item isnt in the inventory
            
    def __str__(self):
        return f"Inventory(stock: {len(self.stock)})"
    
    def __repr__(self):
        return f"Inventory(stock: {len(self.stock)})"
