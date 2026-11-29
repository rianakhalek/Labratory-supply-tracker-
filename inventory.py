from SupplyItem import SupplyItem

def save_records(items):
    try:
        with open("supplies.txt", "w") as file:
            for item in items:
                file.write(item.item_id + "\n")
                file.write(item.name + "\n")
                file.write(str(item.unit_cost) + "\n")
                file.write(str(item.min_stock) + "\n")
                file.write(str(len(item.locations)) + "\n")
                
                for location, quantity in item.locations.items():
                    file.write(location + "\n")
                    file.write(str(quantity) + "\n")
                    
        print(len(items), "supply records saved successfully to supplies.txt.")
        
    except OSError:
        print("Unable to save records.")

def load_records():
    try:
        with open("supplies.txt", "r") as file:
            lines = file.readlines()
            
            items = []
            i = 0
            
            while i < len(lines):
                item_id = lines[i].strip()
                name = lines[i + 1].strip()
                unit_cost = float(lines[i + 2].strip())
                min_stock = int(lines[i + 3].strip())
                num_locations = int(lines[i + 4].strip())
                
                i += 5
                locations = {}
                
                for j in range(num_locations):
                    location = lines[i].strip()
                    quantity = int(float(lines[i + 1].strip()))
                    
                    locations[location] = quantity
                    i += 2
                    
                item = SupplyItem(item_id, name, unit_cost, min_stock, locations)
                items.append(item)
                
            print(len(items), "supply records loaded successfully from supplies.txt.")
            return items
        
    except FileNotFoundError:
        print("No saved file found.")
        return None
        
 
        


   
