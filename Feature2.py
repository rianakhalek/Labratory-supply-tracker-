from SupplyItem import SupplyItem


def issue_stock(item, location, quantity):
    if quantity <= 0:
        return False
    
    location = location.strip()
    location_found = False

    for loc in item.locations:
        if loc.strip().lower() == location.lower():
            location = loc
            location_found = True
        
    if not location_found:
        return False

    if quantity > item.locations[location]:
        return False

    item.locations[location] -= quantity
    return True


def add_stock(item, location, quantity):
    if quantity <= 0:
        return False
    
    location = location.strip()
    
    for loc in item.locations:
        if loc.strip().lower() == location.lower():
            location = loc

    item.locations[location] = item.locations.get(location, 0) + quantity
    return True
