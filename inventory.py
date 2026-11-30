from SupplyItem import SupplyItem


def transfer_stock(item, from_location, to_location, quantity):
    if quantity <= 0:
        return False
    
    if from_location.strip() == "" or to_location.strip() == "":
        return False
    
    for loc in item.locations:
        if loc.lower() == from_location.lower():
            from_location = loc
            
        if loc.lower() == to_location.lower():
            to_location = loc

    if from_location not in item.locations:
        return False

    if quantity > item.locations[from_location]:
        return False

    if from_location == to_location:
        return False

    item.locations[from_location] -= quantity
    item.locations[to_location] = item.locations.get(to_location, 0) + quantity

    return True
from Feature1 import add_item, search_by_item, search_by_location
from Feature2 import issue_stock, add_stock
from Feature3 import transfer_stock
from Feature4 import low_stock_report
from Feature5 import save_records, load_records


# Main Program:

num_of_items = -1

while num_of_items < 0:
    try:
        num_of_items = int(input("Number of items: "))
        
        if num_of_items < 0:
            print("Invalid number of items.")
            
    except ValueError:
        print("Invalid number of items.")
        num_of_items = -1

items = []

for i in range(num_of_items):
    locations = {}
    valid = True

    item_id = input("Item ID: ")
    name = input("Item Name: ")
    try:
        unit_cost = float(input("Item unit price: "))
        min_stock = int(input("Item's minimum stock: "))
    except ValueError:
        print("Invalid item data. Item not added")
        continue
    
    try:
        num_locations = int(input("How many locations does this item have? "))
        
        if num_locations <= 0:
            print("Invalid number of locations.")
            continue
    except ValueError:
        print("Invalid number of locations.")
        continue
    
    for j in range(num_locations):
        location = input("Enter location: ")
        if location.strip() == "":
            print("Invalid location. Item not added.")
            valid = False
            
        try:
            quantity = int(input("Enter quantity in this location: "))
        except ValueError:
            print("Invalid quantity. Item not added.")
            valid = False
            quantity = -1
        
        if quantity < 0:
            valid = False
            
        locations[location] = locations.get(location, 0) + quantity

    if item_id.strip() == "" or name.strip() == "" or unit_cost <= 0 or min_stock < 0 or num_locations <= 0 or not valid:
        print("Invalid item data. Item not added.")
    else:
        item = SupplyItem(item_id, name, unit_cost, min_stock, locations)

        if add_item(items, item):
            print("The item", item.name, "was added successfully.")
        else:
            print("An item with this ID already exists. Item was not added.")

print("Lab Supply Issues:")
print("1. Display all items")
print("2. Search by item")
print("3. Search by location")
print("4. Check total stock of item")
print("5. Check minimum stock of item")
print("6. Issue item stock")
print("7. Add stock to item location")
print("8. Transfer stock")
print("9. Restock items below minimum stock")
print("10. Save records of items")
print("11. Load records of items")
print("12. Exit Program")


choice = input("Enter your choice: ").strip()

while choice != "12":
    if choice == "1":
        if items:
            for item in items:
                print("Item:")
                print("Item ID:", item.item_id)
                print("Name:", item.name)
                print("Unit Cost:", item.unit_cost)
                print("Minimum Stock:", item.min_stock)
                print("Locations:", item.locations)
                print("---------------")
        else:
            print("No items available.")

    elif choice == "2":
        term = input("Enter item name or ID to search: ")
        matches = search_by_item(items, term)

        if matches:
            for item in matches:
                locations = ", ".join(item.locations.keys())
                print(item.name, item.item_id, "found in:", locations)
        else:
            print("No matching items were found.")

    elif choice == "3":
        location = input("Enter location to search in: ")
        matches = search_by_location(items, location)

        if matches:
            for item, quantity in matches:
                for loc in item.locations:
                    if loc.lower() == location.strip().lower():
                        print(item.name, "with ID", item.item_id,
                      "has", quantity, "units in", loc)
        else:
            print("No items were found in", location)

    elif choice == "4":
        item_input = input("Enter item ID or name: ").strip()
        found = False

        for item in items:
            if (item.item_id.lower() == item_input.lower() or item.name.lower() == item_input.lower()):
                print("Total stock of", item.name, item.item_id,":", item.total_stock())
                found = True

        if not found:
            print("Item not found.")

    elif choice == "5":
        item_input = input("Enter item ID or name: ")
        found = False

        for item in items:
            if (item.item_id.lower() == item_input.lower() or item.name.lower() == item_input.lower()):
                if item.is_stock_below_min():
                    print("Stock is below minimum.")
                else:
                    print("Stock is at or above minimum.")
                found = True

        if not found:
            print("Item not found.")

    elif choice == "6":
        item_input = input("Enter item ID or name: ").strip()
        found = False

        for item in items:
            if (item.item_id.lower() == item_input.lower() or item.name.lower() == item_input.lower()):
                location = input("Enter location: ")
                try:
                    quantity = int(input("Enter quantity to issue: "))
                except ValueError:
                    print("Invalid quantity.")
                    found = True
                    continue
                
                if issue_stock(item, location, quantity):
                    print(quantity, "units of", item.name, "were issued successfully from", location)
                else:
                    print("Unable to issue stock.")

                found = True

        if not found:
            print("Item not found.")

    elif choice == "7":
        item_input = input("Enter item ID or name: ").strip()
        found = False

        for item in items:
            if (item.item_id.lower() == item_input.lower() or item.name.lower() == item_input.lower()):
                location = input("Enter location to add to: ")
                try:
                    quantity = int(input("Enter quantity to add: "))
                except ValueError:
                    print("Invalid quantity.")
                    found = True
                    continue
                
                if add_stock(item, location, quantity):
                    print(quantity, item.name, "added to", location, "successfully.")
                else:
                    print("Unable to add stock.")

                found = True

        if not found:
            print("Item not found.")

    elif choice == "8":
        item_input = input("Enter item ID or name: ")
        found = False

        for item in items:
            if (item.item_id.lower() == item_input.lower() or item.name.lower() == item_input.lower()):
                from_location = input("Enter location to transfer from: ").strip()
                to_location = input("Enter location to transfer to: ").strip()
                try:
                    quantity = int(input("Enter quantity to transfer: "))
                except ValueError:
                    print("Invalid quantity.")
                    found = True
                    continue
                
                original_from = from_location
                original_to = to_location
                
                for loc in item.locations:
                    if loc.lower() == from_location.strip().lower():
                        original_from = loc
                        
                    if loc.lower() == to_location.strip().lower():
                        original_to = loc
                        
                if transfer_stock(item, from_location, to_location, quantity):
                    print(quantity, item.name, "transferred from", original_from, "to", original_to, "successfully.")
                else:
                    print("Unable to transfer stock.")

                found = True

        if not found:
            print("Item not found.")
            
    elif choice == "9":
        if items:
            location = input("Enter location for low-stock report: ")
            low_stock_report(items, location)
        else:
            print("No items available.")
        
    elif choice == "10":
        save_records(items)
    
    elif choice == "11":
        loaded_items = load_records()
        
        if loaded_items is not None:
            items = loaded_items
            
    else:
        print("Invalid choice.")
        
    print("Lab Supply Issues:")
    print("1. Display all items")
    print("2. Search by item")
    print("3. Search by location")
    print("4. Check total stock of item")
    print("5. Check minimum stock of item")
    print("6. Issue item stock")
    print("7. Add stock to item location")
    print("8. Transfer stock")
    print("9. Restock items below minimum stock")
    print("10. Save records of items")
    print("11. Load records of items")
    print("12. Exit Program")
    choice = input("Enter your choice: ").strip()

print("Exiting program.")

 
        


   
