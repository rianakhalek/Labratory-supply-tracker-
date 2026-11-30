from SupplyItem import SupplyItem


def transfer_stock(item, from_location, to_location, quantity):
    if quantity <= 0:
        return False
    
    from_location = from_location.strip()
    to_location = to_location.strip()
    
    
    if from_location == "" or to_location == "":
        return False
    from_found = False
    
    
    for loc in item.locations:
        if loc.strip().lower() == from_location.lower():
            from_location = loc
            from_found = True
            
        if loc.strip().lower() == to_location.lower():
            to_location = loc

    if not from_found:
        return False

    if quantity > item.locations[from_location]:
        return False

    if from_location == to_location:
        return False

    item.locations[from_location] -= quantity
    item.locations[to_location] = item.locations.get(to_location, 0) + quantity

    return True
