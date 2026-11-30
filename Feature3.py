from SupplyItem import SupplyItem


def transfer_stock(item, from_location, to_location, quantity):
    if quantity <= 0:
        return False
    
    if from_location.strip() == "" or to_location.strip() == "":
        return False
    
    for loc in item.locations:
        if loc.strip().lower() == from_location.strip().lower():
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
