def low_stock_report(items, location): 
    report = []
    total_cost = 0
    location_found = False
    
    for item in items:
        for loc in item.locations:
            if loc.strip().lower() == location.strip().lower():
                location_found = True
                quantity = item.locations[loc]
                
                if quantity < item.min_stock:
                    needed = item.min_stock - quantity
                    restock_cost = needed * item.unit_cost
                    
                    report.append((item.name, quantity, needed, restock_cost))
                    total_cost += restock_cost
    
    if not location_found:
        print("Location not found.")
        
    elif not report:
        print("No items are below minimum stock in", location + ".")
    
    else:
        for name, quantity, needed, restock_cost in report:
            print("Item:", name)
            print("Current stock:", quantity)
            print("Quantity needed:", needed)
            print("Restocking Cost:", restock_cost)
            print("---------------------------")
            
        print("Total restocking cost:", total_cost)
        
    return report, total_cost
            
