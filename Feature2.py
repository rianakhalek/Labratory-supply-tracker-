from SupplyItem import SupplyItem


def issue_stock(item, location, quantity):
    if quantity <= 0:
        return False

    if location.lower() not in [loc.lower() for loc in item.locations]:
        return False
    
    for loc in item.locations:
        if loc.lower() == location.lower():
            location = loc

    if quantity > item.locations[location]:
        return False

    item.locations[location] -= quantity
    return True


def add_stock(item, location, quantity):
    if quantity <= 0:
        return False
    
    for loc in item.locations:
        if loc.lower() == location.lower():
            location = loc

    item.locations[location] = item.locations.get(location, 0) + quantity
    return True
