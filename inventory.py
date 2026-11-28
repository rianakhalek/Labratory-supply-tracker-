# Beginning Feature 1:

class SupplyItem:
    def __init__(self, item_id, name, unit_cost, min_stock, locations):
        self.item_id = item_id
        self.name = name
        self.unit_cost = unit_cost
        self.min_stock = min_stock
        self.locations = locations

    def total_stock(self):
        return sum(self.locations.values())

    def is_stock_below_min(self):
        return self.total_stock() < self.min_stock


     
    #incorporating feature 2 in SupplyItem
    #Feature 2: Issuing and recieving stock
    
    def issue_stock(self, location, quantity):
        if quantity <= 0:
            return False

        if location not in self.locations:
            return False

        if quantity > self.locations[location]:
            return False

        self.locations[location] -= quantity
        return True

    def add_stock(self, location, quantity):
        if quantity <= 0:
            return False

        if location not in self.locations:
            return False

        self.locations[location] += quantity
        return True

    #incorporating feature 3 in SupplyItem
    #Feature 3: Transfer Stock
    
    def transfer_stock(self, from_location, to_location, quantity):
        if quantity <= 0:
            return False

        if from_location not in self.locations:
            return False

        if not to_location:
            return False

        if quantity > self.locations[from_location]:
            return False
        
        if from_location == to_location:
            return False

        self.locations[from_location] -= quantity
        self.locations[to_location] = self.locations.get(to_location, 0) + quantity

        return True

#Continuing Feature 1 below, outside SupplyItem 

def add_item(items, new_item):
    for item in items:
        if item.item_id == new_item.item_id:
            return False

    items.append(new_item)
    return True


def search_by_location(items, location):
    matches = []

    for item in items:
        if location in item.locations:
            matches.append((item, item.locations[location]))

    return matches


def search_by_item(items, term):
    matches = []
    clean_term = term.strip().lower()

    for item in items:
        if item.item_id.lower() == clean_term or clean_term in item.name.lower():
            matches.append(item)

    return matches

#Main Program Input, outside SupplyItem:

num_of_items = int(input("Number of items:"))
items = []

for i in range(num_of_items):
    locations = {}

    item_id = input("Item ID: ")
    name = input("Item Name: ")
    unit_cost = float(input("Item Price: "))
    min_stock = int(input("Item's Minimum stock: "))

    num_locations = int(input("How many locations does this item have? "))
    for j in range(num_locations):
        location = input("Enter location: ")
        quantity = int(input("Enter quantity in this location: "))
        locations[location] = locations.get(location, 0) + quantity

    if item_id == "" or name == "" or unit_cost <= 0 or min_stock < 0 or quantity < 0:
        print("Invalid item data. Item not added.")
    else:
        item = SupplyItem(item_id, name, unit_cost, min_stock, locations)
   
        if add_item(items, item):
            print("The item", item.name, "was added successfully.")
        else:
            print("An item with ID", item.item_id, "already exists. Item was not added.")
