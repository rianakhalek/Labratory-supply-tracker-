from SupplyItem import SupplyItem


def add_item(items, new_item):
    for item in items:
        if item.item_id == new_item.item_id:
            return False

    items.append(new_item)
    return True


def search_by_location(items, location):
    matches = []
    clean_location = location.strip().lower()

    for item in items:
        for loc in item.locations:
            if clean_location == loc.strip().lower():
                matches.append((item, item.locations[loc]))
                
    return matches


def search_by_item(items, term):
    matches = []
    clean_term = term.strip().lower()

    for item in items:
        if item.item_id.lower() == clean_term or clean_term in item.name.lower():
            matches.append(item)

    return matches



