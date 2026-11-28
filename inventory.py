from SupplyItem import SupplyItem
from Feature1 import add_item, search_by_item, search_by_location
from Feature2 import issue_stock, add_stock
from Feature3 import transfer_stock
from Feature4 import restock_report

#Main Program Inputs, outside SupplyItem:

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

#Program Menu
#Lab Supply Issues

print("Lab Supply Issues:")
print("1. Display all items")
print("2. Search by item")
print("3. Search by location")
print("4. Check total stock")
print("5. Check minimum stock")
print("6. Issue stock")
print("7. Add stock")
print("8. Transfer stock")
print("9. Exit")

choice = input("Enter your choice:").strip()

while choice != "9":
    if choice == "1":
        if items:
            for item in items:
                print("Items:")
                print("Item ID:", item.item_id)
                print("Name:", item.name)
                print("Unit Cost:", item.unit_cost)
                print("Minimum Stock:", item.min_stock)
                print("Locations:", item.locations)
                print("------------------------------")
        else:
            print("No items available.")

    elif choice == "2":
        term = input("Enter item name or ID to search: ")
        matches = search_by_item(items, term)

        if matches:
            for item in matches:
                print(item.name, item.item_id, "$", item.unit_cost, "was found in", item.locations.keys())
        else:
            print("No matching items were found.")

    elif choice == "3":
        location = input("Enter location to search in: ")
        matches = search_by_location(items, location)

        if matches:
            for item, quantity in matches:
                print(item.name, "with ID", item.item_id,
                      "has", quantity, "units in", location)
        else:
            print("No items were found in", location)

    elif choice == "4":
        new_item_id = input("Enter item ID:")
        found = False

        for item in items:
            if item.item_id == new_item_id:
                print("Total stock of", item.name, item.item_id,":", item.total_stock())
                found = True

        if not found:
            print("Item not found.")

    elif choice == "5":
        item_id = input("Enter item ID:")
        found = False

        for item in items:
            if item.item_id == item_id:
                if item.is_stock_below_min():
                    print("Stock is below minimum.")
                else:
                    print("Stock is sufficient.")
                found = True

        if not found:
            print("Item not found.")

    elif choice == "6":
        item_id = input("Enter item ID:")
        found = False

        for item in items:
            if item.item_id == item_id:
                location = input("Enter location:")
                quantity = int(input("Enter quantity to issue:"))

                if item.issue_stock(location, quantity):
                    print(quantity, "units of", item.name, "were issued successfully from", location)
                else:
                    print("Unable to issue stock.")

                found = True

        if not found:
            print("Item not found.")

    elif choice == "7":
        item_id = input("Enter item ID:")
        found = False

        for item in items:
            if item.item_id == item_id:
                location = input("Enter location to add to:")
                quantity = int(input("Enter quantity to add:"))

                if item.add_stock(location, quantity):
                    print("Stock added successfully.")
                else:
                    print("Unable to add stock.")

                found = True

        if not found:
            print("Item not found.")

    elif choice == "8":
        item_id = input("Enter item ID:")
        found = False

        for item in items:
            if item.item_id == item_id:
                from_location = input("Enter location to transfer from:")
                to_location = input("Enter location to transfer to:")
                quantity = int(input("Enter quantity to transfer:"))

                if item.transfer_stock(from_location, to_location, quantity):
                    print("Stock transferred successfully.")
                else:
                    print("Unable to transfer stock.")

                found = True

        if not found:
            print("Item not found.")

    else:
        print("Invalid choice.")

    choice = input("Enter your choice:").strip()

print("Exiting program.")
 
        


   
